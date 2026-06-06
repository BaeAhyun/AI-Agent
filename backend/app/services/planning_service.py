from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.core.errors import NotFoundError
from app.models import Agent, Place, Plan
from app.schemas.planning import PlanningOutput, parse_time


def fallback_plan(day: int, place_ids: list[str], seed_offset: int = 0) -> PlanningOutput:
    if not place_ids:
        raise NotFoundError("At least one place is required before planning")
    entries = []
    blocks = [("06:00", "09:00"), ("09:00", "12:00"), ("12:00", "15:00"),
              ("15:00", "18:00"), ("18:00", "21:00"), ("21:00", "23:30")]
    for index, (start, end) in enumerate(blocks):
        # Pair neighboring agents so the deterministic fallback still produces encounters.
        place_id = place_ids[(index + seed_offset // 2) % len(place_ids)]
        entries.append(
            {
                "start": start,
                "end": end,
                "place_id": place_id,
                "purpose": "마을을 둘러보며 일상을 보낸다",
                "priority": 0,
            }
        )
    return PlanningOutput(day=day, entries=entries)


def create_fallback_plans(session: Session, day: int) -> int:
    agents = list(session.scalars(select(Agent).order_by(Agent.id)))
    places = list(session.scalars(select(Place).order_by(Place.id)))
    session.execute(delete(Plan).where(Plan.day == day))
    for offset, agent in enumerate(agents):
        output = fallback_plan(day, [place.id for place in places], offset)
        for entry in output.entries:
            session.add(
                Plan(
                    agent_id=agent.id,
                    day=day,
                    start_minute=parse_time(entry.start),
                    end_minute=parse_time(entry.end),
                    place_id=entry.place_id,
                    purpose=entry.purpose,
                    priority=entry.priority,
                )
            )
    session.commit()
    return len(agents)
