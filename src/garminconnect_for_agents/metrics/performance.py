"""Metrics of performance."""

from datetime import date, timedelta
from typing import Any

from ..proxy import ReadOnlyGarmin
from .tools import attempt, dig, num, require_data

VO2_MAX_DAYS = 90
RACES = {"5k": "time5K", "10k": "time10K", "half": "timeHalfMarathon", "marathon": "timeMarathon"}


def as_rows(data: Any) -> list[dict[str, Any]]:
    """Return a list, because Garmin sends one object for the latest value and a list for a range."""
    return [data] if isinstance(data, dict) else data or []


def latest_vo2_max(rows: list[dict[str, Any]], kind: str, day: str) -> dict[str, Any]:
    """Return the newest VO2 max record of one kind on or before the day."""
    newest = {"value": None, "date": "", "sport": None}
    for row in rows:
        record = row.get(kind) or {}
        measured = record.get("calendarDate") or ""
        value = num(record.get("vo2MaxPreciseValue") or record.get("vo2MaxValue"), 1, 1)
        if value is not None and newest["date"] < measured <= day:
            newest = {"value": value, "date": measured, "sport": record.get("sport")}
    return newest | {"date": newest["date"] or None}


def performance(garmin: ReadOnlyGarmin, day: str | None = None) -> dict[str, Any]:
    """Return the latest VO2 max and the race times. Without a day, return the values of today."""
    errors: list[str] = []
    if day:
        first = (date.fromisoformat(day) - timedelta(days=VO2_MAX_DAYS - 1)).isoformat()
        vo2_max = attempt(errors, "max_metrics", garmin.get_max_metrics_range, first, day)
        races = attempt(errors, "race_predictions", garmin.get_race_predictions, day, day, "daily")
    else:
        vo2_max = attempt(errors, "max_metrics", garmin.get_max_metrics_latest)
        races = attempt(errors, "race_predictions", garmin.get_race_predictions)
    require_data(errors, 2)
    mode, day = "dated" if day else "latest", day or garmin.today().isoformat()
    overall = latest_vo2_max(as_rows(vo2_max), "generic", day)
    cycling = latest_vo2_max(as_rows(vo2_max), "cycling", day)
    race = next(iter(as_rows(races)), None)
    return {
        "date": day,
        "mode": mode,
        "errors": errors,
        "vo2_max": overall["value"],
        "vo2_max_date": overall["date"],
        "vo2_max_sport": overall["sport"] and overall["sport"].lower(),
        "cycling_vo2_max": cycling["value"],
        "cycling_vo2_max_date": cycling["date"],
        "prediction_date": dig(race, "calendarDate"),
        "race_seconds": {name: num(dig(race, field)) for name, field in RACES.items()},
    }
