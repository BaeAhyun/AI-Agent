from fastapi import APIRouter, Depends, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.errors import NotFoundError
from app.models import Round, RoundMessage, RoundParticipant
from app.persistence.database import get_session

router = APIRouter(prefix="/rounds", tags=["rounds"])


@router.get("/{round_id}")
def round_detail(
    round_id: int, request: Request, session: Session = Depends(get_session)
) -> dict:
    round_entity = session.get(Round, round_id)
    if not round_entity:
        raise NotFoundError(f"Round '{round_id}' was not found")
    participants = list(
        session.scalars(
            select(RoundParticipant.agent_id).where(RoundParticipant.round_id == round_id)
        )
    )
    messages = list(
        session.scalars(
            select(RoundMessage)
            .where(RoundMessage.round_id == round_id)
            .order_by(RoundMessage.sequence)
        )
    )
    return {
        "success": True,
        "data": {
            "id": round_entity.id,
            "simulation_id": round_entity.simulation_id,
            "day": round_entity.day,
            "tick": round_entity.tick,
            "place_id": round_entity.place_id,
            "topic": round_entity.topic,
            "first_meeting": round_entity.first_meeting,
            "participants": participants,
            "messages": [
                {
                    "speaker_id": item.speaker_id,
                    "content": item.content,
                    "sequence": item.sequence,
                }
                for item in messages
            ],
            "facts": round_entity.facts_json,
            "parse_status": round_entity.parse_status,
            "raw_response": round_entity.raw_response,
        },
        "error": None,
        "request_id": request.state.request_id,
    }

