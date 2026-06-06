import re

from pydantic import BaseModel, ConfigDict, Field, field_validator

ID_PATTERN = re.compile(r"^[a-z][a-z0-9_-]{1,39}$")


class InitialMemoryInput(BaseModel):
    knower_id: str
    owner_id: str
    fact: str = Field(min_length=2, max_length=500)
    source_agent_id: str | None = None
    source_type: str = "initial"
    confidence: float = Field(default=1, ge=0, le=1)


class AgentBase(BaseModel):
    name: str = Field(min_length=1, max_length=80)
    name_en: str | None = Field(default=None, max_length=80)
    age: int = Field(ge=0, le=40)
    role: str = Field(min_length=1, max_length=120)
    personality: str = Field(min_length=1, max_length=1000)
    speech_style: str = Field(min_length=1, max_length=1000)


class AgentCreate(AgentBase):
    id: str
    initial_memories: list[InitialMemoryInput] = Field(default_factory=list)

    @field_validator("id")
    @classmethod
    def valid_id(cls, value: str) -> str:
        if not ID_PATTERN.fullmatch(value):
            raise ValueError("id must use lowercase letters, numbers, '_' or '-'")
        return value


class AgentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=80)
    name_en: str | None = Field(default=None, max_length=80)
    age: int | None = Field(default=None, ge=0, le=40)
    role: str | None = Field(default=None, min_length=1, max_length=120)
    personality: str | None = Field(default=None, min_length=1, max_length=1000)
    speech_style: str | None = Field(default=None, min_length=1, max_length=1000)


class AgentRead(AgentBase):
    model_config = ConfigDict(from_attributes=True)
    id: str

