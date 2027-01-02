# Known limitations

This page lists the known limitations of the methods that `call` can use, with library version 0.3.24. When you find a new limitation, add it here.

## Date ranges and counts

If the library refuses a value, the exit code is 2. If Garmin refuses it, the exit code is 6. The number of days in a range includes the start date and the end date.

| Method | Limitation | Refused by |
|---|---|---|
| `get_activities` | `limit` is 1000 at most. | Library |
| `get_available_badge_challenges`, `get_available_virtual_challenges`, `get_badge_challenges`, `get_completed_virtual_challenges`, `get_goals`, `get_inprogress_virtual_challenges`, `get_non_completed_badge_challenges` | `start` is 1 or more. | Library |
| `get_body_battery` | The range is 31 days at most. | Garmin |
| `get_cycling_ability_range` | With the `DAILY` aggregation, the range is 31 days at most. | Garmin |
| `get_daily_body_battery_stats` | The range is 28 days at most. | Garmin |
| `get_daily_floors_stats` | The range is 28 days at most. | Garmin |
| `get_daily_heart_rate_stats` | The range is 28 days at most. | Garmin |
| `get_daily_hydration_stats` | The range is 31 days at most. | Garmin |
| `get_daily_intensity_minutes_stats` | The range is 31 days at most. | Garmin |
| `get_daily_respiration_stats` | The range is 31 days at most. | Garmin |
| `get_daily_stress_stats` | The range is 28 days at most. | Garmin |
| `get_daily_summaries` | The range is 366 days at most. | Garmin |
| `get_device_solar_data` | The range is 8 days at most. For a longer range, the message incorrectly tells you to try again later. | Garmin |
| `get_device_solar_gain` | The range is 32 days at most. | Garmin |
| `get_fitness_age_daily` | The range is 29 days at most. | Garmin |
| `get_fitness_age_weekly` | `weeks` is 52 at most. | Garmin |
| `get_hourly_intensity_minutes` | `days` is 7 at most. | Library |
| `get_hourly_intensity_minutes` | All the days must be in the same calendar week. | Garmin |
| `get_lifestyle_logging_stats` | `end` is 31 days after `start` at most. | Library |
| `get_menstrual_calendar_data` | The range is 92 days at most. | Garmin |
| `get_menstrual_reports` | `number_of_cycles` is 1, 6 or 12. | Library |
| `get_multi_day_activity_notes` | Give `start` and `end` together, or give neither. | Library |
| `get_nutrition_meals_range` | The range is 182 days at most. | Garmin |
| `get_power_to_weight_range` | The range is 367 days at most. | Garmin |
| `get_race_predictions` | `enddate` is 366 days after `startdate` at most. | Library |
| `get_running_economy_range` | The range is 366 days at most. | Garmin |
| `get_sleep_scores_weekly` | `weeks` is 52 at most. | Library |
| `get_workout_schedule_export` | If you give `end`, also give `start`. Without `end`, the result has approximately five weeks. | Library |

## Arguments that you cannot use

The library accepts these arguments only by name. `call` sends arguments only by position.

| Method | Arguments |
|---|---|
| `get_functional_threshold_power_range` | `sport`, `aggregation` |
| `get_lactate_threshold` | All. The method gives only the latest values. |
| `get_menstrual_reports` | `next_report`, `report_type`, `today_calendar_date` |
| `get_training_load_activities` | `metrics`, `activitytype` |
| `get_workouts` | `my_workouts_only`, `shared_workouts_only`, `include_atp`, `order_by`, `order_seq`, `sport_type_keys` |
| `search_activities` | All filters. You can use only `start` and `limit`. |
| `search_training_plans` | All filters. You can use only `start`, `limit` and `locale`. |

## Incorrect IDs

These methods do not tell you clearly that an ID does not exist.

| Method | Result for an ID that does not exist |
|---|---|
| `get_activity_gear_v2` | Exit code 0 and an empty list |
| `get_device_app_info` | Exit code 0 and an empty object |
| `get_device_displayed_activities` | Exit code 0 and an empty list |
| `get_device_settings` | Exit code 0 and default settings. They look like the settings of a real device. |
| `get_device_solar_gain` | Exit code 0 and an object without data |
| `get_dog_stats` | Exit code 0 and a result without activities |
| `get_gear_activities` | Exit code 0 and an empty list |
| `get_gear_defaults` | Exit code 0 and an empty list |
| `get_gear_stats` | Exit code 0 and an empty object |
| `get_golf_scorecard` | Exit code 0 and an empty object |
| `get_health_snapshot` | Exit code 0 and an empty object |
| `get_health_snapshot_epochs` | Exit code 0 and an object |
| `get_multi_day_activity` | Exit code 6 and `Garmin has a server error. Try again later.` Do not try again. |
| `get_multi_day_activity_elevation` | The same as `get_multi_day_activity` |
| `get_multi_day_activity_map` | The same as `get_multi_day_activity` |
| `get_user_device` | Exit code 0 and an object |

## Not tested with real data

| Method | Cause |
|---|---|
| `get_ecg`, `get_ecg_daily`, `get_ecg_list` | Garmin refused all requests with exit code 6. The probable cause is that the test account has no ECG data. |
| `get_multi_day_activity`, `get_multi_day_activity_activities`, `get_multi_day_activity_daily_stats`, `get_multi_day_activity_elevation`, `get_multi_day_activity_map`, `get_multi_day_activity_notes`, `get_multi_day_activity_totals` | The test account has no multi-day activity. |
| `get_one_rep_max_history` | The test account has no one-rep-max data. Garmin answers with exit code 6 and `Garmin has no data for this request.` |
| `get_adaptive_workout`, `get_scheduled_adaptive_plan_workouts` | The test account has no Garmin Coach workout. |
| `get_dog` | The test account has no dog. Garmin refuses an ID that does not exist. |
| `get_golf_scorecard`, `get_golf_shot_data` | The test account has no golf round. For an ID that does not exist, Garmin refuses `get_golf_shot_data`. |

## Methods that Garmin refused

Garmin refused these methods with exit code 6. The probable cause is that nutrition logging needs a Garmin Connect+ subscription. The test account does not have this subscription.

- `calculate_nutrition_goals`
- `get_custom_food`
- `get_custom_food_serving_units`
- `get_custom_foods`
- `get_custom_meal`
- `get_custom_meals`
- `get_food_autocomplete`
- `get_micronutrient_guidance`
- `get_nutrition_countries_and_languages`
- `get_nutrition_favorites`
- `get_nutrition_metadata`
- `get_recent_foods`
- `get_recipe`
- `get_recipes`
- `lookup_food_by_barcode`
- `parse_food_description`
- `search_foods`

## Other limitations

| Method | Limitation |
|---|---|
| `get_calendar_event` | Garmin has no data for the IDs that `get_calendar_events` gives. See the example below. |
| `get_gear`, `get_gear_defaults` | They need the profile number of the user. It is `userProfileId` in the result of `get_user_summary`. |
| `get_gear_activities` | It gives 1000 activities at most, also if `limit` is larger. |
| `get_gear_list` | Without `gear_statuses`, it gives only active gear. For retired gear, give `["RETIRED"]`. |
| `get_golf_club_stats` | `limit` has no effect. The result always has all the clubs. |
| `get_golf_shot_data` | If `hole_numbers` has a hole from 10 to 18, the result has all 18 holes. |
| `get_next_scheduled_workout` | It looks only in this month and the next month. It does not find all the workouts of an adaptive plan. |
| `get_personal_record` | `months` has no effect. With `include_history`, the result always has the full history. |
| `get_training_plan_by_id` | Garmin refuses adaptive plans and plans that the user does not have. Use `get_adaptive_training_plan_by_id`. It accepts each type of plan. |
| `get_user_goal` | For `INTENSITY_MINUTES`, give `SEVEN_DAYS` as `tracking_period`. The default `DAILY` gives an empty result. |
| `get_food_autocomplete`, `lookup_food_by_barcode`, `parse_food_description`, `search_foods` | If the account has no nutrition settings, give `region_code` and `language_code`, for example `US` and `en`. Without them, the exit code is 2. |
| `search_courses` | Garmin refuses a request with an incorrect name in `course_types`. `road_biking` and `running` are correct. |

### Example: `get_calendar_event`

1. `call get_calendar_events 2026-01-01 2026-12-31` gives an event with the `id` 123.
2. `call get_calendar_event 123` gives exit code 6 and `Garmin has no data for this request. Do not try again.`

This occurred with all the events that we tried. All of them were in the past. The cause is not in this project. Use the event data from `get_calendar_events`.

## Methods that are not available

| Method | Cause |
|---|---|
| `get_report_status` | We removed it on purpose, until the library is fully stable. It needs a report ID, and only a method that `call` does not permit can make one. |
