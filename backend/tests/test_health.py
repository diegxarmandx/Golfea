import pytest
from fastapi.testclient import TestClient

from app.config import Settings
from app.database import database_url
from app.main import create_app


def test_health_does_not_require_database() -> None:
    with TestClient(create_app(Settings(database_url=""))) as client:
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


def test_unknown_route_has_safe_error() -> None:
    with TestClient(create_app(Settings())) as client:
        response = client.get("/api/v1/unknown")
        assert response.status_code == 404
        assert response.json()["error"]["code"] == "http_error"


def test_cors_rejects_untrusted_origin() -> None:
    with TestClient(
        create_app(Settings(cors_origins=["http://localhost:8081"]))
    ) as client:
        response = client.get(
            "/api/v1/health", headers={"Origin": "https://example.org"}
        )
        assert "access-control-allow-origin" not in response.headers


def test_database_configuration_requires_a_url() -> None:
    with pytest.raises(ValueError, match="DATABASE_URL is required"):
        database_url(Settings(database_url=""))


def test_database_configuration_uses_psycopg() -> None:
    url = database_url(Settings(database_url="postgresql://localhost:54322/postgres"))
    assert url.drivername == "postgresql+psycopg"
    assert url.port == 54322
