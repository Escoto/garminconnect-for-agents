"""Tests for metrics/activities.py."""

import pytest
from garminconnect import GarminConnectConnectionError

from garminconnect_for_agents.errors import CliError
from garminconnect_for_agents.metrics.activities import activities, activity, activity_row, zones

RUN = {
    "startTimeLocal": "2026-01-02 07:00:00",
    "activityId": 1,
    "activityName": "Made-up run",
    "activityType": {"typeKey": "running"},
    "duration": 1830,
    "distance": 5004,
    "averageHR": 150.4,
    "activityTrainingLoad": 80.26,
}


def test_activity_row():
    row = activity_row(RUN)
    assert (row["date"], row["type"], row["activity_id"]) == ("2026-01-02", "running", 1)
    assert (row["duration_min"], row["distance_km"], row["avg_hr"], row["training_load"]) == (30.5, 5.0, 150, 80.3)
    assert row["avg_power"] is None


def test_activities_uses_one_day_without_an_end(client, garmin):
    client.get_activities_by_date.return_value = [RUN]
    assert activities(garmin, "2026-01-02") == [activity_row(RUN)]
    client.get_activities_by_date.assert_called_once_with("2026-01-02", "2026-01-02", None, "asc")


@pytest.mark.parametrize("change", [{"duration": None}, {"activityType": None}, {"startTimeLocal": "2025-01-01"}])
def test_activities_excludes_a_row_that_is_not_valid(client, garmin, capsys, change):
    client.get_activities_by_date.return_value = [RUN | change, RUN]
    assert activities(garmin, "2026-01-02") == [activity_row(RUN)]
    assert capsys.readouterr().err == "Activity 1 is not valid. The totals are not complete.\n"


def test_activities_stops_if_no_row_is_valid(client, garmin):
    client.get_activities_by_date.return_value = [{}]
    with pytest.raises(CliError):
        activities(garmin, "2026-01-02")


def test_activities_accepts_a_day_without_activities(client, garmin):
    client.get_activities_by_date.return_value = []
    assert activities(garmin, "2026-01-02") == []


def test_zones():
    assert zones([{"zoneNumber": 1, "secsInZone": 60.04, "zoneLowBoundary": 100}]) == [{"zone": 1, "seconds": 60.0}]
    assert zones([]) == []
    assert zones(None) is None


def test_activity(client, garmin):
    client.get_activity_laps.return_value = {"lapDTOs": [{"lapIndex": 1, "duration": 300, "averageHR": 140}]}
    client.get_activity_hr_in_timezones.return_value = [{"zoneNumber": 2, "secsInZone": 300}]
    client.get_activity_power_in_timezones.side_effect = GarminConnectConnectionError
    result = activity(garmin, "1")
    lap = result["laps"][0]
    assert (lap["lap"], lap["duration_s"], lap["avg_hr"], lap["avg_power"]) == (1, 300, 140, None)
    assert result["hr_zones"] == [{"zone": 2, "seconds": 300}]
    assert result["power_zones"] is None
    assert result["errors"] == ["power_zones: GarminConnectConnectionError"]
