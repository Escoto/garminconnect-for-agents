"""Tests for errors.py."""

import garminconnect
import pytest

from garminconnect_cli.errors import EXIT_AUTH, EXIT_GARMIN, EXIT_RATE, CliError, describe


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
