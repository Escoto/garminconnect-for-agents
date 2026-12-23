"""The saved Garmin login and the session that uses it."""

import contextlib
import errno
import os
import time
from collections.abc import Iterator
from pathlib import Path

import garminconnect

from .errors import EXIT_AUTH, EXIT_GARMIN, CliError
from .proxy import ReadOnlyGarmin

TOKEN_FILE = "garmin_tokens.json"
LOCK_FILE = ".garmin_tokens.lock"
LOCK_WAIT_SECONDS = 60
BUSY_ERRNOS = {errno.EAGAIN, errno.EWOULDBLOCK, errno.EACCES, errno.EDEADLK}


def token_folder() -> Path:
    """Return the default login folder of python-garminconnect."""
    return Path.home() / ".garminconnect"


def token_writable(folder: Path) -> bool:
    """Return True if the library can save a login that Garmin refreshes during a query."""
    token = folder / TOKEN_FILE
    return os.access(folder, os.W_OK) and (not token.exists() or os.access(token, os.W_OK))


def set_lock(fd: int, locked: bool) -> None:
    """Lock or unlock an open file, or raise OSError if another process holds the lock."""
    if os.name == "nt":
        import msvcrt

        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK if locked else msvcrt.LK_UNLCK, 1)
    else:
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB if locked else fcntl.LOCK_UN)


@contextlib.contextmanager
def token_lock(folder: Path, wait: float = LOCK_WAIT_SECONDS) -> Iterator[None]:
    """Let one process at a time use the saved login.

    The garmin-connect skill uses the same lock file. If the file system does not support
    locks, the command continues without one.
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
                set_lock(fd, True)
                locked = True
            except OSError as error:
                if error.errno not in BUSY_ERRNOS:
                    break
                if time.monotonic() >= deadline:
                    raise CliError(EXIT_GARMIN, "Another command is using the login. Try again shortly.") from None
                time.sleep(0.2)
        yield
    finally:
        if locked:
            set_lock(fd, False)
        os.close(fd)


@contextlib.contextmanager
def open_session() -> Iterator[ReadOnlyGarmin]:
    """Yield a read-only proxy for the saved login and keep the login locked until the block ends."""
    folder = token_folder()
    if not (folder / TOKEN_FILE).is_file():
        raise CliError(EXIT_AUTH, "No saved Garmin login. Run the login command in your terminal.")
    with token_lock(folder):
        client = garminconnect.Garmin()
        client.login(str(folder))
        yield ReadOnlyGarmin(client)
