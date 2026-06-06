from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Agent, Plan
from app.simulation.encounter import build_encounter_groups
from app.simulation.scheduler import activity_at


def groups_for_tick(
    session: Session, day: int, minute: int, seed: int, max_groups: int
) -> list[tuple[str, tuple[str, ...]]]:
    locations: dict[str, str] = {}
    for agent in session.scalars(select(Agent).order_by(Agent.id)):
        plans = list(
            session.scalars(
                select(Plan).where(Plan.agent_id == agent.id, Plan.day == day)
            )
        )
        locations[agent.id] = activity_at(plans, minute).place_id
    return build_encounter_groups(locations, seed=seed, max_groups=max_groups)

