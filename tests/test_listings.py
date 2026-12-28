"""Run every chapter's code the way a reader would.

- Every listing with a .out file must print exactly what that file holds.
- Every solution must end with "All checks passed."
- Every chapter's own test files must pass, each in its own process, because
  several chapters have files with the same name (server.py, shop.py).
"""

import os
import socket
import subprocess
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

import pytest

CHAPTERS = Path(__file__).resolve().parent.parent / "chapters"
LISTINGS = sorted(CHAPTERS.glob("*/*.out"))
SOLUTIONS = sorted(CHAPTERS.glob("*/solutions/*.py"))
CHAPTER_TESTS = sorted(CHAPTERS.glob("*/test_*.py"))
ENV = {**os.environ, "PYTHONUTF8": "1"}

# These listings talk to a server that the reader starts in another terminal.
NEEDS_SERVER = {
    "ch08-remote-servers/try_it": "server.py",
    "ch09-sign-in-and-permissions/try_it": "server.py",
}


def run(*args: str, cwd: Path) -> str:
    result = subprocess.run(
        [sys.executable, *args],
        cwd=cwd,
        capture_output=True,
        encoding="utf-8",
        env=ENV,
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return result.stdout


def port_open(port: int) -> bool:
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


@contextmanager
def running(script: str, cwd: Path, port: int = 8000) -> Iterator[None]:
    assert not port_open(port), f"Port {port} is already in use. Stop the program using it first."
    process = subprocess.Popen(
        [sys.executable, script],
        cwd=cwd,
        env=ENV,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(100):
            if port_open(port):
                break
            time.sleep(0.1)
        yield
    finally:
        process.terminate()
        process.wait(timeout=10)


@pytest.mark.parametrize("golden", LISTINGS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_listing_output(golden: Path) -> None:
    if (golden.parent / "composer.json").exists() and not (golden.parent / "vendor").exists():
        pytest.skip("run `composer install` in the chapter folder first")
    script = golden.with_suffix(".py")
    expected = golden.read_text(encoding="utf-8")
    server = NEEDS_SERVER.get(f"{golden.parent.name}/{golden.stem}")
    if server:
        with running(server, golden.parent):
            assert run(script.name, cwd=golden.parent) == expected
    else:
        assert run(script.name, cwd=golden.parent) == expected


@pytest.mark.parametrize("path", SOLUTIONS, ids=lambda p: f"{p.parent.parent.name}/{p.stem}")
def test_solution(path: Path) -> None:
    assert run(path.name, cwd=path.parent).endswith("All checks passed.\n")


@pytest.mark.parametrize("path", CHAPTER_TESTS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_chapter(path: Path) -> None:
    run("-m", "pytest", "-q", "-p", "no:cacheprovider", "--rootdir=.", path.name, cwd=path.parent)
