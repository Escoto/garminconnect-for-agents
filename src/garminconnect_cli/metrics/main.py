"""The command line of the metrics: garminconnect-metrics."""

from argparse import Namespace
from typing import Any

from ..cli import Parser, run
from ..errors import EXIT_USAGE, CliError
from ..session import open_session
from .activities import activities, activity
from .performance import performance
from .recovery import baseline, recovery

# Each metric and its arguments. A question mark shows an optional argument.
METRICS = {
    activities: ("start", "end?"),
    activity: ("activity_id",),
    recovery: ("start", "end?"),
    baseline: ("start", "end"),
    performance: ("day?",),
}


def build_parser() -> Parser:
    """Return the parser with one command for each metric."""
    parser = Parser(prog="garminconnect-metrics", description="Custom metrics on top of garminconnect-cli.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for metric, names in METRICS.items():
        command = subparsers.add_parser(metric.__name__, help=metric.__doc__.splitlines()[0])
        for name in names:
            command.add_argument(name.rstrip("?"), nargs="?" if name.endswith("?") else None)
        command.set_defaults(run=run_metric, metric=metric, names=[name.rstrip("?") for name in names])
    return parser


def run_metric(args: Namespace) -> Any:
    """Calculate one metric with the saved login."""
    with open_session() as garmin:
        try:
            return args.metric(garmin, *(getattr(args, name) for name in args.names))
        except ValueError:
            raise CliError(EXIT_USAGE, "Incorrect arguments for this metric. Use YYYY-MM-DD for dates.") from None


def main(argv: list[str] | None = None) -> int:
    """Run one metric and return its exit code."""
    return run(build_parser(), argv)
