from dataclasses import dataclass

from app.simulation.rules import DAY_START_MINUTE, TICK_MINUTES, TICKS_PER_DAY


@dataclass
class SimulationClock:
    day: int = 1
    tick: int = 0
    paused: bool = False

    @property
    def minute(self) -> int:
        return DAY_START_MINUTE + self.tick * TICK_MINUTES

    @property
    def time_label(self) -> str:
        hour, minute = divmod(self.minute, 60)
        return f"{hour:02d}:{minute:02d}"

    @property
    def completed(self) -> bool:
        return self.day > 2

    def next(self) -> "SimulationClock":
        if self.paused or self.completed:
            return self
        self.tick += 1
        if self.tick >= TICKS_PER_DAY:
            self.day += 1
            self.tick = 0
        return self

    def pause(self) -> None:
        self.paused = True

    def resume(self) -> None:
        self.paused = False

    def serialize(self) -> dict[str, int | bool]:
        return {"day": self.day, "tick": self.tick, "paused": self.paused}

    @classmethod
    def restore(cls, data: dict[str, int | bool]) -> "SimulationClock":
        return cls(day=int(data["day"]), tick=int(data["tick"]), paused=bool(data["paused"]))

