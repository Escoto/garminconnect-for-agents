# TODO: methods to expose

This file tracks which methods of [python-garminconnect](https://github.com/cyberjunky/python-garminconnect) this wrapper exposes. The list has all public methods of the `Garmin` class in version 0.3.22.

## Scope

Only the sign-in and the reads are in scope for now. Each part of the work has a [GitHub issue](https://github.com/Escoto/python-garminconnect-cli/issues), so that we can do it in a separate branch.

| Group | Methods | Plan |
|---|---|---|
| Reads, phase 1 | 71 | Do first. The garmin-connect skill uses these methods now. |
| Reads, phase 2 | 238 | Do after phase 1. |
| Sign-in | 2 | Do in phase 1. |
| Downloads | 6 | Not planned |
| Writes | 120 | Not planned |
| Internal | 8 | Not planned |
| **Total** | **445** | |

| Status | Meaning |
|---|---|
| To do | Planned. There is no code yet. |
| Part | The `status` command shows the value. `get` does not expose the method yet. |
| Done | The method is exposed and has a test. |
| Later | Not part of the proxy. A separate issue has the details. |
| Not planned | Out of scope for now. |

When you finish a method, change its status in the same branch.

## Commands

The proxy needs only the first five commands. The commands with the status Later change or combine data, so they are not part of the proxy.

| Command | Purpose | Issue | Status |
|---|---|---|---|
| `status` | Check the saved login. |  | Done |
| `login` | Sign in and save the login. Only the user runs it. | [#1](https://github.com/Escoto/python-garminconnect-cli/issues/1) | Done |
| `logout` | Delete the saved login from this computer. Only the user runs it. | [#1](https://github.com/Escoto/python-garminconnect-cli/issues/1) | Done |
| `methods` | List the permitted methods. | [#2](https://github.com/Escoto/python-garminconnect-cli/issues/2) | To do |
| `get METHOD [ARG ...]` | Call one permitted method and print its JSON. | [#2](https://github.com/Escoto/python-garminconnect-cli/issues/2) | To do |
| `activities` | List activities in a date range. | [#26](https://github.com/Escoto/python-garminconnect-cli/issues/26) | Later |
| `activity` | Show laps and zones of one activity. | [#26](https://github.com/Escoto/python-garminconnect-cli/issues/26) | Later |
| `recovery` | Show daily recovery values. | [#26](https://github.com/Escoto/python-garminconnect-cli/issues/26) | Later |
| `baseline` | Show mean recovery values. | [#26](https://github.com/Escoto/python-garminconnect-cli/issues/26) | Later |
| `performance` | Show VO2 max, race predictions, training status and lactate threshold. | [#26](https://github.com/Escoto/python-garminconnect-cli/issues/26) | Later |

## Reads

Arguments in square brackets are optional.

### Activities (40)

Issues: phase 1 in [#2](https://github.com/Escoto/python-garminconnect-cli/issues/2) and phase 2 in [#9](https://github.com/Escoto/python-garminconnect-cli/issues/9).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `count_activities` | none | Return total number of activities for the current user account | 1 | To do |
| `get_activities` | `[start], [limit], [activitytype], [activitysubtype]` | Return a page of activities, newest first, optionally filtered by type | 1 | To do |
| `get_activities_by_date` | `startdate, [enddate], [activitytype], [sortorder]` | Return activities between two dates, optionally filtered by type | 1 | To do |
| `get_activities_fordate` | `fordate` | Return available activities for date | 1 | To do |
| `get_activity` | `activity_id` | Return activity summary, including basic splits | 1 | To do |
| `get_activity_details` | `activity_id, [maxchart], [maxpoly]` | Return activity details | 1 | To do |
| `get_activity_exercise_sets` | `activity_id` | Return activity exercise sets | 1 | To do |
| `get_activity_hr_in_timezones` | `activity_id` | Return the time spent in each heart rate zone during an activity | 1 | To do |
| `get_activity_laps` | `activity_id` | Return the laps of an activity (`lapDTOs`) | 1 | To do |
| `get_activity_power_in_timezones` | `activity_id` | Return the time spent in each power zone during an activity | 1 | To do |
| `get_activity_split_summaries` | `activity_id` | Return activity split summaries | 1 | To do |
| `get_activity_splits` | `activity_id` | Return activity splits | 1 | To do |
| `get_activity_typed_splits` | `activity_id` | Return typed activity splits | 1 | To do |
| `get_activity_weather` | `activity_id` | Return activity weather | 1 | To do |
| `get_fastest_splits` | `start, end, [activity_type], [number_of_bests]` | Return the fastest splits (best times per distance) in a date range | 1 | To do |
| `get_last_activity` | none | Return the most recent activity | 1 | To do |
| `get_progress_summary_between_dates` | `startdate, enddate, [metric], [groupbyactivities]` | Return progress totals (distance, duration, ...) between two dates | 1 | To do |
| `get_training_load_activities` | `startdate, enddate, [metrics], [activitytype]` | Fetch individual activities and their training load metrics for a date range | 1 | To do |
| `get_activity_connect_iq_fields` | `activity_id` | Return display info for the Connect IQ data fields of an activity | 2 | To do |
| `get_activity_event_types` | none | Return the activity event types (race, training, recreation, ...) | 2 | To do |
| `get_activity_images` | `activity_id` | Return the photos attached to an activity | 2 | To do |
| `get_activity_jump_details` | `activity_id` | Return jump data (jump rope and similar; empty when `jumpCount` is 0) | 2 | To do |
| `get_activity_map_details` | `activity_id, [maxpoly], [max_heat_map]` | Return the polyline and heat map of an activity without the charts | 2 | To do |
| `get_activity_polyline` | `activity_id` | Return the encoded track polyline of an activity (`gPolyline`) | 2 | To do |
| `get_activity_polyline_full_resolution` | `activity_id` | Return every recorded track point of an activity | 2 | To do |
| `get_activity_rounds` | `activity_id` | Return rounds with their exercise sets (HIIT, boxing, ...) | 2 | To do |
| `get_activity_segments` | `activity_id` | Return the segments matched in an activity | 2 | To do |
| `get_activity_stamina_time_in_zones` | `activity_id, [metric]` | Return the time spent in each stamina zone, by speed or by power | 2 | To do |
| `get_activity_step_details` | `activity_id` | Return the per-workout-step details of a structured workout activity | 2 | To do |
| `get_activity_subsecond_details` | `activity_id, [maxchart]` | Return sub-second samples (only when `metadataDTO.hasSubsecondData`) | 2 | To do |
| `get_activity_swim_details` | `activity_id, [maxchart], [maxpoly]` | Return details for a lap-swimming activity | 2 | To do |
| `get_activity_time_in_gear` | `activity_id` | Return the time spent in each bike gear | 2 | To do |
| `get_activity_type_for_fit_sport` | `sport, [sub_sport]` | Return the Connect activity type for a FIT sport and sub-sport | 2 | To do |
| `get_activity_types` | none | Return all activity types and their parent types | 2 | To do |
| `get_activity_workouts` | `activity_id` | Return the workouts linked to an activity | 2 | To do |
| `get_adjacent_activities` | `activity_id` | Return the ids of the previous and next activity (`None` when absent) | 2 | To do |
| `get_available_metrics` | `start, end, [activity_types]` | Return which progress-summary metrics have data per activity type | 2 | To do |
| `get_favorite_activities` | `[limit]` | Return activities marked as favorite (`activityList`) | 2 | To do |
| `get_weekly_activity_stats` | `start, end, [group_by_activity_type]` | Return weekly activity aggregates (VO2 max, distance, duration, ...) | 2 | To do |
| `search_activities` | `[start], [limit], **filters` | Search activities with the full filter set of the web app's activity list | 2 | To do |

### Daily health (77)

Issues: phase 1 in [#3](https://github.com/Escoto/python-garminconnect-cli/issues/3) and phase 2 in [#10](https://github.com/Escoto/python-garminconnect-cli/issues/10).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_all_day_stress` | `cdate` | Return available all day stress data 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_body_battery` | `startdate, [enddate]` | Return body battery values by day for 'startdate' format 'YYYY-MM-DD' through enddate 'YYYY-MM-DD' | 1 | To do |
| `get_body_battery_events` | `cdate` | Return body battery events for date 'cdate' format 'YYYY-MM-DD'. The return value is a list of … | 1 | To do |
| `get_calories_daily` | `start, end` | Return daily active + resting (BMR) calories for a date range | 1 | To do |
| `get_daily_body_battery_stats` | `start, end` | Return the daily Body Battery low/high values | 1 | To do |
| `get_daily_heart_rate_stats` | `start, end` | Return resting / min / max heart rate per day | 1 | To do |
| `get_daily_steps` | `start, end` | Fetch available steps data 'start' and 'end' format 'YYYY-MM-DD' | 1 | To do |
| `get_daily_stress_stats` | `start, end` | Return overall stress level and stress durations per day | 1 | To do |
| `get_daily_summaries` | `start, end` | Return full daily summaries for a date range in one call | 1 | To do |
| `get_heart_rates` | `cdate` | Fetch available heart rates data 'cDate' format 'YYYY-MM-DD' | 1 | To do |
| `get_hrv_data` | `cdate` | Return HRV (Heart Rate Variability) data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_hrv_data_range` | `start, end` | Return HRV (Heart Rate Variability) data for a date range | 1 | To do |
| `get_intensity_minutes_data` | `cdate` | Return available Intensity Minutes data 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_respiration_data` | `cdate` | Return available respiration data 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_rhr_daily` | `start, end` | Return daily resting heart rate for a date range ('start'/'end' format 'YYYY-MM-DD') | 1 | To do |
| `get_rhr_day` | `cdate` | Return resting heart rate data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_sleep_daily` | `start, end` | Fetch daily sleep summaries for 'start' and 'end' format 'YYYY-MM-DD' | 1 | To do |
| `get_sleep_data` | `cdate` | Return sleep data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_sleep_scores_daily` | `start, end` | Return the sleep score of each day from `start` to `end` | 1 | To do |
| `get_sleep_stats_overall` | `start, end` | Return overall sleep statistics (averages) for a date range | 1 | To do |
| `get_spo2_data` | `cdate` | Return available SpO2 data 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_stats` | `cdate` | Return the daily summary for 'cdate' format 'YYYY-MM-DD' (same as `get_user_summary`) | 1 | To do |
| `get_steps_data` | `cdate` | Fetch available steps data 'cDate' format 'YYYY-MM-DD' | 1 | To do |
| `get_stress_data` | `cdate` | Return stress data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_user_summary` | `cdate` | Return user activity summary for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_week_average_resting_hr` | `[cdate]` | Return the 7-day average resting heart rate as of `cdate` | 1 | To do |
| `get_weekly_stress` | `end, [weeks]` | Fetch weekly stress aggregates | 1 | To do |
| `get_all_day_events` | `cdate` | Return available daily events data 'cdate' format 'YYYY-MM-DD'. Includes autodetected activities, even if … | 2 | To do |
| `get_body_battery_message` | none | Return the data behind today's Body Battery message in the app | 2 | To do |
| `get_calorie_summary` | `start, end, [current_date]` | Return daily nutrition totals per meal with goals for a date range | 2 | To do |
| `get_daily_floors_stats` | `start, end` | Return floors ascended/descended and the floors goal per day | 2 | To do |
| `get_daily_hydration_stats` | `start, end` | Return hydration intake per day | 2 | To do |
| `get_daily_intensity_minutes_stats` | `start, end` | Return moderate/vigorous intensity minutes per day with the weekly goal | 2 | To do |
| `get_daily_movement` | `[cdate]` | Return the daily movement chart (movement per 15-minute block) | 2 | To do |
| `get_daily_respiration_stats` | `start, end` | Return average waking and sleeping respiration per day | 2 | To do |
| `get_daily_sleep` | `[cdate], [non_sleep_buffer_minutes]` | Return sleep data for a day from the newer sleep-service endpoint | 2 | To do |
| `get_daily_stats` | `start, end, [stats_type], [current_date], [aggregated]` | Return a daily series of steps, pushes or calories with aggregations | 2 | To do |
| `get_ecg` | `ecg_id` | Return one ECG recording with its waveform | 2 | To do |
| `get_ecg_daily` | `start, end` | Return ECG recordings per day for a date range | 2 | To do |
| `get_ecg_list` | `[start], [end], [page_size], [page]` | Return a page of ECG recordings | 2 | To do |
| `get_floors` | `cdate` | Fetch available floors data 'cDate' format 'YYYY-MM-DD' | 2 | To do |
| `get_health_snapshot` | `cdate, snapshot_uuid` | Return one Health Snapshot session summary | 2 | To do |
| `get_health_snapshot_epochs` | `snapshot_uuid` | Return the per-epoch samples (HR, HRV, SpO2, ...) of a Health Snapshot | 2 | To do |
| `get_health_snapshots` | `[cdate]` | Return Health Snapshot sessions recorded on a day | 2 | To do |
| `get_health_snapshots_range` | `start, end` | Return Health Snapshot sessions recorded in a date range | 2 | To do |
| `get_health_status` | `[cdate]` | Return Health Status for a day (default today) | 2 | To do |
| `get_health_status_range` | `start, end` | Return Health Status summaries for each day in a date range | 2 | To do |
| `get_hourly_intensity_minutes` | `[end], [days]` | Return intensity minutes per hour for up to 7 days ending at `end` | 2 | To do |
| `get_hydration_all_data` | `[cdate]` | Return hydration intake, goal, sweat loss and container settings for a day | 2 | To do |
| `get_hydration_data` | `cdate` | Return available hydration data 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_jetlag_status` | `[cdate]` | Return the Jet Lag Adviser guidance for a day (empty dict without a trip) | 2 | To do |
| `get_jetlag_trips` | none | Return all Jet Lag Adviser trips, each with its flights | 2 | To do |
| `get_lifestyle_auto_logging` | none | Return the lifestyle auto-logging setting as `{"key", "value"}` | 2 | To do |
| `get_lifestyle_behaviors` | `cdate` | Return every lifestyle logging behavior, built-in and custom | 2 | To do |
| `get_lifestyle_logging_data` | `cdate` | Return lifestyle logging data for 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_lifestyle_logging_stats` | `start, end` | Return how many tracked behaviors were logged on each day of a range | 2 | To do |
| `get_lifetime_totals` | none | Return lifetime totals (distance, steps, calories, active days, ...) | 2 | To do |
| `get_manual_stress_levels` | `start, end` | Return the stress levels the user logged by hand in a date range | 2 | To do |
| `get_monthly_steps` | `[end], [months]` | Return monthly step totals for `months` months ending at `end` | 2 | To do |
| `get_monthly_wellness_stats` | `start, end, [metric_ids]` | Return monthly wellness metrics (default: resting heart rate, id 60) | 2 | To do |
| `get_naps` | `[cdate], [include_overlaps]` | Return naps recorded on a day | 2 | To do |
| `get_nutrition_daily_food_log` | `cdate, [include_goals], [include_nutrition], [meal_id]` | Return food log summary for 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_nutrition_daily_meals` | `cdate` | Return meals summary for 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_nutrition_daily_settings` | `cdate` | Return nutrition settings for 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_nutrition_status` | none | Return whether nutrition tracking (or MyFitnessPal) is in use | 2 | To do |
| `get_sleep_scores_weekly` | `[end], [weeks]` | Return the average sleep score of each of `weeks` weeks up to `end` | 2 | To do |
| `get_sleep_stats_weekly` | `[end], [weeks]` | Return weekly sleep statistics (`overallStats` + per-week values) | 2 | To do |
| `get_stats_averages` | `start, end` | Return average steps and resting heart rate over a date range | 2 | To do |
| `get_sync_timestamp` | none | Return the timestamp (UTC, no offset) of the last device sync | 2 | To do |
| `get_user_statistics` | none | Return the profile statistics block (totals per activity type) | 2 | To do |
| `get_weekly_calories_stats` | `[end], [weeks]` | Return weekly resting/active/total calories | 2 | To do |
| `get_weekly_floors_stats` | `[end], [weeks]` | Return weekly floors totals | 2 | To do |
| `get_weekly_heart_rate_stats` | `[end], [weeks]` | Return weekly heart rate averages (incl | 2 | To do |
| `get_weekly_hydration_stats` | `[end], [weeks]` | Return weekly hydration totals | 2 | To do |
| `get_weekly_intensity_minutes` | `start, end` | Fetch weekly intensity minutes aggregates | 2 | To do |
| `get_weekly_steps` | `end, [weeks]` | Fetch weekly steps aggregates | 2 | To do |
| `get_weekly_wellness_stats` | `start, end, [metric_ids]` | Return weekly wellness metrics (default: resting heart rate, id 60) | 2 | To do |

### Metrics and performance (46)

Issues: phase 1 in [#4](https://github.com/Escoto/python-garminconnect-cli/issues/4) and phase 2 in [#11](https://github.com/Escoto/python-garminconnect-cli/issues/11).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_cycling_ftp` | none | Return cycling Functional Threshold Power (FTP) information | 1 | To do |
| `get_daily_training_status` | `cdate` | Return the training status for a single day for the current user | 1 | To do |
| `get_endurance_score` | `startdate, [enddate], [aggregation]` | Return endurance score by day for 'startdate' format 'YYYY-MM-DD' through enddate 'YYYY-MM-DD'. Using a … | 1 | To do |
| `get_fitness_age_details` | `[cdate]` | Return Fitness Age with its components and achievable targets | 1 | To do |
| `get_functional_threshold_power_range` | `start, end, [sport], [aggregation]` | Return historic functional threshold power for a Garmin sport | 1 | To do |
| `get_heart_rate_zones` | none | Return configured heart rate zones for all sport profiles | 1 | To do |
| `get_hill_score` | `startdate, [enddate]` | Return hill score by day from 'startdate' format 'YYYY-MM-DD' to enddate 'YYYY-MM-DD' | 1 | To do |
| `get_lactate_threshold` | `[latest], [start_date], [end_date], [aggregation]` | Return running lactate threshold information, including heart rate, power, and speed | 1 | To do |
| `get_max_metrics` | `cdate` | Return available max metric data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_max_metrics_latest` | `[cdate]` | Return the latest VO2 max record as of `cdate` (default today) | 1 | To do |
| `get_max_metrics_range` | `start, end, [aggregation], [sport]` | Return max metric data for a date range ('start'/'end' format 'YYYY-MM-DD') | 1 | To do |
| `get_morning_training_readiness` | `cdate` | Return morning training readiness data for current user | 1 | To do |
| `get_power_zones` | none | Return configured power zones for all supported sports | 1 | To do |
| `get_race_predictions` | `[startdate], [enddate], [_type]` | Return race predictions for the 5k, 10k, half marathon and marathon | 1 | To do |
| `get_running_tolerance` | `startdate, enddate, [aggregation]` | Return running tolerance data for date range | 1 | To do |
| `get_stamina_curve` | `[cdate], [sport_type]` | Return the latest stamina curve for `sport_type` (`running`/`cycling`) | 1 | To do |
| `get_training_four_week_load_balance` | `cdate` | Return training load balance (load focus) data for the current user | 1 | To do |
| `get_training_readiness` | `cdate` | Return training readiness data for 'cdate' format 'YYYY-MM-DD' | 1 | To do |
| `get_training_readiness_range` | `start, end` | Return training readiness entries for a date range | 1 | To do |
| `get_training_status` | `cdate` | Return training status data for current user | 1 | To do |
| `get_weekly_training_status` | `start, end` | Return the weekly training status / load history for a date range | 1 | To do |
| `get_acclimation_stats` | `start, end` | Return SpO2 acclimation statistics over a date range | 2 | To do |
| `get_activity_power_curve` | `activity_id` | Return the power curve of one activity (empty without power data) | 2 | To do |
| `get_biometric_stats` | `start, end, [aggregation], [user_first_day]` | Return aggregated biometric statistics (weight, body fat, LT, ...) per period | 2 | To do |
| `get_critical_swim_speed` | `[cdate]` | Return the latest Critical Swim Speed as of `cdate` (default today) | 2 | To do |
| `get_critical_swim_speed_range` | `start, end, [aggregation]` | Return Critical Swim Speed history for a date range | 2 | To do |
| `get_current_biometrics` | none | Return the current biometric profile (height, weight, VO2 max, LT, FTP) | 2 | To do |
| `get_cycling_ability` | `[cdate]` | Return the latest Cycling Ability profile as of `cdate` (default today) | 2 | To do |
| `get_cycling_ability_range` | `start, end, [aggregation]` | Return Cycling Ability history (`cyclingAbilitiesMap` keyed by date) | 2 | To do |
| `get_exercise_stats` | `start, end, [aggregation], [activity_type]` | Return the totals per exercise of strength (or other set-based) workouts | 2 | To do |
| `get_fitness_age_daily` | `start, end` | Return daily Fitness Age history (fitness age, RHR, body fat, ...) | 2 | To do |
| `get_fitness_age_weekly` | `[end], [weeks]` | Return weekly Fitness Age history for `weeks` weeks ending at `end` | 2 | To do |
| `get_fitnessage_data` | `cdate` | Return Fitness Age data for current user | 2 | To do |
| `get_glucose_data` | `cdate` | Return logged glucose readings for a day (`glucoseList`) | 2 | To do |
| `get_glucose_data_range` | `start, end` | Return logged glucose readings for a date range | 2 | To do |
| `get_heart_rate_zones_v2` | `[generate_defaults]` | Return heart rate zones per sport from the v2 endpoint the web app uses | 2 | To do |
| `get_heat_altitude_acclimation` | `[cdate]` | Return heat and altitude acclimation as of `cdate` (default today) | 2 | To do |
| `get_heat_altitude_acclimation_range` | `start, end, [aggregation]` | Return heat and altitude acclimation history for a date range | 2 | To do |
| `get_one_rep_max` | `[cdate], [exercise_type]` | Return current estimated one-rep-max values (strength training) | 2 | To do |
| `get_one_rep_max_history` | `exercise_type, start, end, [aggregation]` | Return one-rep-max history for an exercise (`daily` or `monthly`) | 2 | To do |
| `get_power_curve` | `start, end, [sport]` | Return the power curve (best power per duration) for a date range | 2 | To do |
| `get_power_zones_for_sport` | `sport` | Return configured power zones for a Garmin sport key | 2 | To do |
| `get_running_economy` | `[cdate]` | Return the latest Running Economy score as of `cdate` (default today) | 2 | To do |
| `get_running_economy_range` | `start, end, [aggregation]` | Return Running Economy history for a date range | 2 | To do |
| `get_spo2_acclimation_data` | `[cdate]` | Return daily pulse ox readings together with acclimation values | 2 | To do |
| `get_stamina_curve_change` | `start, end` | Return the earliest and latest stamina curves within a date range | 2 | To do |

### Body composition and blood pressure (15)

Issues: phase 1 in [#4](https://github.com/Escoto/python-garminconnect-cli/issues/4) and phase 2 in [#12](https://github.com/Escoto/python-garminconnect-cli/issues/12).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_body_composition` | `startdate, [enddate]` | Return available body composition data for 'startdate' format 'YYYY-MM-DD' through enddate 'YYYY-MM-DD' | 1 | To do |
| `get_latest_weight` | `[cdate]` | Return the most recent weigh-in as of `cdate` (default today) | 1 | To do |
| `get_weigh_ins` | `startdate, enddate` | Get weigh-ins between startdate and enddate using format 'YYYY-MM-DD' | 1 | To do |
| `get_blood_pressure` | `startdate, [enddate]` | Return blood pressure by day for 'startdate' format 'YYYY-MM-DD' through enddate 'YYYY-MM-DD' | 2 | To do |
| `get_blood_pressure_categories` | none | Return the blood pressure categories used to classify readings | 2 | To do |
| `get_blood_pressure_day` | `[cdate]` | Return blood pressure readings for one day | 2 | To do |
| `get_daily_last_blood_pressure` | `start, end` | Return the last blood pressure reading of each day in a range | 2 | To do |
| `get_daily_last_weight` | `start, end` | Return the last weigh-in of each day in a date range (chart series) | 2 | To do |
| `get_daily_weigh_ins` | `cdate` | Get weigh-ins for 'cdate' format 'YYYY-MM-DD' | 2 | To do |
| `get_first_weight` | none | Return the first weigh-in ever recorded on the account | 2 | To do |
| `get_power_to_weight_range` | `start, end, [aggregation], [sport]` | Return power-to-weight history, one series per sport | 2 | To do |
| `get_stats_and_body` | `cdate` | Return the daily summary and body composition for a date | 2 | To do |
| `get_weekly_blood_pressure` | `[end]` | Return weekly blood pressure aggregates for the 52 weeks ending at `end` | 2 | To do |
| `get_weekly_weight` | `[end]` | Return weekly weight aggregates for the 52 weeks ending at `end` | 2 | To do |
| `get_weight_snapshot` | `start, end` | Return all weigh-ins in a range as `dateWeightList` entries | 2 | To do |

### Training, calendar and courses (18)

Issue: phase 2 in [#13](https://github.com/Escoto/python-garminconnect-cli/issues/13).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `convert_activity_to_course` | `activity_id` | Return a course object built from an activity's track (not yet saved) | 2 | To do |
| `get_active_training_plans` | `[cdate]` | Return the training plans active on a date (`trainingPlanList`) | 2 | To do |
| `get_adaptive_training_plan_by_id` | `plan_id` | Return details for a specific adaptive training plan | 2 | To do |
| `get_calendar_event` | `event_id` | Return one calendar event | 2 | To do |
| `get_calendar_events` | `start, end` | Return race / goal events between two dates | 2 | To do |
| `get_calendar_week` | `[cdate], [first_day_of_week]` | Return the calendar items of the week containing `cdate` | 2 | To do |
| `get_calendar_year` | `year` | Return the year overview (which days have items) | 2 | To do |
| `get_course` | `course_id` | Return a course with its geo points | 2 | To do |
| `get_course_favorites` | none | Return courses marked as favorite | 2 | To do |
| `get_courses` | none | Return the user's courses | 2 | To do |
| `get_pace_bands` | none | Return the user's PacePro pace bands | 2 | To do |
| `get_primary_event` | none | Return the primary (focus) race event, or None when there is none | 2 | To do |
| `get_report_status` | `report_id` | Return the progress of a report export (`progress.status`) | 2 | To do |
| `get_training_plan_by_id` | `plan_id` | Return details for a specific training plan | 2 | To do |
| `get_training_plan_tasks` | `plan_id, [locale]` | Return the workout tasks of a training plan | 2 | To do |
| `get_training_plans` | `[limit], [start], [status]` | Return the user's training plans (`{"trainingPlanList": [...]}`) | 2 | To do |
| `get_upcoming_events` | `[days_forward], [limit]` | Return upcoming race / goal events | 2 | To do |
| `search_training_plans` | `[start], [limit], [locale], **filters` | Browse the Garmin training plan catalogue (`trainingPlanList`) | 2 | To do |

### Workouts (10)

Issue: phase 2 in [#14](https://github.com/Escoto/python-garminconnect-cli/issues/14).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_next_scheduled_workout` | none | Return the earliest upcoming scheduled workout (today or later) | 2 | To do |
| `get_scheduled_workout_by_id` | `scheduled_workout_id` | Return one scheduled workout | 2 | To do |
| `get_scheduled_workouts` | `year, month` | Return the scheduled workouts of a calendar month | 2 | To do |
| `get_scheduled_workouts_by_period` | `start, end` | Return all scheduled workouts between two dates, including adaptive plans | 2 | To do |
| `get_strength_benchmarks` | none | Return the strength benchmark exercises (used for 1RM based targets) | 2 | To do |
| `get_workout_by_id` | `workout_id` | Return one workout from the library | 2 | To do |
| `get_workout_count` | `[include_atp]` | Return workout counts per sport (`totalCount`, `runningCount`, ...) | 2 | To do |
| `get_workout_sport_types` | none | Return the sport types that have workouts in the library | 2 | To do |
| `get_workout_types` | none | Return the workout dictionaries (step, condition, target, sport, equipment types) | 2 | To do |
| `get_workouts` | `[start], [limit], [my_workouts_only], [shared_workouts_only], [include_atp], [order_by], [order_seq], [sport_type_keys]` | Return workouts starting at offset `start` with at most `limit` results | 2 | To do |

### Profile and settings (14)

Issues: phase 1 in [#4](https://github.com/Escoto/python-garminconnect-cli/issues/4) and phase 2 in [#15](https://github.com/Escoto/python-garminconnect-cli/issues/15).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_unit_system` | none | Return the user's unit system (e.g | 1 | Part |
| `get_user_timezone` | none | Return the IANA timezone name from the user's Garmin profile | 1 | Part |
| `get_consent_feature` | `feature_type` | Return the account's consent record for one feature | 2 | To do |
| `get_consent_text` | `[consent_type_id], [locale]` | Return the text of a consent, including the version to agree to | 2 | To do |
| `get_full_name` | none | Return full name of the authenticated user | 2 | To do |
| `get_personal_information` | `[include_biometric], [include_vo2max]` | Return personal information: `userInfo` (birth date, gender, locale, timeZone, country), … | 2 | To do |
| `get_privacy_settings` | none | Return the account's activity, profile and wellness privacy settings | 2 | To do |
| `get_upload_consent` | none | Return the account's upload consent record | 2 | To do |
| `get_usage_indicators` | none | Return which features the account's devices and data support | 2 | To do |
| `get_user_profile` | none | Return the user settings (user data, units, formats, sleep times) | 2 | To do |
| `get_user_profile_base` | none | Return the base profile record (names, birth date, create date, ...) | 2 | To do |
| `get_userprofile_settings` | none | Return the user profile settings (display name, locale, preferences) | 2 | To do |
| `has_upload_consent` | none | Return True when the account owner has granted upload consent | 2 | To do |
| `today` | none | Return today's calendar date in the user's Garmin timezone | 2 | Part |

### Goals, badges and records (27)

Issue: phase 2 in [#16](https://github.com/Escoto/python-garminconnect-cli/issues/16).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_active_adhoc_challenges` | none | Return ad-hoc (friend) challenges that are still running | 2 | To do |
| `get_adhoc_challenges` | `start, limit` | Return adhoc challenges for the current user | 2 | To do |
| `get_available_badge_challenges` | `start, limit` | Return available badge challenges | 2 | To do |
| `get_available_badges` | none | Return available (not yet earned) badges for the current user | 2 | To do |
| `get_available_virtual_challenges` | `[start], [limit]` | Return virtual (expedition) challenges that can be joined | 2 | To do |
| `get_badge_attributes` | none | Return badge metadata: types, categories, difficulties | 2 | To do |
| `get_badge_challenge` | `challenge_uuid` | Return one badge challenge | 2 | To do |
| `get_badge_challenges` | `start, limit` | Return badge challenges for the current user | 2 | To do |
| `get_badge_detail` | `badge_id` | Return the details of one badge | 2 | To do |
| `get_badges_for_activity` | `activity_id` | Return badges earned by one activity | 2 | To do |
| `get_badges_for_day` | `[cdate]` | Return badges earned on a day | 2 | To do |
| `get_completed_virtual_challenges` | `[start], [limit]` | Return completed virtual (expedition) challenges | 2 | To do |
| `get_earned_badges` | none | Return all earned badges for the current user | 2 | To do |
| `get_effective_goals` | `[cdate]` | Return the daily goals in effect on a day (intensity minutes, floors, hydration, ...) | 2 | To do |
| `get_goals` | `[status], [start], [limit]` | Return goals by status (active, future or past) | 2 | To do |
| `get_in_progress_badges` | none | Return all badges currently in progress for the current user | 2 | To do |
| `get_inprogress_virtual_challenges` | `start, limit` | Return in-progress virtual challenges for current user | 2 | To do |
| `get_latest_earned_badges` | `[limit]` | Return the most recently earned badges | 2 | To do |
| `get_non_completed_badge_challenges` | `start, limit` | Return badge challenges that are not completed yet | 2 | To do |
| `get_personal_record` | `[include_history], [months]` | Return personal records for current user | 2 | To do |
| `get_personal_record_candidates` | none | Return personal-record candidates awaiting confirmation | 2 | To do |
| `get_personal_record_types` | none | Return the personal-record type definitions (id, key, sport, bounds) | 2 | To do |
| `get_personal_records_for_activity` | `activity_id` | Return personal records set by one activity | 2 | To do |
| `get_pushes_goal` | `[cdate]` | Return the effective wheelchair pushes goal for a day (device vs | 2 | To do |
| `get_steps_goal` | `[cdate]` | Return the effective step goal for a day (device vs | 2 | To do |
| `get_user_goals` | none | Return the user's wellness goals (steps, weight, calories, ...) | 2 | To do |
| `get_weight_goal` | `start, end` | Return the weight goal(s) in effect over a date range | 2 | To do |

### Gear (11)

Issue: phase 2 in [#17](https://github.com/Escoto/python-garminconnect-cli/issues/17).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_activity_gear` | `activity_id` | Return the gear linked to an activity | 2 | To do |
| `get_activity_gear_v2` | `activity_id` | Return the gear linked to an activity (v2 endpoint) | 2 | To do |
| `get_gear` | `userProfileNumber` | Return the gear of a user profile number (legacy `filterGear` endpoint) | 2 | To do |
| `get_gear_activities` | `gearUUID, [limit]` | Return the activities a piece of gear was used in | 2 | To do |
| `get_gear_defaults` | `userProfileNumber` | Return the default gear per activity type | 2 | To do |
| `get_gear_details` | `gear_uuid` | Return one piece of gear (v2, dashed uuid) | 2 | To do |
| `get_gear_list` | `[start], [limit], [gear_statuses], [gear_type], [sort_order]` | Return the user's gear from the v2 endpoint the web app uses | 2 | To do |
| `get_gear_make_models` | `keywords` | Search Garmin's make/model catalogue for the gear form's autocomplete | 2 | To do |
| `get_gear_stats` | `gearUUID` | Return statistics (e.g | 2 | To do |
| `get_gear_types` | none | Return the gear types Garmin knows (shoes, bike, ...) | 2 | To do |
| `get_user_gear_types` | none | Return the gear types the user actually has (`activeGearTypes`) | 2 | To do |

### Devices (15)

Issue: phase 2 in [#18](https://github.com/Escoto/python-garminconnect-cli/issues/18).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_active_devices` | none | Return device info for the currently active devices | 2 | To do |
| `get_all_devices` | none | Return all registered devices including inactive ones | 2 | To do |
| `get_device_alarms` | none | Return the active alarms of all devices | 2 | To do |
| `get_device_app_info` | `device_id` | Return device type and software information | 2 | To do |
| `get_device_displayed_activities` | `device_id` | Return which activity profiles are shown on a device | 2 | To do |
| `get_device_last_used` | none | Return the device that synced last | 2 | To do |
| `get_device_messages` | none | Return the queue of pending device messages (software updates, pushed workouts, ...) | 2 | To do |
| `get_device_settings` | `device_id` | Return device settings for device with 'device_id' | 2 | To do |
| `get_device_solar_data` | `device_id, startdate, [enddate]` | Return solar data for compatible device with 'device_id' | 2 | To do |
| `get_device_solar_gain` | `device_id, start, end` | Return daily solar gain for a device over a date range | 2 | To do |
| `get_devices` | none | Return available devices for the current user account | 2 | To do |
| `get_historical_devices` | none | Return devices that were registered in the past | 2 | To do |
| `get_primary_training_device` | none | Return the primary training device and the priority order of all devices | 2 | To do |
| `get_sensors` | none | Return paired external sensors (HRM, power meters, ...) | 2 | To do |
| `get_user_device` | `device_id` | Return the device's registration record (last upload/download times) | 2 | To do |

### Nutrition (19)

Issue: phase 2 in [#19](https://github.com/Escoto/python-garminconnect-cli/issues/19).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `calculate_nutrition_goals` | `weight_change_type, current_weight_grams, target_weight_grams, [weight_change_rate_grams], [activity_level], [active_daily_calories], [daily_calorie_goal], [macro_percentages], [as_of_date]` | Return the calorie and macro goals Garmin recommends; nothing is saved | 2 | To do |
| `get_custom_food` | `custom_food_id` | Return one custom food by its `foodId` | 2 | To do |
| `get_custom_food_serving_units` | none | Return the serving units a custom food can use | 2 | To do |
| `get_custom_foods` | `[query], [start], [limit]` | List your custom foods (`customFoods`), optionally filtered by name | 2 | To do |
| `get_custom_meal` | `custom_meal_id` | Return one custom meal | 2 | To do |
| `get_custom_meals` | `[query], [start], [limit]` | List your custom meals (`customMeals`), optionally filtered by name | 2 | To do |
| `get_food_autocomplete` | `query, [region_code], [language_code]` | Return search suggestions for a partly typed food name | 2 | To do |
| `get_micronutrient_guidance` | `age, gender, [is_pregnant]` | Return recommended daily micronutrient targets | 2 | To do |
| `get_nutrition_countries_and_languages` | none | Return the food-database countries and languages Garmin supports | 2 | To do |
| `get_nutrition_favorites` | `[query], [start], [limit]` | List favorite foods and meals (`consumables`) | 2 | To do |
| `get_nutrition_meals_range` | `start, end, [enabled_only]` | Return the meal definitions in effect for each day of a range | 2 | To do |
| `get_nutrition_metadata` | `[metadata_type]` | Return nutrition reference data: serving units, regions, meals | 2 | To do |
| `get_recent_foods` | `[cdate], [meal_id], [start], [limit], [sort]` | Return recently and frequently logged foods as of `cdate` | 2 | To do |
| `get_recipe` | `food_id` | Return one recipe with its ingredients | 2 | To do |
| `get_recipes` | `[query], [start], [limit]` | List your recipes (`recipes`), optionally filtered by name | 2 | To do |
| `get_weekly_calorie_summary` | `[end]` | Return calories eaten per week, with goals, for the 52 weeks up to `end` | 2 | To do |
| `lookup_food_by_barcode` | `barcode, [region_code], [language_code]` | Look up a food by its EAN or UPC barcode | 2 | To do |
| `parse_food_description` | `text, [region_code], [language_code]` | Turn a free-text description such as "2 eggs and toast" into foods | 2 | To do |
| `search_foods` | `query, [start], [limit], [region_code], [language_code]` | Search Garmin's food database | 2 | To do |

### Women's health (6)

Issue: phase 2 in [#20](https://github.com/Escoto/python-garminconnect-cli/issues/20).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_menstrual_calendar_data` | `startdate, enddate` | Return summaries of cycles that have days between startdate and enddate | 2 | To do |
| `get_menstrual_cycle_summary` | `fordate` | Return the menstrual cycle summary for `fordate` | 2 | To do |
| `get_menstrual_data_for_date` | `fordate, [today_date]` | Return the menstrual day view for a date | 2 | To do |
| `get_menstrual_last_confirmed` | `fordate` | Return the last confirmed menstrual cycle as of `fordate` | 2 | To do |
| `get_menstrual_reports` | `fordate, [number_of_cycles], [next_report], [report_type], [today_calendar_date]` | Return menstrual cycle reports for 1, 6, or 12 cycles ending at date | 2 | To do |
| `get_pregnancy_summary` | none | Return pregnancy summary for the current user | 2 | To do |

### Dogs (6)

Issue: phase 2 in [#21](https://github.com/Escoto/python-garminconnect-cli/issues/21).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_dog` | `dog_id` | Return one dog profile | 2 | To do |
| `get_dog_activities_enabled` | none | Return whether the dog activities feature is enabled | 2 | To do |
| `get_dog_breeds` | none | Return the dog breeds as a map of breed id to breed key | 2 | To do |
| `get_dog_lifetime_stats` | `[metrics]` | Return lifetime totals of activities with dogs | 2 | To do |
| `get_dog_stats` | `dog_ids, start, end` | Return per-day activity stats for dogs over a date range | 2 | To do |
| `get_dogs` | `[status]` | Return the dog profiles on the account (weight in grams) | 2 | To do |

### Golf (5)

Issue: phase 2 in [#22](https://github.com/Escoto/python-garminconnect-cli/issues/22).

| Method | Arguments | Purpose | Phase | Status |
|---|---|---|---|---|
| `get_golf_club_stats` | `[limit]` | Return golf club names and statistics | 2 | To do |
| `get_golf_scorecard` | `scorecard_id` | Return golf scorecard detail by scorecard ID | 2 | To do |
| `get_golf_shot_data` | `scorecard_id, [hole_numbers]` | Return golf shot data for a scorecard and specific holes | 2 | To do |
| `get_golf_summary` | `[start], [limit]` | Return golf scorecard summary | 2 | To do |
| `get_golf_user_stats` | none | Return an overview of the user's golf statistics | 2 | To do |

Three of these methods send a POST request, but they do not change data: `get_dog_stats`, `search_training_plans` and `calculate_nutrition_goals`.

## Sign-in

Issue: [#1](https://github.com/Escoto/python-garminconnect-cli/issues/1).

| Method | Purpose | Status |
|---|---|---|
| `login` | Sign in, or load the saved login. | Done |
| `logout` | Delete the saved login from this computer. | Done |

## Downloads

These methods only read, but they return a file, not JSON.

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `download_activity` | `activity_id, [dl_fmt]` | Download an activity as the original file (zip), TCX, GPX, KML or CSV. For "Original" will return the zip … | Not planned |
| `download_course` | `course_id, [fmt]` | Download a course as GPX or FIT | Not planned |
| `download_health_snapshot` | `requested_date` | Download the Health Snapshot ZIP file for a calendar date | Not planned |
| `download_health_snapshot_session` | `cdate, snapshot_uuid` | Download one Health Snapshot session as a FIT file | Not planned |
| `download_report` | `report_id` | Download a finished report as PDF bytes | Not planned |
| `download_workout` | `workout_id` | Download a workout as a FIT file | Not planned |

## Writes

These methods change data, send data or start a task in Garmin. `schedule_training_plan` is in this list because it changes the calendar, although it sends a GET request. Do not use the request type or the method name to decide if a method is safe.

### Activities (14)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `create_manual_activity` | `start_datetime, time_zone, type_key, distance_km, duration_min, activity_name` | Create a private activity manually with a few basic parameters | Not planned |
| `create_manual_activity_from_json` | `payload` | Create a manual activity from a complete activity payload | Not planned |
| `delete_activity` | `activity_id` | Delete activity with specified id | Not planned |
| `delete_activity_image` | `activity_id, image_id` | Remove a photo from an activity | Not planned |
| `import_activity` | `activity_path` | Upload activity as an import (not re-exported to third parties like Strava) | Not planned |
| `set_activity_description` | `activity_id, description` | Set the description of an activity | Not planned |
| `set_activity_dogs` | `activity_id, dog_ids` | Set which dogs joined an activity (`[]` removes them all) | Not planned |
| `set_activity_exercise_sets` | `activity_id, payload` | Replace the exercise sets of a strength activity | Not planned |
| `set_activity_favorite` | `activity_id, [favorite]` | Mark or unmark an activity as favorite | Not planned |
| `set_activity_name` | `activity_id, title` | Set the name of an activity | Not planned |
| `set_activity_type` | `activity_id, type_id, type_key, parent_type_id` | Change the activity type of an activity | Not planned |
| `update_activity` | `activity_id, fields` | Change one or more fields of an activity in a single call | Not planned |
| `upload_activity` | `activity_path` | Upload an activity file (FIT, GPX or TCX) | Not planned |
| `upload_activity_image` | `activity_id, image_path` | Add a photo (JPEG or PNG file) to an activity | Not planned |

### Daily health (19)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `add_hydration_data` | `value_in_ml, [timestamp], [cdate]` | Log a hydration intake in ml (negative values subtract) | Not planned |
| `add_jetlag_trip` | `start_date, end_date, flights` | Create a Jet Lag Adviser trip | Not planned |
| `add_nap` | `nap_start, nap_end` | Add a nap | Not planned |
| `clear_lifestyle_behavior_log` | `behavior_id, cdate` | Remove a day's log entry for a lifestyle behavior | Not planned |
| `create_lifestyle_behaviors` | `behaviors` | Create custom lifestyle behaviors and return them | Not planned |
| `create_sleep_window` | `cdate, sleep_start, sleep_end` | Add a night of sleep to a day that has none | Not planned |
| `delete_jetlag_trip` | `trip_id` | Delete a Jet Lag Adviser trip | Not planned |
| `delete_lifestyle_behaviors` | `behavior_ids` | Delete custom lifestyle behaviors | Not planned |
| `delete_nap` | `cdate, nap_start` | Delete a nap | Not planned |
| `delete_sleep_note` | `cdate` | Remove the note from a day's sleep | Not planned |
| `log_lifestyle_behavior` | `behavior_id, cdate, [logged], [amount], [sub_type_amounts]` | Log a lifestyle behavior for a day, replacing that day's entry | Not planned |
| `set_lifestyle_auto_logging` | `enabled` | Turn lifestyle auto-logging on or off | Not planned |
| `set_nap_window` | `cdate, current_start, nap_start, nap_end` | Move a nap to new start and end times | Not planned |
| `set_sleep_note` | `cdate, note` | Set the note on a day's sleep | Not planned |
| `set_sleep_window` | `cdate, sleep_start, sleep_end` | Change when the night recorded for a day started and ended | Not planned |
| `set_steps_goal` | `steps, [cdate]` | Set a manual daily step goal, or return to the device's automatic goal | Not planned |
| `set_tracked_lifestyle_behaviors` | `behavior_ids, [cdate]` | Set which lifestyle behaviors are tracked from a date on | Not planned |
| `update_jetlag_trip` | `trip_id, start_date, end_date, flights` | Replace a Jet Lag Adviser trip | Not planned |
| `update_lifestyle_behavior` | `behavior_id, [name], [measurement_type], [sleep_related]` | Edit a custom lifestyle behavior and return it | Not planned |

### Metrics and performance (2)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `update_heart_rate_zones` | `zones` | Write heart rate zones for one or more sports | Not planned |
| `update_power_zones` | `zones` | Write power zones for one or more sports | Not planned |

### Body composition and blood pressure (8)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `add_body_composition` | `timestamp, weight, [percent_fat], [percent_hydration], [visceral_fat_mass], [bone_mass], [muscle_mass], [basal_met], [active_met], [physique_rating], [metabolic_age], [visceral_fat_rating], [bmi]` | Add a weigh-in with body composition values, uploaded as a FIT file | Not planned |
| `add_weigh_in` | `weight, [unitKey], [timestamp]` | Add a weigh-in (kg by default) | Not planned |
| `add_weigh_in_with_timestamps` | `weight, [unitKey], [dateTimestamp], [gmtTimestamp]` | Add a weigh-in with explicit local and GMT timestamps (kg by default) | Not planned |
| `delete_blood_pressure` | `version, cdate` | Delete one blood pressure reading | Not planned |
| `delete_weigh_in` | `weight_pk, cdate` | Delete one weigh-in | Not planned |
| `delete_weigh_ins` | `cdate, [delete_all]` | Delete the weigh-ins on 'cdate' (all of them only with `delete_all=True`) | Not planned |
| `set_blood_pressure` | `systolic, diastolic, [pulse], [timestamp], [notes]` | Add a blood pressure reading | Not planned |
| `update_blood_pressure` | `measurement, notes` | Change the note of an existing blood pressure reading | Not planned |

### Training, calendar and courses (15)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `create_calendar_event` | `event` | Create a race / goal event from a full event object (see `get_calendar_event`) | Not planned |
| `create_calendar_note` | `cdate, name, [content]` | Add a note to a calendar day | Not planned |
| `create_course` | `course` | Create a course from a full course object (see `get_course`) | Not planned |
| `delete_calendar_event` | `event_id` | Delete a calendar event | Not planned |
| `delete_calendar_note` | `note_id` | Delete a calendar note | Not planned |
| `delete_course` | `course_id` | Delete a course | Not planned |
| `delete_training_plan` | `plan_id` | Remove a scheduled training plan from the calendar | Not planned |
| `import_course` | `file_path` | Import a course from a GPX, TCX or FIT file | Not planned |
| `move_calendar_item` | `item_type, item_id, cdate, [item]` | Move a calendar item (workout, note, ...) to another date | Not planned |
| `request_report` | `category, start, end, [options], [locale]` | Start a PDF report export and return `{"reportId", "estimatedTimeForStatusCheck"}` | Not planned |
| `schedule_training_plan` | `plan_id, start_date` | Schedule a training plan from the catalogue starting on `start_date` | Not planned |
| `set_course_favorite` | `course_id, [favorite]` | Mark or unmark a course as favorite | Not planned |
| `update_calendar_event` | `event_id, event` | Update a calendar event with a full event object | Not planned |
| `update_calendar_note` | `note_id, cdate, name, [content]` | Change a calendar note's date, name or content | Not planned |
| `update_course` | `course_id, course` | Update a course with a full course object | Not planned |

### Workouts (11)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `copy_workout` | `workout_id, name` | Duplicate a workout under a new name and return the copy | Not planned |
| `delete_workout` | `workout_id` | Delete a workout template from the workout library | Not planned |
| `reschedule_workout` | `scheduled_workout_id, cdate` | Move a scheduled workout to another date | Not planned |
| `schedule_workout` | `workout_id, date_str` | Schedule a workout on a specific date in the Garmin calendar | Not planned |
| `unschedule_workout` | `scheduled_workout_id` | Remove a scheduled workout from the calendar without deleting the template | Not planned |
| `update_workout` | `workout_id, workout_json` | Replace an existing workout in place, keeping its id | Not planned |
| `upload_cycling_workout` | `workout` | Upload a typed cycling workout | Not planned |
| `upload_running_workout` | `workout` | Upload a typed running workout | Not planned |
| `upload_strength_workout` | `workout` | Upload a typed strength training workout | Not planned |
| `upload_swimming_workout` | `workout` | Upload a typed swimming workout | Not planned |
| `upload_workout` | `workout_json` | Upload a workout from a JSON dict or string | Not planned |

### Profile and settings (6)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `decline_upload_consent` | `[consent_version], [locale]` | Decline upload consent without deleting any data | Not planned |
| `grant_upload_consent` | `[consent_version], [locale]` | Grant upload consent (storage and processing of uploaded data) | Not planned |
| `request_reload` | `cdate, [device_id]` | Request reload of data for a specific date | Not planned |
| `set_primary_activity_tracker` | `device_id` | Choose which device Garmin treats as the primary wearable | Not planned |
| `set_primary_training_device` | `device_id` | Choose which device Garmin treats as the primary training device | Not planned |
| `update_user_settings` | `settings` | Write user settings (units, formats, sleep times, training days, ...) | Not planned |

### Goals, badges and records (1)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `set_daily_goal` | `goal_type, value, [cdate]` | Set a daily wellness goal such as intensity minutes, floors or hydration | Not planned |

### Gear (7)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `add_gear_to_activity` | `gearUUID, activity_id` | Link gear to an activity | Not planned |
| `create_gear` | `gear_type, brand, model, name, first_use_date, [usage_type], [max_usage_distance_km], [max_usage_duration_min], [notes], [activity_type_keys]` | Create a new piece of gear (e.g | Not planned |
| `delete_gear` | `gear_uuid` | Delete a piece of gear | Not planned |
| `remove_gear_from_activity` | `gearUUID, activity_id` | Unlink gear from an activity | Not planned |
| `set_gear_default` | `activityType, gearUUID, [defaultGear]` | Make gear the default for an activity type, or remove it as the default | Not planned |
| `set_gear_status` | `gear_uuid, status` | Retire or re-activate gear | Not planned |
| `update_gear` | `gear_uuid, [name], [brand], [model], [gear_type], [first_use_date], [usage_type], [max_usage_distance_km], [max_usage_duration_min], [notes], [activity_type_keys]` | Edit a piece of gear and return the updated gear object | Not planned |

### Devices (3)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `push_workout_to_device` | `[workout_id], [device_id]` | Push a workout to a device | Not planned |
| `send_scheduled_workouts_to_devices` | none | Push all scheduled workouts to the user's devices | Not planned |
| `update_device_settings` | `device_id, settings` | Write (partial) device settings, e.g | Not planned |

### Nutrition (24)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `add_favorite_food` | `food_id, serving_id, [source], [servings], [region_code], [language_code]` | Mark a food as a favorite, with the serving to suggest | Not planned |
| `copy_food_logs` | `from_date, to_dates, log_ids, [target_meal_id], [target_meal_time]` | Copy logged foods to one or more other days | Not planned |
| `create_custom_food` | `name, serving_unit, number_of_units, calories, [nutrients], [brand_name], [region_code], [language_code]` | Create a custom food with one serving | Not planned |
| `create_custom_meal` | `name, foods, [region_code], [language_code]` | Create a custom meal from foods in Garmin's database | Not planned |
| `create_recipe` | `name, servings, ingredients, [serving_unit], [brand_name], [notes], [region_code], [language_code]` | Create a recipe from foods in Garmin's database or your custom foods | Not planned |
| `delete_custom_food` | `custom_food_id` | Delete a custom food | Not planned |
| `delete_custom_meal` | `custom_meal_id` | Delete a custom meal | Not planned |
| `delete_food_logs` | `cdate, log_ids` | Remove logged foods (and quick adds) from a day | Not planned |
| `delete_nutrition_image` | `item_type, item_id` | Remove the photo of a custom food, custom meal or recipe | Not planned |
| `delete_recipe` | `food_id` | Delete a recipe by its `foodId` | Not planned |
| `log_custom_meal` | `cdate, meal_id, custom_meal_id, [meal_time]` | Log every food of a custom meal to a meal of the day | Not planned |
| `log_food` | `cdate, meal_id, food_id, serving_id, [servings], [source], [meal_time], [region_code], [language_code]` | Log a food to a meal | Not planned |
| `move_food_logs` | `from_date, to_date, log_ids, [target_meal_id], [target_meal_time]` | Move logged foods to another day (or another meal on the same day) | Not planned |
| `quick_add_food` | `cdate, meal_id, calories, [name], [carbs], [protein], [fat], [meal_time]` | Log calories (and optionally macros in grams) without picking a food | Not planned |
| `recognize_food_image` | `image_path, [region_code], [language_code]` | Ask Garmin which foods are in a meal photo (JPEG) | Not planned |
| `remove_favorite_food` | `food_id` | Unmark a favorite food | Not planned |
| `set_custom_meal_favorite` | `custom_meal_id, [favorite]` | Mark or unmark a custom meal as a favorite | Not planned |
| `update_custom_food` | `custom_food_id, [name], [brand_name], [serving_unit], [number_of_units], [nutrients]` | Change a custom food's name, brand, serving or nutrient amounts | Not planned |
| `update_custom_meal` | `custom_meal_id, [name], [foods], [region_code], [language_code]` | Rename a custom meal or replace its foods | Not planned |
| `update_food_log` | `cdate, log_id, [servings], [serving_id], [meal_id], [meal_time]` | Change the amount, serving, meal or time of a logged food | Not planned |
| `update_nutrition_meals` | `cdate, changes` | Change meal definitions (name, time window, goals, enabled) from `cdate` on | Not planned |
| `update_nutrition_settings` | `cdate, changes` | Change nutrition goals and settings from `cdate` on | Not planned |
| `update_recipe` | `food_id, [name], [servings], [ingredients], [serving_unit], [brand_name], [notes], [region_code], [language_code]` | Change a recipe's name, servings, details or ingredients | Not planned |
| `upload_nutrition_image` | `item_type, item_id, image_path` | Add a photo (JPEG or PNG) to a custom food, custom meal or recipe | Not planned |

### Women's health (5)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `confirm_menstrual_period_start` | `period_start_date, period_length, cycle_length, [predicted_cycle]` | Confirm a menstrual period start date, including a prediction | Not planned |
| `init_menstrual_cycle_setup` | `period_start_date, period_length, cycle_length` | Initialize menstrual cycle tracking with the first confirmed period | Not planned |
| `update_menstrual_calendar` | `startdate, enddate, cycle_dates_lists, [today_calendar_date]` | Replace menstrual period dates in `startdate`..`enddate` | Not planned |
| `update_menstrual_daily_log` | `calendar_date, [symptoms], [moods], [flow], [discharge], [sex_drive], [sexual_activity], [notes], [ovulation_day]` | Replace the menstrual daily log for `calendar_date` | Not planned |
| `update_menstrual_settings` | `settings, [user_settings_id]` | Update `userMenstrualCycleSettings` on the user profile | Not planned |

### Dogs (5)

| Method | Arguments | Purpose | Status |
|---|---|---|---|
| `create_dog` | `name, [primary_breed_id], [secondary_breed_ids], [gender], [is_neutered], [weight_grams], [birthdate]` | Create a dog profile and return it | Not planned |
| `delete_dog` | `dog_id` | Delete a dog profile | Not planned |
| `set_dog_status` | `dog_id, status` | Retire or re-activate a dog | Not planned |
| `update_dog` | `dog_id, [name], [primary_breed_id], [secondary_breed_ids], [gender], [is_neutered], [weight_grams], [birthdate]` | Edit a dog profile and return the updated dog | Not planned |
| `upload_dog_photo` | `dog_id, photo_path` | Upload or replace a dog's profile photo (PNG, JPEG or GIF) | Not planned |

## Internal

| Method | Why we do not expose it |
|---|---|
| `connectapi` | Raw request. It would bypass the list of permitted methods. |
| `connectwebproxy` | Raw request. It would bypass the list of permitted methods. |
| `download` | Raw request. It would bypass the list of permitted methods. |
| `now` | Helper for dates. |
| `query_garmin_graphql` | Raw request. It would bypass the list of permitted methods. |
| `resume_login` | Part of the sign-in. `login` asks for the MFA code itself. |
| `upload_hiking_workout` | The library always raises an error. |
| `upload_walking_workout` | The library always raises an error. |
