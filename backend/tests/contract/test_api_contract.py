from pathlib import Path

from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app
from app.persistence import database


def make_client(tmp_path: Path) -> TestClient:
    database.engine.dispose()
    settings = Settings(db_url=f"sqlite:///{tmp_path / 'test.db'}")
    database.engine = database.create_db_engine(settings.db_url)
    database.SessionLocal.configure(bind=database.engine)
    return TestClient(create_app(settings))


def test_required_endpoints_and_envelope(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        schema = client.get("/openapi.json").json()
        paths = schema["paths"]
        for path in (
            "/api/health",
            "/api/settings",
            "/api/agents",
            "/api/places",
            "/api/simulations",
            "/api/relations",
            "/api/reports/{agent_id}",
            "/api/rounds/{round_id}",
        ):
            assert path in paths
        response = client.get("/api/settings")
        assert response.status_code == 200
        assert set(response.json()) == {"success", "data", "error", "request_id"}


def test_404_and_422_contract(tmp_path: Path) -> None:
    with make_client(tmp_path) as client:
        missing = client.get("/api/rounds/999")
        assert missing.status_code == 404
        assert missing.json()["error"]["code"] == "not_found"
        invalid = client.post("/api/agents", json={})
        assert invalid.status_code == 422

