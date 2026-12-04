"""Reachability checks for the services the API depends on."""

import asyncio
from collections.abc import Awaitable, Callable

import psycopg
import redis.asyncio as aioredis

Probe = Callable[[], Awaitable[bool]]


def postgres_probe(dsn: str, timeout_s: float) -> Probe:
    async def check() -> bool:
        try:
            async with asyncio.timeout(timeout_s):
                conn = await psycopg.AsyncConnection.connect(
                    dsn, connect_timeout=int(timeout_s) or 1
                )
                async with conn:
                    await conn.execute("select 1")
            return True
        except (OSError, TimeoutError, psycopg.Error):
            return False

    return check


def redis_probe(url: str, timeout_s: float) -> Probe:
    async def check() -> bool:
        client = aioredis.from_url(url, socket_connect_timeout=timeout_s, socket_timeout=timeout_s)
        try:
            async with asyncio.timeout(timeout_s):
                return bool(await client.ping())
        except (OSError, TimeoutError, aioredis.RedisError):
            return False
        finally:
            await client.aclose()

    return check
