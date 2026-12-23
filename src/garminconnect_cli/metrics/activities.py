"""Metrics of activities."""

import sys
from typing import Any

from ..errors import EXIT_GARMIN, CliError
from ..proxy import ReadOnlyGarmin
from .tools import attempt, day_range, dig, num, require_data

# The field of the metric, the Garmin field, the conversion factor and the number of decimals.
NUMBERS = (
    ("duration_min", "duration", 1 / 60, 1),
    ("moving_min", "movingDuration", 1 / 60, 1),
    ("distance_km", "distance", 1 / 1000, 2),
    ("elevation_gain_m", "elevationGain", 1, 0),
    ("avg_hr", "averageHR", 1, 0),
    ("max_hr", "maxHR", 1, 0),
    ("avg_power", "avgPower", 1, 0),
    ("norm_power", "normPower", 1, 0),
    ("avg_cadence_spm", "averageRunningCadenceInStepsPerMinute", 1, 0),
    ("avg_cycling_cadence_rpm", "averageBikingCadenceInRevPerMinute", 1, 0),
    ("calories", "calories", 1, 0),
    ("aerobic_te", "aerobicTrainingEffect", 1, 1),
    ("anaerobic_te", "anaerobicTrainingEffect", 1, 1),
    ("training_load", "activityTrainingLoad", 1, 1),
    ("total_sets", "totalSets", 1, 0),
    ("total_reps", "totalReps", 1, 0),
)


def activity_row(raw: dict[str, Any]) -> dict[str, Any]:
    """Return the training fields of one activity in minutes and km."""
    start = raw.get("startTimeLocal") or ""
    return {
        "date": start[:10] or None,
        "start_time_local": start or None,
        "activity_id": raw.get("activityId"),
        "name": raw.get("activityName"),
        "type": dig(raw, "activityType", "typeKey"),
    } | {field: num(raw.get(key), scale, digits) for field, key, scale, digits in NUMBERS}


def activities(garmin: ReadOnlyGarmin, start: str, end: str | None = None) -> list[dict[str, Any]]:
    """Return one row for each activity, oldest first."""
    days = day_range(start, end)
    found = garmin.get_activities_by_date(days[0], days[-1], None, "asc")
    rows = []
    for number, raw in enumerate(found, 1):
        row = activity_row(raw)
        if row["date"] in days and row["type"] and row["duration_min"] is not None:
            rows.append(row)
        else:
            print(f"Activity {number} is not valid. The totals are not complete.", file=sys.stderr)
    if found and not rows:
        raise CliError(EXIT_GARMIN, "Garmin sent no valid activity.")
    return rows


def zones(rows: list[dict[str, Any]] | None) -> list[dict[str, Any]] | None:
    """Return the seconds in each zone."""
    if rows is None:
        return None
    return [{"zone": row.get("zoneNumber"), "seconds": num(row.get("secsInZone"), 1, 1)} for row in rows]


def activity(garmin: ReadOnlyGarmin, activity_id: str) -> dict[str, Any]:
    """Return the laps of one activity and the time in each zone."""
    errors: list[str] = []
    laps = dig(attempt(errors, "splits", garmin.get_activity_laps, activity_id), "lapDTOs")
    hr_zones = attempt(errors, "hr_zones", garmin.get_activity_hr_in_timezones, activity_id)
    power_zones = attempt(errors, "power_zones", garmin.get_activity_power_in_timezones, activity_id)
    require_data(errors, 3)
    return {
        "activity_id": activity_id,
        "laps": laps and [
            {
                "lap": lap.get("lapIndex"),
                "duration_s": num(lap.get("duration"), 1, 1),
                "distance_m": num(lap.get("distance"), 1, 1),
                "avg_hr": num(lap.get("averageHR")),
                "avg_power": num(lap.get("averagePower")),
                "avg_speed_m_s": num(lap.get("averageSpeed"), 1, 2),
            }
            for lap in laps
        ],
        "errors": errors,
        "hr_zones": zones(hr_zones),
        "power_zones": zones(power_zones),
    }
