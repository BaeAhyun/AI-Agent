from dataclasses import dataclass

DAY_START_MINUTE = 6 * 60
DAY_END_MINUTE = 24 * 60
TICK_MINUTES = 30
TICKS_PER_DAY = (DAY_END_MINUTE - DAY_START_MINUTE) // TICK_MINUTES
MIN_GROUP_SIZE = 2
MAX_GROUP_SIZE = 3
DEFAULT_COOLDOWN_TICKS = 2
DEFAULT_MAX_ROUNDS_PER_DAY = 12
DEFAULT_MEMORY_LIMIT = 30
MAX_RELATION_DELTA = 10


@dataclass(frozen=True)
class SimulationRules:
    cooldown_ticks: int = DEFAULT_COOLDOWN_TICKS
    max_rounds_per_day: int = DEFAULT_MAX_ROUNDS_PER_DAY
    memory_limit: int = DEFAULT_MEMORY_LIMIT
    max_relation_delta: int = MAX_RELATION_DELTA

    def __post_init__(self) -> None:
        if not 0 <= self.cooldown_ticks <= 12:
            raise ValueError("cooldown_ticks must be between 0 and 12")
        if not 1 <= self.max_rounds_per_day <= 100:
            raise ValueError("max_rounds_per_day must be between 1 and 100")
        if not 1 <= self.memory_limit <= 500:
            raise ValueError("memory_limit must be between 1 and 500")
        if not 0 <= self.max_relation_delta <= 25:
            raise ValueError("max_relation_delta must be between 0 and 25")


def clamp_relation(value: int) -> int:
    return min(100, max(0, value))


def apply_relation_delta(value: int, delta: int, maximum: int = MAX_RELATION_DELTA) -> int:
    bounded_delta = min(maximum, max(-maximum, delta))
    return clamp_relation(value + bounded_delta)

