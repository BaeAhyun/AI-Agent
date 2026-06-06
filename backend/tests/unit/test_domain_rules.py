from app.schemas.planning import PlanningOutput
from app.simulation.clock import SimulationClock
from app.simulation.encounter import build_encounter_groups
from app.simulation.rules import apply_relation_delta
from app.simulation.scheduler import activity_at


class Plan:
    def __init__(self, start: int, end: int, place: str, priority: int = 0) -> None:
        self.start_minute = start
        self.end_minute = end
        self.place_id = place
        self.purpose = place
        self.priority = priority


def test_clock_crosses_day_and_finishes_after_two_days() -> None:
    clock = SimulationClock(day=1, tick=35)
    assert clock.time_label == "23:30"
    clock.next()
    assert (clock.day, clock.tick, clock.time_label) == (2, 0, "06:00")
    for _ in range(36):
        clock.next()
    assert clock.completed


def test_scheduler_uses_half_open_intervals_and_priority() -> None:
    plans = [Plan(360, 420, "alley"), Plan(390, 450, "park", 1)]
    assert activity_at(plans, 390).place_id == "park"
    assert activity_at(plans, 450).place_id == "alley"


def test_encounters_are_deterministic_and_never_exceed_three() -> None:
    locations = {f"cat-{index}": "park" for index in range(7)}
    first = build_encounter_groups(locations, seed=42)
    assert first == build_encounter_groups(locations, seed=42)
    assert all(2 <= len(group) <= 3 for _, group in first)


def test_relation_delta_is_bounded() -> None:
    assert apply_relation_delta(95, 50) == 100
    assert apply_relation_delta(5, -50) == 0


def test_planning_rejects_overlap() -> None:
    try:
        PlanningOutput.model_validate(
            {
                "day": 1,
                "entries": [
                    {"start": "06:00", "end": "08:00", "place_id": "a", "purpose": "x"},
                    {"start": "07:30", "end": "09:00", "place_id": "b", "purpose": "y"},
                ],
            }
        )
    except ValueError:
        return
    raise AssertionError("overlap must be rejected")

