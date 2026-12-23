"""The command line entry point. Results are JSON on stdout. Messages go to stderr."""

import argparse
import json
import logging
import sys
from importlib.metadata import version
from typing import NoReturn

from . import commands
from .errors import EXIT_USAGE, describe
from .proxy import READS


class Parser(argparse.ArgumentParser):
    """An argument parser that keeps typed values out of its error messages."""

    def error(self, message: str) -> NoReturn:
        """Stop without the typed text, because it can be a password."""
        self.exit(EXIT_USAGE, f"{self.prog}: Incorrect arguments. See --help.\n")


def build_parser() -> Parser:
    """Return the parser with all commands."""
    parser = Parser(
        prog="garminconnect-cli",
        description="Read-only command line wrapper around the python-garminconnect library.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"python-garminconnect-cli {version('python-garminconnect-cli')} "
        f"(garminconnect {version('garminconnect')})",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("status", help="Check the saved Garmin login").set_defaults(run=commands.status)
    login = subparsers.add_parser("login", help="Sign in and save the login (run it yourself)")
    login.add_argument("--replace", action="store_true", help="Replace the saved login")
    login.set_defaults(run=commands.login)
    subparsers.add_parser("logout", help="Delete the saved login (run it yourself)").set_defaults(run=commands.logout)
    subparsers.add_parser("methods", help="List the methods that get can call").set_defaults(run=commands.methods)
    get = subparsers.add_parser("get", help="Call one library method and print its result")
    get.add_argument("method", metavar="METHOD", choices=READS, help="A name from the methods command")
    get.add_argument("arguments", metavar="ARG", nargs="*", help="The arguments of the method, in the library order")
    get.set_defaults(run=commands.get)
    return parser


def run(parser: Parser, argv: list[str] | None) -> int:
    """Run one command of the parser and return its exit code."""
    args = parser.parse_args(argv)
    # Without a handler, Python prints the log records of the library to stderr.
    logging.getLogger().addHandler(logging.NullHandler())
    try:
        output = json.dumps(args.run(args), default=str)
    except KeyboardInterrupt:
        return 130
    except Exception as error:
        code, message = describe(error)
        print(f"{parser.prog}: {message}", file=sys.stderr)
        return code
    print(output)
    return 0


def main(argv: list[str] | None = None) -> int:
    """Run one command of garminconnect-cli and return its exit code."""
    return run(build_parser(), argv)
