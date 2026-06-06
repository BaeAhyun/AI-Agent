from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models import Memory, RoundParticipant
from app.schemas.fact import FactItem


def apply_facts(
    session: Session, round_id: int, facts: list[FactItem], memory_limit: int = 30
) -> int:
    participant_ids = list(
        session.scalars(
            select(RoundParticipant.agent_id).where(RoundParticipant.round_id == round_id)
        )
    )
    created = 0
    for knower_id in participant_ids:
        for fact in facts:
            if knower_id == fact.owner_id:
                continue
            session.add(
                Memory(
                    knower_id=knower_id,
                    owner_id=fact.owner_id,
                    fact=fact.fact,
                    source_agent_id=fact.source_agent_id,
                    source_type=fact.source_type.value,
                    confidence=fact.confidence,
                    round_id=round_id,
                )
            )
            created += 1
        ids = list(
            session.scalars(
                select(Memory.id)
                .where(Memory.knower_id == knower_id)
                .order_by(Memory.created_at.desc())
                .offset(memory_limit)
            )
        )
        if ids:
            session.execute(delete(Memory).where(Memory.id.in_(ids)))
    session.commit()
    return created

