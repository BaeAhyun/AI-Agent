from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Relation
from app.simulation.rules import apply_relation_delta


def update_relation(
    session: Session,
    observer_id: str,
    target_id: str,
    day: int,
    affinity_delta: int,
    caution_delta: int,
    reflection: str,
    round_id: int,
) -> Relation:
    relation = session.scalar(
        select(Relation).where(
            Relation.observer_id == observer_id,
            Relation.target_id == target_id,
            Relation.day == day,
        )
    )
    if not relation:
        relation = Relation(
            observer_id=observer_id,
            target_id=target_id,
            day=day,
            affinity=50,
            caution=50,
            reflection="",
            evidence_round_ids=[],
        )
        session.add(relation)
    relation.affinity = apply_relation_delta(relation.affinity, affinity_delta)
    relation.caution = apply_relation_delta(relation.caution, caution_delta)
    relation.reflection = reflection
    relation.evidence_round_ids = [*relation.evidence_round_ids, round_id]
    session.commit()
    session.refresh(relation)
    return relation
