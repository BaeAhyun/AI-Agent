import json
from pathlib import Path


def test_default_demo_has_six_agents_seven_places_and_asymmetric_memories() -> None:
    root = Path(__file__).resolve().parents[3]
    agents = json.loads((root / "backend/app/seed/agents.json").read_text(encoding="utf-8"))
    places = json.loads((root / "backend/app/seed/places.json").read_text(encoding="utf-8"))
    memories = json.loads(
        (root / "backend/app/seed/initial_memories.json").read_text(encoding="utf-8")
    )
    ids = {item["id"] for item in agents}
    assert len(agents) == 6 and len(ids) == 6
    assert len(places) == 7
    assert all(item["knower_id"] != item["owner_id"] for item in memories)
    assert all(item["knower_id"] in ids and item["owner_id"] in ids for item in memories)

