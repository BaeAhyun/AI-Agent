from sqlalchemy.orm import Session

from app.models import Round, RoundMessage, RoundParticipant


def create_fallback_round(
    session: Session,
    simulation_id: str,
    day: int,
    tick: int,
    place_id: str,
    participant_ids: tuple[str, ...],
    topic: str | None = None,
) -> Round:
    round_entity = Round(
        simulation_id=simulation_id,
        day=day,
        tick=tick,
        place_id=place_id,
        topic=topic,
        first_meeting=False,
        raw_response="fallback conversation",
        parse_status="completed",
    )
    session.add(round_entity)
    session.flush()
    for participant_id in participant_ids:
        session.add(RoundParticipant(round_id=round_entity.id, agent_id=participant_id))
    for sequence, participant_id in enumerate(participant_ids):
        session.add(
            RoundMessage(
                round_id=round_entity.id,
                speaker_id=participant_id,
                sequence=sequence,
                content=f"{participant_id}: 오늘 이곳 분위기가 궁금하네.",
            )
        )
    session.commit()
    session.refresh(round_entity)
    return round_entity

