"""Tests for errors.py."""

from types import SimpleNamespace

import garminconnect
import pytest

from garminconnect_for_agents.errors import EXIT_AUTH, EXIT_GARMIN, EXIT_RATE, CliError, describe


def test_cli_error_init_keeps_the_code_and_message():
    error = CliError(4, "message")
    assert (error.code, str(error)) == (4, "message")


def test_describe_uses_the_message_of_a_cli_error():
    assert describe(CliError(2, "message")) == (2, "message")


@pytest.mark.parametrize(
    ("error", "code"),
    [
        (garminconnect.GarminConnectAuthenticationError, EXIT_AUTH),
        (garminconnect.GarminConnectTooManyRequestsError, EXIT_RATE),
        (garminconnect.GarminConnectConnectionError, EXIT_GARMIN),
        (garminconnect.GarminConnectNotFoundError, EXIT_GARMIN),
        (TypeError, EXIT_GARMIN),
    ],
)
def test_describe_hides_the_text_of_other_errors(error, code):
    result, message = describe(error("private detail"))
    assert result == code
    assert "private detail" not in message


@pytest.mark.parametrize(("status", "text"), [(500, "Try again later"), (403, "Do not try again")])
def test_describe_tells_if_the_caller_can_try_again(status, text):
    error = garminconnect.GarminConnectConnectionError("private detail")
    error.response = SimpleNamespace(status_code=status)
    code, message = describe(error)
    assert code == EXIT_GARMIN
    assert text in message
