"""Tests for commands.py."""

from argparse import Namespace

from garminconnect_cli import commands


def test_status(client, saved_login):
    assert commands.status(Namespace()) == {
        "logged_in": True,
        "token_writable": True,
        "unit_system": "metric",
        "time_zone": "Europe/Madrid",
        "today": "2026-01-02",
    }
