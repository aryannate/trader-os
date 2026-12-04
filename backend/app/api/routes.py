"""REST routes under /api/v1."""

import asyncio

from fastapi import APIRouter, Request

from app import __version__
from app.api.models import Dependencies, EngineStatus, FeedStatus, Status
from app.api.probes import Probe
from app.clock import to_ist, utc_now

router = APIRouter(prefix="/api/v1")


@router.get("/status")
async def status(request: Request) -> Status:
    pg_probe: Probe = request.app.state.postgres_probe
    rd_probe: Probe = request.app.state.redis_probe
    pg_ok, rd_ok = await asyncio.gather(pg_probe(), rd_probe())
    now = utc_now()
    return Status(
        ok=pg_ok and rd_ok,
        service="flowboard-api",
        version=__version__,
        server_time_utc=now,
        market_time_ist=to_ist(now),
        market=None,
        # No ingest worker exists yet (Phase 1), so the feed is reported as disconnected.
        feed=FeedStatus(
            health="disconnected", last_tick=None, subscribed_tokens=0, reconnects_today=0
        ),
        engine=EngineStatus(last_compute=None),
        deps=Dependencies(postgres="ok" if pg_ok else "down", redis="ok" if rd_ok else "down"),
    )
