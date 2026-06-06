from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.api.dependencies import settings_from_request
from app.core.config import Settings
from app.persistence.database import get_session
from app.services.report_service import (
    build_report,
    render_json,
    render_markdown,
    safe_report_filename,
)

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/{agent_id}")
def report(
    agent_id: str,
    request: Request,
    format: str = Query(default="json", pattern="^(json|markdown)$"),
    download: bool = False,
    session: Session = Depends(get_session),
    settings: Settings = Depends(settings_from_request),
) -> object:
    value = build_report(session, agent_id, settings.model_name)
    extension = "md" if format == "markdown" else "json"
    content = render_markdown(value) if format == "markdown" else render_json(value)
    if download:
        media_type = "text/markdown" if format == "markdown" else "application/json"
        filename = safe_report_filename(agent_id, extension)
        return Response(
            content,
            media_type=media_type,
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )
    return {
        "success": True,
        "data": {"format": format, "content": content, "report": value.model_dump()},
        "error": None,
        "request_id": request.state.request_id,
    }

