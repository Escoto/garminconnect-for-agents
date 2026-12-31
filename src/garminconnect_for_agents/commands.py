"""The commands of the CLI. Each one receives the parsed arguments and returns the data to print."""

import getpass
import inspect
import json
import os
import sys
import tempfile
from argparse import Namespace
from collections.abc import Callable
from pathlib import Path
from types import UnionType
from typing import Any, get_args

import garminconnect

from .errors import EXIT_AUTH, EXIT_USAGE, CliError
from .proxy import READS
from .session import TOKEN_FILE, open_session, token_folder, token_lock, token_writable


def require_terminal() -> None:
    """Stop unless a person runs the command in a terminal."""
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise CliError(EXIT_USAGE, "Run this command yourself in an interactive terminal.")


def ask_mfa_code() -> str:
    """Ask for the MFA code without showing it."""
    return getpass.getpass("MFA code: ").strip()


def login(args: Namespace) -> dict[str, Any]:
    """Sign in and save the login.

    The new login goes to a temporary folder first, so a failed sign-in keeps the old login.
    """
    require_terminal()
    folder = token_folder()
    token = folder / TOKEN_FILE
    replaced = token.exists()
    if replaced and not args.replace:
        raise CliError(EXIT_AUTH, "A saved login exists. To sign in again, use login --replace.")
    folder.mkdir(mode=0o700, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".login-", dir=folder) as staging:
        email = input("Garmin email: ").strip()
        password = getpass.getpass("Garmin password: ")
        garminconnect.Garmin(email, password, prompt_mfa=ask_mfa_code).login(staging)
        new_token = Path(staging) / TOKEN_FILE
        if not new_token.is_file():
            raise CliError(EXIT_AUTH, "The library did not save the login.")
        with token_lock(folder):
            os.replace(new_token, token)
    return {"logged_in": True, "replaced": replaced}


def logout(args: Namespace) -> dict[str, Any]:
    """Delete the saved login from this computer."""
    require_terminal()
    folder = token_folder()
    with token_lock(folder):
        garminconnect.Garmin().logout(str(folder))
    return {"logged_in": (folder / TOKEN_FILE).exists()}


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


def methods(args: Namespace) -> list[str]:
    """Return the names of the permitted library methods."""
    return sorted(READS)


def accepts_text(annotation: Any) -> bool:
    """Tell if a library argument with this type can be text."""
    return str in (get_args(annotation) if isinstance(annotation, UnionType) else (annotation,))


def convert(method: Callable[..., Any], texts: list[str]) -> list[Any]:
    """Read the typed text as JSON where the library method does not accept text."""
    signature = inspect.signature(method)
    try:
        arguments = signature.bind(*texts).arguments
    except TypeError:
        raise ValueError("Incorrect number of arguments") from None
    return [
        text if accepts_text(signature.parameters[name].annotation) else json.loads(text)
        for name, text in arguments.items()
    ]


def call(args: Namespace) -> Any:
    """Call one permitted library method and return its result without changes."""
    with open_session() as garmin:
        method = getattr(garmin, args.method)
        try:
            return method(*convert(method, args.arguments))
        except (TypeError, ValueError):
            raise CliError(EXIT_USAGE, "Incorrect arguments for this method.") from None
