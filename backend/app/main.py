"""FastAPI application entry point: `uvicorn app.main:app`."""

from fastapi import FastAPI

from app import __version__
from app.api.probes import Probe, postgres_probe, redis_probe
from app.api.routes import router
from app.settings import Settings, get_settings


def create_app(
    settings: Settings | None = None,
    *,
    pg_probe: Probe | None = None,
    rd_probe: Probe | None = None,
) -> FastAPI:
    cfg = settings or get_settings()
    app = FastAPI(
        title="Market Flow Board API",
        version=__version__,
        docs_url="/api/docs",
        openapi_url="/api/openapi.json",
        redoc_url=None,
    )
    app.state.postgres_probe = pg_probe or postgres_probe(cfg.database_url, cfg.probe_timeout_s)
    app.state.redis_probe = rd_probe or redis_probe(cfg.redis_url, cfg.probe_timeout_s)
    app.include_router(router)
    return app


app = create_app()
