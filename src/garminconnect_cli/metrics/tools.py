"""Small helpers that the metrics share."""

import math
from collections.abc import Callable
from datetime import date, timedelta
from typing import Any

from garminconnect import GarminConnectConnectionError

from ..errors import EXIT_GARMIN, CliError


def dig(data: Any, *keys: str) -> Any:
    """Return a nested value, or None if a key does not exist."""
    for key in keys:
        data = data.get(key) if isinstance(data, dict) else None
    return data


def num(value: Any, scale: float = 1, digits: int = 0) -> float | int | None:
    """Convert and round a number, or return None. Garmin uses negative numbers for missing data."""
    if not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        return None
    return round(value * scale, digits or None)


def day_range(start: str, end: str | None = None) -> list[str]:
    """Return each day from start to end. Without an end, return only the start."""
    first, last = date.fromisoformat(start), date.fromisoformat(end or start)
    if last < first:
        raise ValueError("The end is before the start")
    return [(first + timedelta(days=number)).isoformat() for number in range((last - first).days + 1)]


def attempt(errors: list[str], source: str, read: Callable[..., Any], *args: Any) -> Any:
    """Call one read. If the query fails, add the source to the errors and return None."""
    try:
        return read(*args)
    except GarminConnectConnectionError as error:
        errors.append(f"{source}: {type(error).__name__}")
        return None


def require_data(errors: list[str], sources: int) -> None:
    """Stop if all sources failed."""
    if len(errors) >= sources:
        raise CliError(EXIT_GARMIN, f"All sources failed. {', '.join(errors)}")
