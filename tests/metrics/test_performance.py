"""Tests for metrics/performance.py."""

from garminconnect import GarminConnectConnectionError

from garminconnect_for_agents.metrics.performance import as_rows, latest_vo2_max, performance

RACE = {"calendarDate": "2026-01-02", "time5K": 1500, "time10K": 3200}


def vo2_max(day, value, sport="RUNNING"):
    """Return a made-up VO2 max record."""
    return {"generic": {"calendarDate": day, "vo2MaxPreciseValue": value, "sport": sport}, "cycling": None}


def test_as_rows():
    assert as_rows({"a": 1}) == [{"a": 1}]
    assert as_rows([{"a": 1}]) == [{"a": 1}]
    assert as_rows(None) == []


def test_latest_vo2_max_ignores_later_days_and_empty_values():
    rows = [vo2_max("2026-01-01", 50.04), vo2_max("2026-01-02", None), vo2_max("2026-01-09", 60), vo2_max("2025-12-01", 40)]
    assert latest_vo2_max(rows, "generic", "2026-01-05") == {"value": 50.0, "date": "2026-01-01", "sport": "RUNNING"}


def test_latest_vo2_max_without_a_record():
    assert latest_vo2_max([vo2_max("2026-01-01", 50)], "cycling", "2026-01-05") == {"value": None, "date": None, "sport": None}


def test_performance_of_today(client, garmin):
    client.get_max_metrics_latest.return_value = vo2_max("2026-01-01", 50)
    client.get_race_predictions.return_value = RACE
    result = performance(garmin)
    assert (result["date"], result["mode"]) == ("2026-01-02", "latest")
    assert (result["vo2_max"], result["vo2_max_date"], result["vo2_max_sport"]) == (50, "2026-01-01", "running")
    assert result["cycling_vo2_max"] is None
    assert result["race_seconds"] == {"5k": 1500, "10k": 3200, "half": None, "marathon": None}


def test_performance_of_a_day_looks_back_90_days(client, garmin):
    client.get_max_metrics_range.return_value = [vo2_max("2025-12-01", 50)]
    client.get_race_predictions.return_value = [RACE]
    result = performance(garmin, "2026-01-02")
    assert (result["mode"], result["vo2_max"], result["prediction_date"]) == ("dated", 50, "2026-01-02")
    client.get_max_metrics_range.assert_called_once_with("2025-10-05", "2026-01-02")
    client.get_race_predictions.assert_called_once_with("2026-01-02", "2026-01-02", "daily")


def test_performance_continues_if_one_source_fails(client, garmin):
    client.get_max_metrics_latest.return_value = vo2_max("2026-01-01", 50)
    client.get_race_predictions.side_effect = GarminConnectConnectionError
    result = performance(garmin)
    assert (result["vo2_max"], result["prediction_date"]) == (50, None)
    assert result["errors"] == ["race_predictions: GarminConnectConnectionError"]
