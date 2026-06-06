import random
from collections import defaultdict


def build_encounter_groups(
    locations: dict[str, str],
    *,
    seed: int,
    recent_groups: set[frozenset[str]] | None = None,
    max_groups: int | None = None,
) -> list[tuple[str, tuple[str, ...]]]:
    by_place: dict[str, list[str]] = defaultdict(list)
    for agent_id, place_id in locations.items():
        by_place[place_id].append(agent_id)

    rng = random.Random(seed)
    groups: list[tuple[str, tuple[str, ...]]] = []
    cooldown = recent_groups or set()
    for place_id in sorted(by_place):
        agents = sorted(by_place[place_id])
        rng.shuffle(agents)
        while len(agents) >= 2:
            size = 3 if len(agents) == 3 or len(agents) >= 5 else 2
            candidate = tuple(sorted(agents[:size]))
            del agents[:size]
            if frozenset(candidate) not in cooldown:
                groups.append((place_id, candidate))

    rng.shuffle(groups)
    return groups if max_groups is None else groups[:max_groups]

