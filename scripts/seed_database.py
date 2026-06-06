import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from sqlalchemy import select  # noqa: E402

from app.models import Agent, Memory, Place  # noqa: E402
from app.persistence.database import SessionLocal, init_db  # noqa: E402


def load(name: str) -> list[dict]:
    path = ROOT / "backend" / "app" / "seed" / name
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    init_db()
    with SessionLocal() as session:
        for item in load("agents.json"):
            if not session.get(Agent, item["id"]):
                session.add(Agent(**item))
        for item in load("places.json"):
            if not session.get(Place, item["id"]):
                values = dict(item)
                values["metadata_json"] = values.pop("metadata")
                session.add(Place(**values))
        session.commit()

        existing = {
            (memory.knower_id, memory.owner_id, memory.fact)
            for memory in session.scalars(select(Memory))
        }
        for item in load("initial_memories.json"):
            key = (item["knower_id"], item["owner_id"], item["fact"])
            if key not in existing:
                session.add(Memory(**item))
        session.commit()
    print("Seed data is ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

