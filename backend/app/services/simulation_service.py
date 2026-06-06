from datetime import datetime
from uuid import uuid4

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.core.errors import ConflictError, NotFoundError
from app.models import SimulationRun
from app.services.conversation_service import create_fallback_round
from app.services.encounter_service import groups_for_tick
from app.services.planning_service import create_fallback_plans
from app.services.relation_service import update_relation
from app.simulation.clock import SimulationClock


def get_simulation(session: Session, simulation_id: str) -> SimulationRun:
    simulation = session.get(SimulationRun, simulation_id)
    if not simulation:
        raise NotFoundError(f"Simulation '{simulation_id}' was not found")
    return simulation


def create_simulation(session: Session, settings: Settings) -> SimulationRun:
    active = session.scalar(
        select(SimulationRun)
        .where(
            SimulationRun.status.in_(
                ("created", "planning", "ready", "running", "paused")
            )
        )
        .order_by(SimulationRun.created_at.desc())
    )
    if active:
        return active
    simulation = SimulationRun(
        id=str(uuid4()),
        model=settings.model_name,
        seed=settings.simulation_seed,
        status="created",
    )
    session.add(simulation)
    session.commit()
    session.refresh(simulation)
    return simulation


def plan_simulation(session: Session, simulation: SimulationRun) -> SimulationRun:
    if simulation.status not in ("created", "paused", "ready"):
        raise ConflictError(f"Cannot plan from state '{simulation.status}'")
    simulation.status = "planning"
    session.commit()
    create_fallback_plans(session, 1)
    create_fallback_plans(session, 2)
    simulation.status = "ready"
    session.commit()
    session.refresh(simulation)
    return simulation


def run_one_tick(
    session: Session, simulation: SimulationRun, settings: Settings
) -> SimulationRun:
    if simulation.status not in ("ready", "paused", "running"):
        raise ConflictError(f"Cannot run from state '{simulation.status}'")
    simulation.status = "running"
    simulation.started_at = simulation.started_at or datetime.utcnow()
    clock = SimulationClock(simulation.current_day, simulation.current_tick)
    groups = groups_for_tick(
        session,
        clock.day,
        clock.minute,
        simulation.seed + clock.tick + clock.day * 100,
        settings.max_rounds_per_day,
    )
    for place_id, participant_ids in groups:
        created_round = create_fallback_round(
            session,
            simulation.id,
            clock.day,
            clock.tick,
            place_id,
            participant_ids,
        )
        simulation.last_completed_round_id = created_round.id
        for observer_id in participant_ids:
            for target_id in participant_ids:
                if observer_id == target_id:
                    continue
                update_relation(
                    session,
                    observer_id=observer_id,
                    target_id=target_id,
                    day=clock.day,
                    affinity_delta=2,
                    caution_delta=-1,
                    reflection=f"{place_id}에서 대화를 나누며 조금 가까워졌다.",
                    round_id=created_round.id,
                )
    clock.next()
    simulation.current_day = clock.day
    simulation.current_tick = clock.tick
    if clock.completed:
        simulation.status = "completed"
        simulation.ended_at = datetime.utcnow()
    session.commit()
    session.refresh(simulation)
    return simulation


def pause_simulation(session: Session, simulation: SimulationRun) -> SimulationRun:
    if simulation.status != "running":
        raise ConflictError("Only a running simulation can be paused")
    simulation.status = "paused"
    session.commit()
    session.refresh(simulation)
    return simulation
