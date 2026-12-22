"""Command line entry point. Query results are JSON on stdout. Messages go to stderr."""

import argparse
import json
import sys
from importlib.metadata import version

from garminconnect import (
    GarminConnectAuthenticationError,
    GarminConnectConnectionError,
    GarminConnectTooManyRequestsError,
)

from .session import LoginBusyError, NoLoginError, open_session, token_folder, token_writable

# The same exit codes as garmin_query.py in python-garminconnect-skill. argparse uses 2.
EXIT_AUTH, EXIT_RATE, EXIT_GARMIN = 4, 5, 6

ERRORS = {
    NoLoginError: (EXIT_AUTH, "No saved Garmin login."),
    GarminConnectAuthenticationError: (EXIT_AUTH, "Garmin rejected the saved login."),
    GarminConnectTooManyRequestsError: (EXIT_RATE, "Garmin is limiting requests. Try again later."),
    GarminConnectConnectionError: (EXIT_GARMIN, "Garmin is unreachable or the query failed."),
    LoginBusyError: (EXIT_GARMIN, "Another query is using this Garmin login. Try again shortly."),
}


def status() -> dict:
    with open_session() as client:
        return {
            "logged_in": True,
            "token_writable": token_writable(token_folder()),
            "unit_system": client.get_unit_system(),
            "time_zone": client.get_user_timezone(),
            "today": client.today().isoformat(),
        }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="garminconnect-cli",
        description="Read-only command line wrapper around the python-garminconnect library.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"python-garminconnect-cli {version('python-garminconnect-cli')} "
        f"(garminconnect {version('garminconnect')})",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status", help="Check the saved Garmin login").set_defaults(run=status)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        result = args.run()
    except tuple(ERRORS) as error:
        code, message = next(value for kind, value in ERRORS.items() if isinstance(error, kind))
        print(f"garminconnect-cli: {message}", file=sys.stderr)
        return code
    print(json.dumps(result))
    return 0
