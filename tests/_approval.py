"""Golden Master helpers — baseline compare / UPDATE_GOLDEN refresh."""

from __future__ import annotations

import difflib
import os
from pathlib import Path

import pytest

GOLDEN_DIR = Path(__file__).parent / "golden"
UPDATE_GOLDEN = os.environ.get("UPDATE_GOLDEN") == "1"


def _format_coords(coords: list[tuple[int, int]]) -> str:
    lines = [f"{r},{c}" for r, c in coords]
    lines.append("# 1-index row,col")
    lines.append("# row-major (I6)")
    return "\n".join(lines) + "\n"


def assert_coords_approved(case_key: str, coords: list[tuple[int, int]]) -> None:
    """Compare coords output to tests/golden/{case_key}_approved.txt.

  When UPDATE_GOLDEN=1, overwrite the golden file with the current output.
  """
    golden_path = GOLDEN_DIR / f"{case_key}_approved.txt"
    actual = _format_coords(coords)

    if UPDATE_GOLDEN:
        golden_path.parent.mkdir(parents=True, exist_ok=True)
        golden_path.write_text(actual, encoding="utf-8")
        return

    if not golden_path.exists():
        pytest.fail(
            f"Golden file missing: {golden_path.relative_to(Path(__file__).parent.parent)}. "
            f"Run with UPDATE_GOLDEN=1 after GREEN PASS."
        )

    expected = golden_path.read_text(encoding="utf-8")
    if actual == expected:
        return

    diff = "\n".join(
        difflib.unified_diff(
            expected.splitlines(),
            actual.splitlines(),
            fromfile="golden",
            tofile="actual",
            lineterm="",
        )
    )
    pytest.fail(f"Golden mismatch for {case_key}:\n{diff}")
