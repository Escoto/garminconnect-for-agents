"""Tests for metrics/command.py."""

import json

import pytest

from garminconnect_for_agents import cli
from garminconnect_for_agents.errors import EXIT_USAGE, CliError
from garminconnect_for_agents.metrics import command


@pytest.mark.parametrize("metric", command.METRICS)
def test_add_metrics_has_a_command_for_each_metric(metric):
    values = [name for name in command.METRICS[metric] if not name.endswith("?")]
    assert cli.build_parser().parse_args(["metrics", metric.__name__, *values]).metric is metric


def test_run_metric(client, saved_login):
    client.get_activities_by_date.return_value = []
    assert command.run_metric(cli.build_parser().parse_args(["metrics", "activities", "2026-01-01", "2026-01-02"])) == []
    client.get_activities_by_date.assert_called_once_with("2026-01-01", "2026-01-02", None, "asc")


def test_run_metric_refuses_an_incorrect_date(client, saved_login):
    with pytest.raises(CliError) as error:
        command.run_metric(cli.build_parser().parse_args(["metrics", "recovery", "made-up"]))
    assert error.value.code == EXIT_USAGE
    assert "made-up" not in str(error.value)


def test_metrics_prints_json(client, saved_login, capsys):
    client.get_activities_by_date.return_value = []
    assert cli.main(["metrics", "activities", "2026-01-01"]) == 0
    assert json.loads(capsys.readouterr().out) == []
