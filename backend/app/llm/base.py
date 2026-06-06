from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class LLMRequest:
    prompt: str
    model: str
    temperature: float
    seed: int | None = None
    schema: dict[str, Any] | None = None


@dataclass(frozen=True)
class LLMResult:
    text: str
    model: str
    duration_ms: int | None = None


class LLMProvider(ABC):
    @abstractmethod
    async def generate(self, request: LLMRequest) -> LLMResult:
        raise NotImplementedError

    @abstractmethod
    async def list_models(self) -> list[str]:
        raise NotImplementedError

