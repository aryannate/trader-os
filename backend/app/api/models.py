"""Response models for the public API contract (docs/SPEC.md, API contract)."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel

MarketState = Literal["pre_open", "open", "closed", "holiday"]
FeedHealth = Literal["live", "delayed", "disconnected"]
DepState = Literal["ok", "down"]


class FeedStatus(BaseModel):
    health: FeedHealth
    last_tick: datetime | None
    subscribed_tokens: int
    reconnects_today: int


class EngineStatus(BaseModel):
    last_compute: datetime | None


class Dependencies(BaseModel):
    postgres: DepState
    redis: DepState


class Status(BaseModel):
    ok: bool
    service: str
    version: str
    server_time_utc: datetime
    market_time_ist: datetime
    # Market state needs the trading calendar (Phase 1); null until then.
    market: MarketState | None
    feed: FeedStatus
    engine: EngineStatus
    deps: Dependencies
