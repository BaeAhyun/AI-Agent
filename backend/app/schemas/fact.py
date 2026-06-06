from enum import Enum

from pydantic import BaseModel, Field, field_validator


class FactSource(str, Enum):
    spoken = "spoken"
    observed = "observed"
    initial = "initial"
    event = "event"


class FactItem(BaseModel):
    owner_id: str
    fact: str = Field(min_length=2, max_length=500)
    source_agent_id: str | None = None
    source_type: FactSource
    confidence: float = Field(ge=0, le=1)

    @field_validator("fact")
    @classmethod
    def reject_empty_or_speculative(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("fact cannot be empty")
        if normalized.startswith(("아마 ", "추측:", "maybe ", "probably ")):
            raise ValueError("speculation is not a fact")
        return normalized


class FactExtractionOutput(BaseModel):
    facts: list[FactItem] = Field(default_factory=list)

