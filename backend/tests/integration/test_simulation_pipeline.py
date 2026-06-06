import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import Settings
from app.models import Agent, Place, Plan
from app.persistence.database import Base, create_db_engine
from app.services.planning_service import create_fallback_plans
from app.services.simulation_service import create_simulation, plan_simulation, run_one_tick
from app.simulation.scheduler import activity_at


def test_seed_shapes_and_fallback_planning(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[3]
    agents = json.loads((root / "backend/app/seed/agents.json").read_text(encoding="utf-8"))
    places = json.loads((root / "backend/app/seed/places.json").read_text(encoding="utf-8"))
    assert len(agents) == 6
    assert len(places) == 7

    engine = create_db_engine(f"sqlite:///{tmp_path / 'pipeline.db'}")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add_all(Agent(**item) for item in agents)
        for item in places:
            values = dict(item)
            values["metadata_json"] = values.pop("metadata")
            session.add(Place(**values))
        session.commit()
        assert create_fallback_plans(session, 1) == 6
        first_agent = agents[0]["id"]
        plans = list(session.scalars(select(Plan).where(Plan.agent_id == first_agent)))
        assert activity_at(plans, 360).place_id in {place["id"] for place in places}


def test_simulation_can_advance_multiple_ticks(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[3]
    agents = json.loads((root / "backend/app/seed/agents.json").read_text(encoding="utf-8"))
    places = json.loads((root / "backend/app/seed/places.json").read_text(encoding="utf-8"))
    engine = create_db_engine(f"sqlite:///{tmp_path / 'ticks.db'}")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        session.add_all(Agent(**item) for item in agents)
        for item in places:
            values = dict(item)
            values["metadata_json"] = values.pop("metadata")
            session.add(Place(**values))
        session.commit()
        settings = Settings(db_url=f"sqlite:///{tmp_path / 'ticks.db'}")
        simulation = plan_simulation(session, create_simulation(session, settings))
        run_one_tick(session, simulation, settings)
        result = run_one_tick(session, simulation, settings)
        assert result.current_tick == 2
