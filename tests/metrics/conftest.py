"""Fixtures for the metrics."""

import pytest

from garminconnect_for_agents.proxy import ReadOnlyGarmin


@pytest.fixture
def garmin(client):
    """Return the real proxy with the fake client. Thus, a metric fails if it uses a method that is not in READS."""
    return ReadOnlyGarmin(client)
