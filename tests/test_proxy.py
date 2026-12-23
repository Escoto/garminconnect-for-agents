"""Tests for proxy.py."""

import garminconnect
import pytest

from garminconnect_for_agents.proxy import READS, ReadOnlyGarmin


def test_reads_exist_in_the_library():
    assert [name for name in READS if not callable(getattr(garminconnect.Garmin, name, None))] == []


def test_init_does_not_call_the_client(client):
    ReadOnlyGarmin(client)
    assert client.mock_calls == []


def test_getattr_passes_a_permitted_read(client):
    assert ReadOnlyGarmin(client).get_unit_system() == "metric"
    client.get_unit_system.assert_called_once_with()


@pytest.mark.parametrize(
    "name",
    ["delete_activity", "schedule_training_plan", "download_activity", "connectapi", "login", "client"],
)
def test_getattr_refuses_all_other_names(client, name):
    with pytest.raises(AttributeError, match="not a permitted read"):
        getattr(ReadOnlyGarmin(client), name)
