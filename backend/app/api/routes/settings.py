from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel, Field

from app.api.dependencies import settings_from_request
from app.core.config import Settings

router = APIRouter(tags=["settings"])


class SettingsUpdate(BaseModel):
    model_name: str | None = Field(default=None, min_length=1, max_length=120)
    ui_language: str | None = Field(default=None, pattern="^(ko|en)$")
    dialogue_language: str | None = Field(default=None, pattern="^(ko|en)$")
    max_rounds_per_day: int | None = Field(default=None, ge=1, le=100)


def public_settings(settings: Settings) -> dict:
    return {
        "model_name": settings.model_name,
        "ui_language": settings.ui_language,
        "dialogue_language": settings.dialogue_language,
        "max_rounds_per_day": settings.max_rounds_per_day,
        "ollama_base_url": str(settings.ollama_base_url),
    }


@router.get("/settings")
def get_public_settings(
    request: Request, settings: Settings = Depends(settings_from_request)
) -> dict:
    return {
        "success": True,
        "data": public_settings(settings),
        "error": None,
        "request_id": request.state.request_id,
    }


@router.put("/settings")
def update_settings(
    payload: SettingsUpdate,
    request: Request,
    settings: Settings = Depends(settings_from_request),
) -> dict:
    for key, value in payload.model_dump(exclude_none=True).items():
        setattr(settings, key, value)
    return {
        "success": True,
        "data": public_settings(settings),
        "error": None,
        "request_id": request.state.request_id,
    }

