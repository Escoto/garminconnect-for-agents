"""The exit codes of the CLI and the messages for its errors."""

from garminconnect import (
    GarminConnectAuthenticationError,
    GarminConnectConnectionError,
    GarminConnectNotFoundError,
    GarminConnectTooManyRequestsError,
)

EXIT_USAGE, EXIT_AUTH, EXIT_RATE, EXIT_GARMIN = 2, 4, 5, 6


class CliError(Exception):
    """An error of the CLI with its exit code and its message for the user."""

    def __init__(self, code: int, message: str) -> None:
        """Keep the exit code next to the message."""
        super().__init__(message)
        self.code = code


def describe(error: Exception) -> tuple[int, str]:
    """Return the exit code and a message that never contains the text of a library error."""
    match error:
        case CliError():
            return error.code, str(error)
        case GarminConnectAuthenticationError():
            return EXIT_AUTH, "Garmin rejected the login."
        case GarminConnectTooManyRequestsError():
            return EXIT_RATE, "Garmin is limiting requests. Try again later."
        case GarminConnectNotFoundError():
            return EXIT_GARMIN, "Garmin has no data for this request. Do not try again."
        case GarminConnectConnectionError(response=None):
            return EXIT_GARMIN, "Garmin is unreachable or sent no data. Try again later."
        case GarminConnectConnectionError() if error.response.status_code < 500:
            return EXIT_GARMIN, "Garmin refused the request. Do not try again with the same arguments."
        case GarminConnectConnectionError():
            return EXIT_GARMIN, "Garmin has a server error. Try again later."
        case _:
            return EXIT_GARMIN, f"The command failed ({type(error).__name__})."
