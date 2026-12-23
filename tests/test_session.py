"""Tests for session.py."""

import os

import pytest

from garminconnect_for_agents import session
from garminconnect_for_agents.errors import EXIT_AUTH, EXIT_GARMIN, CliError
from garminconnect_for_agents.proxy import ReadOnlyGarmin


def test_token_folder(home):
    assert session.token_folder() == home / ".garminconnect"


def test_token_writable(saved_login, monkeypatch):
    assert session.token_writable(saved_login)
    monkeypatch.setattr(os, "access", lambda path, mode: False)
    assert not session.token_writable(saved_login)


def test_set_lock(saved_login):
    path = saved_login / session.LOCK_FILE
    first, second = (os.open(path, os.O_RDWR | os.O_CREAT) for _ in range(2))
    try:
        session.set_lock(first, True)
        with pytest.raises(OSError):
            session.set_lock(second, True)
        session.set_lock(first, False)
        session.set_lock(second, True)
        session.set_lock(second, False)
    finally:
        os.close(first)
        os.close(second)


def test_token_lock_refuses_a_second_user(saved_login):
    with session.token_lock(saved_login):
        with pytest.raises(CliError) as error:
            with session.token_lock(saved_login, wait=0):
                pass
    assert error.value.code == EXIT_GARMIN
    with session.token_lock(saved_login, wait=0):
        pass


def test_token_lock_continues_without_a_folder(home):
    with session.token_lock(home / "missing"):
        pass


def test_open_session_yields_the_proxy(client, saved_login):
    with session.open_session() as garmin:
        assert isinstance(garmin, ReadOnlyGarmin)
    client.login.assert_called_once_with(str(saved_login))


def test_open_session_needs_a_saved_login(client):
    with pytest.raises(CliError) as error:
        with session.open_session():
            pass
    assert error.value.code == EXIT_AUTH
    client.login.assert_not_called()
