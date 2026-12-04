"""Runtime settings, read from environment variables (see .env.example)."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="", extra="ignore")

    database_url: str = "postgresql://flowboard:flowboard@localhost:5432/flowboard"
    redis_url: str = "redis://localhost:6379/0"
    probe_timeout_s: float = 2.0


@lru_cache
def get_settings() -> Settings:
    return Settings()
