from datetime import datetime, timedelta

from fastapi.testclient import TestClient

from app.api.probes import Probe
from app.main import create_app


def _probe(result: bool) -> Probe:
    async def check() -> bool:
        return result

    return check


def test_status_all_ok() -> None:
    client = TestClient(create_app(pg_probe=_probe(True), rd_probe=_probe(True)))
    resp = client.get("/api/v1/status")
    assert resp.status_code == 200
    body = resp.json()
    assert body["ok"] is True
    assert body["deps"] == {"postgres": "ok", "redis": "ok"}
    assert body["feed"]["health"] == "disconnected"
    assert body["market"] is None


def test_status_reports_down_dependency() -> None:
    client = TestClient(create_app(pg_probe=_probe(False), rd_probe=_probe(True)))
    body = client.get("/api/v1/status").json()
    assert body["ok"] is False
    assert body["deps"]["postgres"] == "down"


def test_status_times_are_utc_and_ist() -> None:
    client = TestClient(create_app(pg_probe=_probe(True), rd_probe=_probe(True)))
    body = client.get("/api/v1/status").json()
    utc = datetime.fromisoformat(body["server_time_utc"])
    ist = datetime.fromisoformat(body["market_time_ist"])
    assert utc.utcoffset() == timedelta(0)
    assert ist.utcoffset() == timedelta(hours=5, minutes=30)
    assert utc == ist


def test_unreachable_services_report_down() -> None:
    # Real probes against closed ports must fail fast, not raise.
    from app.settings import Settings

    cfg = Settings(
        database_url="postgresql://x:y@127.0.0.1:1/z",
        redis_url="redis://127.0.0.1:1/0",
        probe_timeout_s=1.0,
    )
    body = TestClient(create_app(cfg)).get("/api/v1/status").json()
    assert body["deps"] == {"postgres": "down", "redis": "down"}
