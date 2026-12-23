"""Metrics of daily recovery."""

from statistics import mean
from typing import Any

from ..proxy import ReadOnlyGarmin
from .tools import attempt, day_range, dig, num, require_data


def by_day(errors: list[str], source: str, rows: list[dict[str, Any]] | None, *fields: str) -> dict[str, Any]:
    """Return the rows by date. If no row has a known field, Garmin changed the response: add an error."""
    rows = rows or []
    if rows and not any(field in row for row in rows for field in fields):
        errors.append(f"{source}: unrecognized response")
    return {row["calendarDate"]: row for row in rows}


def recovery(garmin: ReadOnlyGarmin, start: str, end: str | None = None) -> list[dict[str, Any]]:
    """Return one row for each day with HRV, resting heart rate, sleep, readiness, body battery and stress."""
    days = day_range(start, end)
    period = days[0], days[-1]
    errors: list[str] = []
    snapshots = attempt(errors, "readiness", garmin.get_training_readiness_range, *period) or []
    snapshots = sorted(snapshots, key=lambda snapshot: snapshot.get("timestamp") or "")
    # A later snapshot replaces an earlier one. The morning value comes only from the wake-up snapshots.
    latest = by_day(errors, "readiness", snapshots, "score")
    morning = {row["calendarDate"]: row for row in snapshots if row.get("inputContext") == "AFTER_WAKEUP_RESET"}
    stats = attempt(errors, "stats", garmin.get_daily_summaries, *period)
    stats = by_day(errors, "stats", dig(stats, "data"), "heartRate", "bodyBattery", "stress")
    hrv = attempt(errors, "hrv", garmin.get_hrv_data_range, *period)
    hrv = by_day(errors, "hrv", dig(hrv, "hrvSummaries"), "lastNightAvg", "weeklyAvg")
    sleep = by_day(errors, "sleep", attempt(errors, "sleep", garmin.get_sleep_daily, *period), "values")
    require_data(errors, 4)
    return [
        {
            "date": day,
            "resting_hr": num(dig(stats, day, "heartRate", "restingValue")),
            "hrv_ms": num(dig(hrv, day, "lastNightAvg")),
            "hrv_weekly_avg_ms": num(dig(hrv, day, "weeklyAvg")),
            "hrv_status": dig(hrv, day, "status"),
            "sleep_hours": num(dig(sleep, day, "values", "totalSleepTimeInSeconds"), 1 / 3600, 2),
            "sleep_score": num(dig(sleep, day, "values", "sleepScore")),
            "readiness": num(dig(latest, day, "score")),
            "readiness_level": dig(latest, day, "level"),
            "readiness_time_local": dig(latest, day, "timestampLocal"),
            "morning_readiness": num(dig(morning, day, "score")),
            "body_battery_high": num(dig(stats, day, "bodyBattery", "maxValue")),
            "body_battery_low": num(dig(stats, day, "bodyBattery", "minValue")),
            "stress_avg": num(dig(stats, day, "stress", "avgLevel")),
            "errors": errors,
        }
        for day in days
    ]


def baseline(garmin: ReadOnlyGarmin, start: str, end: str) -> dict[str, Any]:
    """Return the mean and the number of measured days for each recovery value."""
    rows = recovery(garmin, start, end)
    metrics = {}
    for field in ("hrv_ms", "resting_hr", "sleep_hours", "sleep_score", "morning_readiness"):
        values = [row[field] for row in rows if row[field] is not None]
        metrics[field] = {"days": len(values), "mean": round(mean(values), 2) if values else None}
    return {
        "start": rows[0]["date"],
        "end": rows[-1]["date"],
        "days": len(rows),
        "errors": rows[0]["errors"],
        "metrics": metrics,
    }
