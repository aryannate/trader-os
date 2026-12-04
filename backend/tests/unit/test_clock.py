from datetime import UTC, datetime

import pytest

from app.clock import IST, to_ist


def test_market_open_in_utc_maps_to_0915_ist() -> None:
    assert to_ist(datetime(2026, 12, 4, 3, 45, tzinfo=UTC)) == datetime(
        2026, 12, 4, 9, 15, tzinfo=IST
    )


def test_naive_datetime_rejected() -> None:
    with pytest.raises(ValueError, match="naive"):
        to_ist(datetime(2026, 12, 4, 9, 15))  # noqa: DTZ001
