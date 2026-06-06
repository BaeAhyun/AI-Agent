from uuid import uuid4

from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.api.dependencies import settings_from_request
from app.core.config import Settings
from app.models import SimulationRun
from app.persistence.database import get_session
from app.services.intervention_service import create_intervention
from app.services.simulation_service import (
    create_simulation,
    get_simulation,
    pause_simulation,
    plan_simulation,
    run_one_tick,
)

router = APIRouter(prefix="/simulations", tags=["simulations"])


class InterventionInput(BaseModel):
    event_type: str
    payload: dict = Field(default_factory=dict)
    affected_agent_ids: list[str] = Field(default_factory=list)


def serialize(item: SimulationRun) -> dict:
    return {
        "id": item.id,
        "status": item.status,
        "current_day": item.current_day,
        "current_tick": item.current_tick,
        "model": item.model,
        "seed": item.seed,
        "last_completed_round_id": item.last_completed_round_id,
    }


def response(request: Request, data: object) -> dict:
    return {
        "success": True,
        "data": data,
        "error": None,
        "request_id": request.state.request_id,
    }


@router.post("", status_code=201)
def create(
    request: Request,
    session: Session = Depends(get_session),
    settings: Settings = Depends(settings_from_request),
) -> dict:
    return response(request, serialize(create_simulation(session, settings)))


@router.get("/{simulation_id}")
def status(
    simulation_id: str, request: Request, session: Session = Depends(get_session)
) -> dict:
    return response(request, serialize(get_simulation(session, simulation_id)))


@router.post("/{simulation_id}/plan", status_code=202)
def plan(
    simulation_id: str, request: Request, session: Session = Depends(get_session)
) -> dict:
    simulation = plan_simulation(session, get_simulation(session, simulation_id))
    return response(
        request,
        {"job_id": str(uuid4()), "status": "completed", "simulation": serialize(simulation)},
    )


@router.post("/{simulation_id}/run", status_code=202)
def run(
    simulation_id: str,
    request: Request,
    session: Session = Depends(get_session),
    settings: Settings = Depends(settings_from_request),
) -> dict:
    simulation = run_one_tick(
        session, get_simulation(session, simulation_id), settings
    )
    return response(
        request,
        {"job_id": str(uuid4()), "status": "completed", "simulation": serialize(simulation)},
    )


@router.post("/{simulation_id}/pause")
def pause(
    simulation_id: str, request: Request, session: Session = Depends(get_session)
) -> dict:
    return response(
        request,
        serialize(pause_simulation(session, get_simulation(session, simulation_id))),
    )


@router.post("/{simulation_id}/events", status_code=201)
def intervene(
    simulation_id: str,
    payload: InterventionInput,
    request: Request,
    session: Session = Depends(get_session),
) -> dict:
    event = create_intervention(
        session,
        get_simulation(session, simulation_id),
        payload.event_type,
        payload.payload,
        payload.affected_agent_ids,
    )
    return response(
        request,
        {
            "id": event.id,
            "event_type": event.event_type,
            "status": event.status,
            "payload": event.payload,
            "affected_agent_ids": event.affected_agent_ids,
        },
    )
