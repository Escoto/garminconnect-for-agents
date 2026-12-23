"""Tests for cli.py."""

import json
import logging
from argparse import Namespace
from types import SimpleNamespace

import garminconnect
import pytest
import requests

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


def test_run_uses_the_name_of_the_parser(capsys):
    parser = cli.Parser(prog="made-up")
    parser.set_defaults(run=lambda args: Namespace().missing)
    assert cli.run(parser, []) == EXIT_GARMIN
    assert capsys.readouterr().err.startswith("made-up: ")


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


def api_error(status):
    """Return the error that the library raises for an HTTP status."""
    error = garminconnect.GarminConnectConnectionError(f"API Error {status} - private detail")
    error.response = SimpleNamespace(status_code=status)
    return error


@pytest.mark.parametrize(
    ("failure", "message"),
    [
        (api_error(503), "Garmin has a server error. Try again later."),
        (api_error(404), "Garmin has no data for this request. Do not try again."),
        (requests.ConnectionError("private detail"), "Garmin is unreachable or sent no data. Try again later."),
    ],
)
def test_main_prints_only_our_message(saved_login, monkeypatch, capsys, failure, message):
    # The real library handles the error. Without log handlers, Python prints log records to stderr.
    monkeypatch.setattr(logging.root, "handlers", [])
    monkeypatch.setattr("time.sleep", lambda seconds: None)
    monkeypatch.setattr(garminconnect.Garmin, "login", lambda self, folder: None)

    def fail(*args, **kwargs):
        raise failure

    monkeypatch.setattr("garminconnect.client.Client.connectapi", fail)
    assert cli.main(["get", "get_activity", "1"]) == EXIT_GARMIN
    output = capsys.readouterr()
    assert output.out == ""
    assert output.err == f"garminconnect-cli: {message}\n"
