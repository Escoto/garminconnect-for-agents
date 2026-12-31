"""Tests for commands.py."""

from argparse import Namespace
from datetime import date
from pathlib import Path

import garminconnect
import pytest

from garminconnect_for_agents import commands
from garminconnect_for_agents.errors import EXIT_AUTH, EXIT_USAGE, CliError
from garminconnect_for_agents.proxy import READS
from garminconnect_for_agents.session import TOKEN_FILE


@pytest.fixture
def terminal(monkeypatch):
    """Act as a person who types made-up credentials in a terminal."""
    monkeypatch.setattr("sys.stdin.isatty", lambda: True, raising=False)
    monkeypatch.setattr("sys.stdout.isatty", lambda: True, raising=False)
    monkeypatch.setattr("builtins.input", lambda prompt: " user@example.com ")
    monkeypatch.setattr("getpass.getpass", lambda prompt: "made-up")


@pytest.fixture
def sign_in(client, terminal):
    """Let the fake library save a new login."""
    client.login.side_effect = lambda folder: (Path(folder) / TOKEN_FILE).write_text("new")
    return client.login


def test_require_terminal_refuses_an_agent(monkeypatch):
    monkeypatch.setattr("sys.stdin.isatty", lambda: False, raising=False)
    with pytest.raises(CliError) as error:
        commands.require_terminal()
    assert error.value.code == EXIT_USAGE


def test_require_terminal_accepts_a_person(terminal):
    commands.require_terminal()


def test_ask_mfa_code(monkeypatch):
    monkeypatch.setattr("getpass.getpass", lambda prompt: " 123456 ")
    assert commands.ask_mfa_code() == "123456"


def test_login_saves_the_first_login(sign_in, home):
    assert commands.login(Namespace(replace=False)) == {"logged_in": True, "replaced": False}
    garminconnect.Garmin.assert_called_once_with("user@example.com", "made-up", prompt_mfa=commands.ask_mfa_code)
    assert (home / ".garminconnect" / TOKEN_FILE).read_text() == "new"
    assert not list((home / ".garminconnect").glob(".login-*"))


def test_login_keeps_a_saved_login_without_replace(sign_in, saved_login):
    with pytest.raises(CliError) as error:
        commands.login(Namespace(replace=False))
    assert error.value.code == EXIT_AUTH
    sign_in.assert_not_called()


def test_login_replaces_a_saved_login(sign_in, saved_login):
    assert commands.login(Namespace(replace=True)) == {"logged_in": True, "replaced": True}
    assert (saved_login / TOKEN_FILE).read_text() == "new"


@pytest.mark.parametrize(
    ("result", "expected"),
    [(garminconnect.GarminConnectAuthenticationError, garminconnect.GarminConnectAuthenticationError), (None, CliError)],
)
def test_login_keeps_the_saved_login_after_a_failure(sign_in, saved_login, result, expected):
    sign_in.side_effect = result
    with pytest.raises(expected):
        commands.login(Namespace(replace=True))
    assert (saved_login / TOKEN_FILE).read_text() == "saved"
    assert not list(saved_login.glob(".login-*"))


def test_logout_deletes_the_saved_login(saved_login, terminal):
    # The real library deletes the file. It does not connect to Garmin.
    assert commands.logout(Namespace()) == {"logged_in": False}
    assert not (saved_login / TOKEN_FILE).exists()


@pytest.mark.parametrize("command", [commands.login, commands.logout])
def test_login_and_logout_need_a_terminal(client, saved_login, monkeypatch, command):
    monkeypatch.setattr("sys.stdin.isatty", lambda: False, raising=False)
    with pytest.raises(CliError):
        command(Namespace(replace=True))
    assert (saved_login / TOKEN_FILE).read_text() == "saved"


def test_status(client, saved_login):
    assert commands.status(Namespace()) == {
        "logged_in": True,
        "token_writable": True,
        "unit_system": "metric",
        "time_zone": "Europe/Madrid",
        "today": "2026-01-02",
    }


def test_methods():
    assert commands.methods(Namespace()) == sorted(READS)


@pytest.mark.parametrize("annotation", [str, int | str, str | None, str | date | None])
def test_accepts_text(annotation):
    assert commands.accepts_text(annotation)


@pytest.mark.parametrize("annotation", [int, bool, float, int | None, list[str], list[str] | None])
def test_accepts_text_refuses_other_types(annotation):
    assert not commands.accepts_text(annotation)


@pytest.mark.parametrize(
    ("name", "texts", "expected"),
    [
        ("get_activity", ["123"], ["123"]),
        ("get_activities", ["0", "5", "running"], [0, 5, "running"]),
        (
            "get_progress_summary_between_dates",
            ["2026-01-01", "2026-01-31", "distance", "false"],
            ["2026-01-01", "2026-01-31", "distance", False],
        ),
        (
            "get_available_metrics",
            ["2026-01-01", "2026-01-31", '["running"]'],
            ["2026-01-01", "2026-01-31", ["running"]],
        ),
        ("get_multi_day_activity_lifetime_stats", ["null"], [None]),
    ],
)
def test_convert(client, name, texts, expected):
    assert commands.convert(getattr(client, name), texts) == expected


@pytest.mark.parametrize(
    ("name", "texts"),
    [
        ("get_activities", ["many"]),
        ("get_multi_day_activity_lifetime_stats", ["distance"]),
        ("get_activity", []),
        ("get_activity", ["1", "2"]),
    ],
)
def test_convert_refuses_incorrect_arguments(client, name, texts):
    with pytest.raises(ValueError):
        commands.convert(getattr(client, name), texts)


def test_call_returns_the_result_without_changes(client, saved_login):
    result = commands.call(Namespace(method="get_activities", arguments=["0", "5"]))
    assert result is client.get_activities.return_value
    client.get_activities.assert_called_once_with(0, 5)


def test_call_reports_a_value_that_the_library_refuses(client, saved_login):
    client.get_activity.side_effect = ValueError("private detail")
    with pytest.raises(CliError) as error:
        commands.call(Namespace(method="get_activity", arguments=["made-up"]))
    assert error.value.code == EXIT_USAGE
    assert "private detail" not in str(error.value)


def test_call_reports_a_type_that_the_library_refuses(client, saved_login):
    client.get_activity.side_effect = TypeError("private detail")
    with pytest.raises(CliError) as error:
        commands.call(Namespace(method="get_activity", arguments=["5"]))
    assert error.value.code == EXIT_USAGE
    assert "private detail" not in str(error.value)
