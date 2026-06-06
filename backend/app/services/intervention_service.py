from sqlalchemy.orm import Session

from app.core.errors import ValidationError
from app.models import Event, SimulationRun

ALLOWED_EVENT_TYPES = {"food", "letter", "village_event", "topic"}


def create_intervention(
    session: Session,
    simulation: SimulationRun,
    event_type: str,
    payload: dict,
    affected_agent_ids: list[str],
) -> Event:
    if event_type not in ALLOWED_EVENT_TYPES:
        raise ValidationError(f"Unsupported intervention type: {event_type}")
    event = Event(
        simulation_id=simulation.id,
        event_type=event_type,
        payload=payload,
        affected_agent_ids=affected_agent_ids,
        status="applied",
    )
    session.add(event)
    session.commit()
    session.refresh(event)
    return event

