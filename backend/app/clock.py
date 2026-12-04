"""Time helpers. The server clock stays UTC; all market-time logic uses Asia/Kolkata."""

from datetime import UTC, datetime
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")


def utc_now() -> datetime:
    return datetime.now(UTC)


def to_ist(ts: datetime) -> datetime:
    if ts.tzinfo is None:
        raise ValueError("naive datetime: attach a timezone before converting")
    return ts.astimezone(IST)
