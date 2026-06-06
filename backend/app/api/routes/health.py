from fastapi import APIRouter, Depends, Request
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.api.dependencies import settings_from_request
from app.core.config import Settings
from app.llm.ollama_adapter import OllamaAdapter
from app.persistence.database import get_session

router = APIRouter(tags=["health"])


@router.get("/health")
async def health(
    request: Request,
    settings: Settings = Depends(settings_from_request),
    session: Session = Depends(get_session),
) -> dict:
    session.execute(text("SELECT 1"))
    ollama_status = "error"
    models: list[str] = []
    try:
        models = await OllamaAdapter(settings).list_models()
        ollama_status = "ready" if settings.model_name in models else "not_installed"
    except Exception:
        ollama_status = "error"
    return {
        "success": True,
        "data": {
            "backend": "ready",
            "database": "ready",
            "ollama": ollama_status,
            "model": settings.model_name,
            "models": models,
        },
        "error": None,
        "request_id": request.state.request_id,
    }

