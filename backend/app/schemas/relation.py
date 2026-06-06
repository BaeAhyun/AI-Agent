from pydantic import BaseModel, Field, model_validator


class RelationRead(BaseModel):
    observer_id: str
    target_id: str
    day: int = Field(ge=1, le=2)
    affinity: int = Field(ge=0, le=100)
    caution: int = Field(ge=0, le=100)
    reflection: str
    evidence_round_ids: list[int] = Field(default_factory=list)
    affinity_delta: int | None = None
    caution_delta: int | None = None

    @model_validator(mode="after")
    def not_self(self) -> "RelationRead":
        if self.observer_id == self.target_id:
            raise ValueError("self relation is forbidden")
        return self


class RelationUpdate(RelationRead):
    pass

