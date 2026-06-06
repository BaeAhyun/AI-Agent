from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol


class PlanLike(Protocol):
    start_minute: int
    end_minute: int
    place_id: str
    purpose: str
    priority: int


@dataclass(frozen=True)
class ScheduledActivity:
    place_id: str
    purpose: str


def activity_at(
    plans: Sequence[PlanLike], minute: int, default_place_id: str = "alley"
) -> ScheduledActivity:
    matches = [plan for plan in plans if plan.start_minute <= minute < plan.end_minute]
    if not matches:
        return ScheduledActivity(default_place_id, "자유 시간")
    selected = max(matches, key=lambda plan: plan.priority)
    return ScheduledActivity(selected.place_id, selected.purpose)
