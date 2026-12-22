"""Offline tests. A fake client replaces Garmin, and a temporary folder replaces the user's home."""

import json
from datetime import date

import garminconnect
import pytest

from garminconnect_cli import cli, session


class FakeGarmin:
    login_error = None

    def login(self, tokenstore):
        self.tokenstore = tokenstore
        if self.login_error:
            raise self.login_error

    def get_unit_system(self):
        return "metric"

    def get_user_timezone(self):
        return "Europe/Madrid"

    def today(self):
        return date(2026, 1, 2)


@pytest.fixture
def home(tmp_path, monkeypatch):
    monkeypatch.setattr(session.Path, "home", lambda: tmp_path)
    monkeypatch.setattr(garminconnect, "Garmin", FakeGarmin)
    return tmp_path


@pytest.fixture
def saved_login(home):
    folder = home / ".garminconnect"
    folder.mkdir()
    (folder / session.TOKEN_FILE).write_text("{}")
    return folder


def test_status_prints_json(saved_login, capsys):
    assert cli.main(["status"]) == 0
    assert json.loads(capsys.readouterr().out) == {
        "logged_in": True,
        "token_writable": True,
        "unit_system": "metric",
        "time_zone": "Europe/Madrid",
        "today": "2026-01-02",
    }


def test_status_without_login(home, capsys):
    assert cli.main(["status"]) == cli.EXIT_AUTH
    output = capsys.readouterr()
    assert output.out == ""
    assert "No saved Garmin login" in output.err


@pytest.mark.parametrize(
    ("error", "code"),
    [
        (garminconnect.GarminConnectAuthenticationError, cli.EXIT_AUTH),
        (garminconnect.GarminConnectTooManyRequestsError, cli.EXIT_RATE),
        (garminconnect.GarminConnectConnectionError, cli.EXIT_GARMIN),
        (garminconnect.GarminConnectNotFoundError, cli.EXIT_GARMIN),
    ],
)
def test_garmin_errors_become_exit_codes(saved_login, monkeypatch, capsys, error, code):
    monkeypatch.setattr(FakeGarmin, "login_error", error("private detail"))
    assert cli.main(["status"]) == code
    output = capsys.readouterr()
    assert output.out == ""
    assert "private detail" not in output.err


def test_login_is_locked_during_a_query(saved_login):
    with session.open_session():
        with pytest.raises(session.LoginBusyError):
            with session.token_lock(saved_login, wait=0):
                pass
    with session.token_lock(saved_login, wait=0):
        pass


def test_version_names_the_wrapped_library(capsys):
    with pytest.raises(SystemExit) as stop:
        cli.main(["--version"])
    assert stop.value.code == 0
    assert "garminconnect " in capsys.readouterr().out


def test_unknown_command_is_a_usage_error():
    with pytest.raises(SystemExit) as stop:
        cli.main(["delete_activity"])
    assert stop.value.code == 2
