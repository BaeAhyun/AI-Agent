from pydantic import BaseModel, Field, model_validator

DAY_START = 6 * 60
DAY_END = 24 * 60


def parse_time(value: str) -> int:
    try:
        hour, minute = (int(part) for part in value.split(":", 1))
    except (ValueError, TypeError) as exc:
        raise ValueError("time must use HH:MM") from exc
    if not (0 <= hour <= 23 and minute in (0, 30)):
        raise ValueError("time must be a 30-minute boundary")
    return hour * 60 + minute


class PlanEntry(BaseModel):
    start: str
    end: str
    place_id: str
    purpose: str = Field(min_length=1, max_length=300)
    priority: int = Field(default=0, ge=0, le=10)

    @model_validator(mode="after")
    def validate_interval(self) -> "PlanEntry":
        start, end = parse_time(self.start), parse_time(self.end)
        if start < DAY_START or end > DAY_END or start >= end:
            raise ValueError("plan must be inside 06:00-24:00 with start before end")
        return self


class PlanningOutput(BaseModel):
    day: int = Field(ge=1, le=2)
    entries: list[PlanEntry] = Field(min_length=1)

    @model_validator(mode="after")
    def no_overlap(self) -> "PlanningOutput":
        intervals = sorted((parse_time(e.start), parse_time(e.end)) for e in self.entries)
        if any(
            current[1] > following[0]
            for current, following in zip(intervals, intervals[1:], strict=False)
        ):
            raise ValueError("plan entries overlap")
        return self
