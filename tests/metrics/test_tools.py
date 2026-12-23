"""Tests for metrics/tools.py."""

import pytest
from garminconnect import GarminConnectConnectionError, GarminConnectTooManyRequestsError

from garminconnect_for_agents.errors import EXIT_GARMIN, CliError
from garminconnect_for_agents.metrics.tools import attempt, day_range, dig, num, require_data


def test_dig():
    assert dig({"a": {"b": 1}}, "a", "b") == 1
    assert dig({"a": None}, "a", "b") is None
    assert dig(None, "a") is None


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [((3600, 1 / 60, 1), 60.0), ((151.6,), 152), ((0,), 0), ((-1,), None), ((None,), None), ((float("nan"),), None)],
)
def test_num(arguments, expected):
    assert num(*arguments) == expected


def test_day_range():
    assert day_range("2026-01-31", "2026-02-01") == ["2026-01-31", "2026-02-01"]
    assert day_range("2026-01-31") == ["2026-01-31"]


@pytest.mark.parametrize("days", [("2026-01-02", "2026-01-01"), ("2026-02-30",), ("yesterday",)])
def test_day_range_refuses_incorrect_dates(days):
    with pytest.raises(ValueError):
        day_range(*days)


def fail(error):
    raise error


def test_attempt_keeps_a_failed_source_in_the_errors():
    errors = []
    assert attempt(errors, "hrv", fail, GarminConnectConnectionError("private detail")) is None
    assert errors == ["hrv: GarminConnectConnectionError"]


@pytest.mark.parametrize("error", [GarminConnectTooManyRequestsError(), ValueError()])
def test_attempt_stops_for_other_errors(error):
    with pytest.raises(type(error)):
        attempt([], "hrv", fail, error)


def test_require_data():
    require_data(["hrv: failed"], 2)
    with pytest.raises(CliError) as error:
        require_data(["hrv: failed", "sleep: failed"], 2)
    assert error.value.code == EXIT_GARMIN
