"""The read-only proxy between the commands and the python-garminconnect library."""

from typing import Any

import garminconnect

# The library methods that the commands can call. Read the library source before you add one.
READS = frozenset({"get_unit_system", "get_user_timezone", "today"})


class ReadOnlyGarmin:
    """Pass permitted reads to the library client and refuse all other calls."""

    def __init__(self, client: garminconnect.Garmin) -> None:
        """Keep the library client that does the work."""
        self._client = client

    def __getattr__(self, name: str) -> Any:
        """Return a permitted library method."""
        if name not in READS:
            raise AttributeError(f"{name} is not a permitted read")
        return getattr(self._client, name)
