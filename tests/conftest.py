"""Shared fixtures. They replace Garmin and the home folder, so that the tests run offline."""

from datetime import date
from unittest.mock import create_autospec

import garminconnect
import pytest

from garminconnect_for_agents import session


@pytest.fixture
def home(tmp_path, monkeypatch):
    """Use a temporary home folder."""
    monkeypatch.setattr(session.Path, "home", lambda: tmp_path)
    return tmp_path


@pytest.fixture
def client(home, monkeypatch):
    """Replace the library client with a fake that has the same methods."""
    fake = create_autospec(garminconnect.Garmin)
    monkeypatch.setattr(garminconnect, "Garmin", fake)
    fake.return_value.get_unit_system.return_value = "metric"
    fake.return_value.get_user_timezone.return_value = "Europe/Madrid"
    fake.return_value.today.return_value = date(2026, 1, 2)
    return fake.return_value


@pytest.fixture
def saved_login(home):
    """Create a saved login with made-up content and return its folder."""
    folder = home / ".garminconnect"
    folder.mkdir()
    (folder / session.TOKEN_FILE).write_text("saved")
    return folder
