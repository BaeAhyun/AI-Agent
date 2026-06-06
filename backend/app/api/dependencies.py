from typing import cast

from fastapi import Request

from app.core.config import Settings


def settings_from_request(request: Request) -> Settings:
    return cast(Settings, request.app.state.settings)
