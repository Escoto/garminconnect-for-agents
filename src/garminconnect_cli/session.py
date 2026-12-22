"""Open a Garmin session from the saved login. This module never handles a password."""

import contextlib
import errno
import os
import time
from collections.abc import Iterator
from pathlib import Path

import garminconnect

TOKEN_FILE = "garmin_tokens.json"
LOCK_FILE = ".garmin_tokens.lock"
LOCK_WAIT_SECONDS = 60
BUSY_ERRNOS = {errno.EAGAIN, errno.EWOULDBLOCK, errno.EACCES, errno.EDEADLK}


class NoLoginError(Exception):
    """There is no saved Garmin login."""


class LoginBusyError(Exception):
    """Another process is using the saved login."""


def token_folder() -> Path:
    """The default location of python-garminconnect, in the current user's home."""
    return Path.home() / ".garminconnect"


def token_writable(folder: Path) -> bool:
    """The library can refresh the login during any request and then rewrites the token file."""
    token = folder / TOKEN_FILE
    return os.access(folder, os.W_OK) and (not token.exists() or os.access(token, os.W_OK))


def _set_lock(fd: int, locked: bool) -> None:
    if os.name == "nt":
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK if locked else msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB if locked else fcntl.LOCK_UN)


@contextlib.contextmanager
def token_lock(folder: Path, wait: float = LOCK_WAIT_SECONDS) -> Iterator[None]:
    """Let one process at a time use the login, so concurrent refreshes cannot overwrite each other.

    The garmin-connect skill uses the same lock file. If the folder or file system does not
    support a lock, the query continues without this protection.
    """
    try:
        fd = os.open(folder / LOCK_FILE, os.O_RDWR | os.O_CREAT, 0o600)
    except OSError:
        yield
        return
    locked = False
    try:
        deadline = time.monotonic() + wait
        while not locked:
            try:
                _set_lock(fd, True)
                locked = True
            except OSError as error:
                if error.errno not in BUSY_ERRNOS:
                    break
                if time.monotonic() >= deadline:
                    raise LoginBusyError from None
                time.sleep(0.2)
        yield
    finally:
        if locked:
            _set_lock(fd, False)
        os.close(fd)


@contextlib.contextmanager
def open_session() -> Iterator[garminconnect.Garmin]:
    """Yield a client that uses the saved login. The login stays locked until the block ends."""
    folder = token_folder()
    if not (folder / TOKEN_FILE).is_file():
        raise NoLoginError
    with token_lock(folder):
        client = garminconnect.Garmin()
        client.login(str(folder))
        yield client
