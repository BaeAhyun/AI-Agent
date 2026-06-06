from pydantic import BaseModel, Field, model_validator


class ConversationMessage(BaseModel):
    speaker_id: str
    content: str = Field(min_length=1, max_length=1000)
    sequence: int = Field(ge=0)


class ConversationRequest(BaseModel):
    participant_ids: list[str] = Field(min_length=2, max_length=3)
    place_id: str
    first_meeting: bool = False
    topic: str | None = Field(default=None, max_length=200)
    turn_limit: int = Field(default=3, ge=1, le=6)

    @model_validator(mode="after")
    def unique_participants(self) -> "ConversationRequest":
        if len(set(self.participant_ids)) != len(self.participant_ids):
            raise ValueError("participants must be unique")
        return self


class ConversationOutput(BaseModel):
    messages: list[ConversationMessage]

