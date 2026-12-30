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
        "get_activity_connect_iq_fields",
        "get_activity_details",
        "get_activity_event_types",
        "get_activity_exercise_sets",
        "get_activity_hr_in_timezones",
        "get_activity_images",
        "get_activity_jump_details",
        "get_activity_laps",
        "get_activity_map_details",
        "get_activity_polyline",
        "get_activity_polyline_full_resolution",
        "get_activity_power_in_timezones",
        "get_activity_rounds",
        "get_activity_segments",
        "get_activity_split_summaries",
        "get_activity_splits",
        "get_activity_stamina_time_in_zones",
        "get_activity_step_details",
        "get_activity_subsecond_details",
        "get_activity_swim_details",
        "get_activity_time_in_gear",
        "get_activity_type_for_fit_sport",
        "get_activity_typed_splits",
        "get_activity_types",
        "get_activity_weather",
        "get_activity_workouts",
        "get_adjacent_activities",
        "get_all_day_stress",
        "get_available_metrics",
        "get_body_battery",
        "get_body_battery_events",
        "get_body_composition",
        "get_calories_daily",
        "get_cycling_ftp",
        "get_daily_body_battery_stats",
        "get_daily_heart_rate_stats",
        "get_daily_steps",
        "get_daily_stress_stats",
        "get_daily_summaries",
        "get_daily_training_status",
        "get_endurance_score",
        "get_fastest_splits",
        "get_favorite_activities",
        "get_fitness_age_details",
        "get_functional_threshold_power_range",
        "get_heart_rate_zones",
        "get_heart_rates",
        "get_hill_score",
        "get_hrv_data",
        "get_hrv_data_range",
        "get_intensity_minutes_data",
        "get_lactate_threshold",
        "get_last_activity",
        "get_latest_weight",
        "get_max_metrics",
        "get_max_metrics_latest",
        "get_max_metrics_range",
        "get_morning_training_readiness",
        "get_multi_day_activities",
        "get_multi_day_activity",
        "get_multi_day_activity_activities",
        "get_multi_day_activity_daily_stats",
        "get_multi_day_activity_elevation",
        "get_multi_day_activity_for_activity",
        "get_multi_day_activity_lifetime_stats",
        "get_multi_day_activity_map",
        "get_multi_day_activity_notes",
        "get_multi_day_activity_totals",
        "get_power_zones",
        "get_progress_summary_between_dates",
        "get_race_predictions",
        "get_respiration_data",
        "get_rhr_daily",
        "get_rhr_day",
        "get_running_tolerance",
        "get_sleep_daily",
        "get_sleep_data",
        "get_sleep_scores_daily",
        "get_sleep_stats_overall",
        "get_spo2_data",
        "get_stamina_curve",
        "get_stats",
        "get_steps_data",
        "get_stress_data",
        "get_training_four_week_load_balance",
        "get_training_load_activities",
        "get_training_readiness",
        "get_training_readiness_range",
        "get_training_status",
        "get_unit_system",
        "get_user_summary",
        "get_user_timezone",
        "get_week_average_resting_hr",
        "get_weekly_activity_stats",
        "get_weekly_stress",
        "get_weekly_training_status",
        "get_weigh_ins",
        "search_activities",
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
