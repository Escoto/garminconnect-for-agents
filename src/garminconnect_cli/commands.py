"""The commands of the CLI. Each one receives the parsed arguments and returns the data to print."""

from argparse import Namespace
from typing import Any

from .session import open_session, token_folder, token_writable


def status(args: Namespace) -> dict[str, Any]:
    """Check the saved login and return the account settings that dates depend on."""
    with open_session() as garmin:
        return {
            "logged_in": True,
            "token_writable": token_writable(token_folder()),
            "unit_system": garmin.get_unit_system(),
            "time_zone": garmin.get_user_timezone(),
            "today": garmin.today().isoformat(),
        }
