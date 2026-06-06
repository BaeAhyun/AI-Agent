from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.errors import ConflictError
from app.models import Place
from app.persistence.database import get_session

router = APIRouter(prefix="/places", tags=["places"])


class PlaceInput(BaseModel):
    id: str = Field(min_length=2, max_length=40, pattern="^[a-z][a-z0-9_-]+$")
    name: str = Field(min_length=1, max_length=80)
    name_en: str | None = Field(default=None, max_length=80)
    description: str = Field(min_length=1, max_length=500)
    metadata: dict = Field(default_factory=dict)


@router.get("")
def places(request: Request, session: Session = Depends(get_session)) -> dict:
    items = list(session.scalars(select(Place).order_by(Place.id)))
    return {
        "success": True,
        "data": [
            {
                "id": item.id,
                "name": item.name,
                "name_en": item.name_en,
                "description": item.description,
                "metadata": item.metadata_json,
            }
            for item in items
        ],
        "error": None,
        "request_id": request.state.request_id,
    }


@router.post("", status_code=201)
def add_place(
    payload: PlaceInput, request: Request, session: Session = Depends(get_session)
) -> dict:
    place = Place(
        id=payload.id,
        name=payload.name,
        name_en=payload.name_en,
        description=payload.description,
        metadata_json=payload.metadata,
    )
    session.add(place)
    try:
        session.commit()
    except IntegrityError as exc:
        session.rollback()
        raise ConflictError("Place id or name already exists") from exc
    return {
        "success": True,
        "data": payload.model_dump(),
        "error": None,
        "request_id": request.state.request_id,
    }

