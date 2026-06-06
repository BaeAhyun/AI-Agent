from fastapi import APIRouter, Depends, Query, Request
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Relation
from app.persistence.database import get_session

router = APIRouter(prefix="/relations", tags=["relations"])


@router.get("")
def relations(
    request: Request,
    observer_id: str | None = Query(default=None),
    target_id: str | None = Query(default=None),
    session: Session = Depends(get_session),
) -> dict:
    statement = select(Relation).order_by(
        Relation.observer_id, Relation.target_id, Relation.day
    )
    if observer_id:
        statement = statement.where(Relation.observer_id == observer_id)
    if target_id:
        statement = statement.where(Relation.target_id == target_id)
    items = list(session.scalars(statement))
    previous: dict[tuple[str, str], Relation] = {}
    data = []
    for item in items:
        key = (item.observer_id, item.target_id)
        old = previous.get(key)
        data.append(
            {
                "observer_id": item.observer_id,
                "target_id": item.target_id,
                "day": item.day,
                "affinity": item.affinity,
                "caution": item.caution,
                "reflection": item.reflection,
                "evidence_round_ids": item.evidence_round_ids,
                "affinity_delta": item.affinity - old.affinity if old else None,
                "caution_delta": item.caution - old.caution if old else None,
            }
        )
        previous[key] = item
    return {
        "success": True,
        "data": data,
        "error": None,
        "request_id": request.state.request_id,
    }

