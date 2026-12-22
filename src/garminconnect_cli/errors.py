"""The exit codes of the CLI and the messages for its errors."""

from garminconnect import (
    GarminConnectAuthenticationError,
    GarminConnectConnectionError,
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
        case GarminConnectConnectionError():
            return EXIT_GARMIN, "Garmin is unreachable or the query failed."
        case _:
            return EXIT_GARMIN, f"The command failed ({type(error).__name__})."
