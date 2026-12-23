"""Tests for metrics/recovery.py."""

import pytest
from garminconnect import GarminConnectAuthenticationError, GarminConnectConnectionError

from garminconnect_for_agents.errors import CliError
from garminconnect_for_agents.metrics.recovery import baseline, by_day, recovery

DAY = {"calendarDate": "2026-01-01"}


@pytest.fixture
def two_days(client):
    """Give made-up values for the first day and no values for the second day."""
    wake_up = {"inputContext": "AFTER_WAKEUP_RESET", "level": "HIGH"}
    client.get_training_readiness_range.return_value = [
        DAY | {"timestamp": "2026-01-01T18:00", "score": 40, "level": "LOW", "timestampLocal": "19:00"},
        DAY | wake_up | {"timestamp": "2026-01-01T06:00", "score": 80},
    ]
    stats = {"heartRate": {"restingValue": 50}, "bodyBattery": {"maxValue": 90, "minValue": 20}, "stress": {"avgLevel": -1}}
    client.get_daily_summaries.return_value = {"data": [DAY | stats]}
    client.get_hrv_data_range.return_value = {"hrvSummaries": [DAY | {"lastNightAvg": 60, "weeklyAvg": 58, "status": "BALANCED"}]}
    client.get_sleep_daily.return_value = [DAY | {"values": {"totalSleepTimeInSeconds": 27000, "sleepScore": 85}}]


def test_by_day():
    errors = []
    assert by_day(errors, "hrv", [DAY | {"lastNightAvg": None}], "lastNightAvg") == {"2026-01-01": DAY | {"lastNightAvg": None}}
    assert by_day(errors, "hrv", None, "lastNightAvg") == {}
    assert errors == []


def test_by_day_reports_a_changed_response():
    errors = []
    by_day(errors, "hrv", [DAY | {"newName": 1}], "lastNightAvg")
    assert errors == ["hrv: unrecognized response"]


def test_recovery(garmin, two_days):
    first, second = recovery(garmin, "2026-01-01", "2026-01-02")
    assert first == {
        "date": "2026-01-01",
        "resting_hr": 50,
        "hrv_ms": 60,
        "hrv_weekly_avg_ms": 58,
        "hrv_status": "BALANCED",
        "sleep_hours": 7.5,
        "sleep_score": 85,
        "readiness": 40,
        "readiness_level": "LOW",
        "readiness_time_local": "19:00",
        "morning_readiness": 80,
        "body_battery_high": 90,
        "body_battery_low": 20,
        "stress_avg": None,
        "errors": [],
    }
    assert second.pop("date") == "2026-01-02"
    assert not any(second.values())


def test_recovery_does_not_replace_a_missing_morning_value(client, garmin, two_days):
    del client.get_training_readiness_range.return_value[1]
    row = recovery(garmin, "2026-01-01")[0]
    assert (row["readiness"], row["morning_readiness"]) == (40, None)


def test_recovery_continues_if_one_source_fails(client, garmin, two_days):
    client.get_hrv_data_range.side_effect = GarminConnectConnectionError
    row = recovery(garmin, "2026-01-01")[0]
    assert (row["hrv_ms"], row["resting_hr"]) == (None, 50)
    assert row["errors"] == ["hrv: GarminConnectConnectionError"]


def test_recovery_stops_if_garmin_rejects_the_login(client, garmin, two_days):
    client.get_sleep_daily.side_effect = GarminConnectAuthenticationError
    with pytest.raises(GarminConnectAuthenticationError):
        recovery(garmin, "2026-01-01")


def test_recovery_stops_if_all_sources_fail(client, garmin):
    for name in ("get_training_readiness_range", "get_daily_summaries", "get_hrv_data_range", "get_sleep_daily"):
        getattr(client, name).side_effect = GarminConnectConnectionError
    with pytest.raises(CliError):
        recovery(garmin, "2026-01-01")


def test_baseline_counts_only_the_measured_days(garmin, two_days):
    result = baseline(garmin, "2026-01-01", "2026-01-02")
    assert (result["start"], result["end"], result["days"], result["errors"]) == ("2026-01-01", "2026-01-02", 2, [])
    assert result["metrics"]["hrv_ms"] == {"days": 1, "mean": 60}
    assert result["metrics"]["morning_readiness"] == {"days": 1, "mean": 80}


def test_baseline_has_no_mean_without_values(client, garmin, two_days):
    client.get_hrv_data_range.return_value = None
    assert baseline(garmin, "2026-01-01", "2026-01-02")["metrics"]["hrv_ms"] == {"days": 0, "mean": None}
