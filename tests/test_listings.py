"""Every listing printed in the book must produce exactly the output in its .out file."""

import os
import subprocess
import sys
from pathlib import Path

import pytest

CHAPTERS = Path(__file__).resolve().parent.parent / "chapters"
LISTINGS = sorted(CHAPTERS.glob("*/*.out"))
SOLUTIONS = sorted(CHAPTERS.glob("*/solutions/*.py"))


def run(path: Path) -> str:
    result = subprocess.run(
        [sys.executable, path.name],
        cwd=path.parent,
        capture_output=True,
        encoding="utf-8",
        env={**os.environ, "PYTHONUTF8": "1"},
        timeout=60,
    )
    assert result.returncode == 0, result.stderr
    return result.stdout


@pytest.mark.parametrize("golden", LISTINGS, ids=lambda p: f"{p.parent.name}/{p.stem}")
def test_listing_output(golden: Path) -> None:
    assert run(golden.with_suffix(".py")) == golden.read_text(encoding="utf-8")


@pytest.mark.parametrize("path", SOLUTIONS, ids=lambda p: f"{p.parent.parent.name}/{p.stem}")
def test_solution(path: Path) -> None:
    assert run(path).endswith("All checks passed.\n")
