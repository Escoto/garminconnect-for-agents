"""The read-only proxy between the commands and the python-garminconnect library."""

from typing import Any

import garminconnect

# The library methods that the commands can call. Read the library source before you add one.
READS = frozenset(
    {
        "count_activities",
        "get_activities",
        "get_activities_by_date",
        "get_activities_fordate",
        "get_activity",
        "get_activity_details",
        "get_activity_exercise_sets",
        "get_activity_hr_in_timezones",
        "get_activity_laps",
        "get_activity_power_in_timezones",
        "get_activity_split_summaries",
        "get_activity_splits",
        "get_activity_typed_splits",
        "get_activity_weather",
        "get_all_day_stress",
        "get_body_battery",
        "get_body_battery_events",
        "get_calories_daily",
        "get_daily_body_battery_stats",
        "get_daily_heart_rate_stats",
        "get_daily_steps",
        "get_daily_stress_stats",
        "get_daily_summaries",
        "get_fastest_splits",
        "get_heart_rates",
        "get_hrv_data",
        "get_hrv_data_range",
        "get_intensity_minutes_data",
        "get_last_activity",
        "get_progress_summary_between_dates",
        "get_respiration_data",
        "get_rhr_daily",
        "get_rhr_day",
        "get_sleep_daily",
        "get_sleep_data",
        "get_sleep_scores_daily",
        "get_sleep_stats_overall",
        "get_spo2_data",
        "get_stats",
        "get_steps_data",
        "get_stress_data",
        "get_training_load_activities",
        "get_unit_system",
        "get_user_summary",
        "get_user_timezone",
        "get_week_average_resting_hr",
        "get_weekly_stress",
        "today",
    }
)


class ReadOnlyGarmin:
    """Pass permitted reads to the library client and refuse all other calls."""

    def __init__(self, client: garminconnect.Garmin) -> None:
        """Keep the library client that does the work."""
        self._client = client

    def __getattr__(self, name: str) -> Any:
        """Return a permitted library method."""
        if name not in READS:
            raise AttributeError(f"{name} is not a permitted read")
        return getattr(self._client, name)
