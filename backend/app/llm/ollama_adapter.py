import time
from typing import Any

import httpx

from app.core.config import Settings, get_settings
from app.core.errors import LLMTimeoutError, LLMUnavailableError
from app.llm.base import LLMProvider, LLMRequest, LLMResult


class OllamaAdapter(LLMProvider):
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()
        self.base_url = str(self.settings.ollama_base_url).rstrip("/")

    async def list_models(self) -> list[str]:
        try:
            async with httpx.AsyncClient(timeout=5) as client:
                response = await client.get(f"{self.base_url}/api/tags")
                response.raise_for_status()
        except httpx.TimeoutException as exc:
            raise LLMTimeoutError("Ollama model listing timed out") from exc
        except httpx.HTTPError as exc:
            raise LLMUnavailableError("Ollama is not reachable") from exc
        payload = response.json()
        return [item["name"] for item in payload.get("models", []) if "name" in item]

    async def generate(self, request: LLMRequest) -> LLMResult:
        body: dict[str, Any] = {
            "model": request.model,
            "prompt": request.prompt,
            "stream": False,
            "options": {
                "temperature": request.temperature,
                "seed": request.seed,
            },
        }
        if request.schema:
            body["format"] = request.schema
        started = time.monotonic()
        try:
            async with httpx.AsyncClient(timeout=self.settings.llm_timeout_seconds) as client:
                response = await client.post(f"{self.base_url}/api/generate", json=body)
                response.raise_for_status()
        except httpx.TimeoutException as exc:
            raise LLMTimeoutError("Ollama generation timed out") from exc
        except httpx.HTTPError as exc:
            raise LLMUnavailableError("Ollama generation failed") from exc
        payload = response.json()
        return LLMResult(
            text=str(payload.get("response", "")),
            model=request.model,
            duration_ms=int((time.monotonic() - started) * 1000),
        )

