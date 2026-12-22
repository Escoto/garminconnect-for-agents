"""Tests for cli.py."""

import json

import pytest

from garminconnect_cli import cli, commands
from garminconnect_cli.errors import EXIT_GARMIN, EXIT_USAGE


@pytest.mark.parametrize("argv", [["made-up-secret"], ["status", "made-up-secret"], ["get", "made-up-secret"]])
def test_parser_error_hides_typed_text(capsys, argv):
    with pytest.raises(SystemExit) as stop:
        cli.main(argv)
    assert stop.value.code == EXIT_USAGE
    assert "made-up-secret" not in capsys.readouterr().err


@pytest.mark.parametrize("name", ["status", "login", "logout", "methods"])
def test_build_parser_selects_the_command(name):
    assert cli.build_parser().parse_args([name]).run is getattr(commands, name)


def test_build_parser_reads_get():
    args = cli.build_parser().parse_args(["get", "get_activities", "0", "5"])
    assert (args.run, args.method, args.arguments) == (commands.get, "get_activities", ["0", "5"])


def test_build_parser_refuses_a_method_that_is_not_permitted():
    with pytest.raises(SystemExit) as stop:
        cli.build_parser().parse_args(["get", "delete_activity", "1"])
    assert stop.value.code == EXIT_USAGE


def test_build_parser_reads_replace():
    assert cli.build_parser().parse_args(["login", "--replace"]).replace is True


def test_build_parser_shows_both_versions(capsys):
    with pytest.raises(SystemExit) as stop:
        cli.build_parser().parse_args(["--version"])
    assert stop.value.code == 0
    assert "(garminconnect " in capsys.readouterr().out


def test_main_prints_json(client, saved_login, capsys):
    assert cli.main(["status"]) == 0
    assert json.loads(capsys.readouterr().out)["logged_in"] is True


def test_main_prints_a_date_as_text(client, saved_login, capsys):
    assert cli.main(["get", "today"]) == 0
    assert json.loads(capsys.readouterr().out) == "2026-01-02"


@pytest.mark.parametrize(("error", "code"), [(TypeError("private detail"), EXIT_GARMIN), (KeyboardInterrupt, 130)])
def test_main_returns_an_exit_code_for_an_error(client, saved_login, capsys, error, code):
    client.today.side_effect = error
    assert cli.main(["status"]) == code
    output = capsys.readouterr()
    assert output.out == ""
    assert "private detail" not in output.err
