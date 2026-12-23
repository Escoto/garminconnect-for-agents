"""Tests for metrics/main.py."""

import json
import subprocess
import sys

import pytest

from garminconnect_cli.errors import EXIT_USAGE, CliError
from garminconnect_cli.metrics import main


@pytest.mark.parametrize("metric", main.METRICS)
def test_build_parser_has_a_command_for_each_metric(metric):
    values = [name for name in main.METRICS[metric] if not name.endswith("?")]
    assert main.build_parser().parse_args([metric.__name__, *values]).metric is metric


def test_run_metric(client, saved_login):
    client.get_activities_by_date.return_value = []
    assert main.run_metric(main.build_parser().parse_args(["activities", "2026-01-01", "2026-01-02"])) == []
    client.get_activities_by_date.assert_called_once_with("2026-01-01", "2026-01-02", None, "asc")


def test_run_metric_refuses_an_incorrect_date(client, saved_login):
    with pytest.raises(CliError) as error:
        main.run_metric(main.build_parser().parse_args(["recovery", "made-up"]))
    assert error.value.code == EXIT_USAGE
    assert "made-up" not in str(error.value)


def test_main_prints_json(client, saved_login, capsys):
    client.get_activities_by_date.return_value = []
    assert main.main(["activities", "2026-01-01"]) == 0
    assert json.loads(capsys.readouterr().out) == []


def test_the_proxy_does_not_import_the_metrics():
    code = "import sys, garminconnect_cli.cli; sys.exit(any('metrics' in name for name in sys.modules if 'garminconnect_cli' in name))"
    assert subprocess.run([sys.executable, "-c", code]).returncode == 0
