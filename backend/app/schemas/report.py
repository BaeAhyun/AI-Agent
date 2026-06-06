from enum import Enum

from pydantic import BaseModel, Field


class ReportFormat(str, Enum):
    markdown = "markdown"
    json = "json"


class TargetReport(BaseModel):
    target_id: str
    facts: list[str] = Field(default_factory=list)
    affinity: int
    caution: int
    reflection: str


class AgentReport(BaseModel):
    subject_agent_id: str
    model: str
    period: str
    targets: list[TargetReport]

