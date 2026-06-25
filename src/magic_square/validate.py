from typing import Literal, TypedDict

from magic_square.constants import GRID_SIZE, MAGIC_CONSTANT

Grid4x4 = list[list[int]]
LineId = Literal["R1", "R2", "R3", "R4", "C1", "C2", "C3", "C4", "D1", "D2"]

LINE_ORDER: tuple[LineId, ...] = (
    "R1",
    "R2",
    "R3",
    "R4",
    "C1",
    "C2",
    "C3",
    "C4",
    "D1",
    "D2",
)


class ValidationResult(TypedDict):
    status: Literal["pass", "fail", "incomplete"]
    failed_lines: list[LineId]


def _line_sums(grid: Grid4x4) -> dict[LineId, int]:
    sums: dict[LineId, int] = {}
    for r, lid in enumerate(("R1", "R2", "R3", "R4")):
        sums[lid] = sum(grid[r][c] for c in range(GRID_SIZE))
    for c, lid in enumerate(("C1", "C2", "C3", "C4")):
        sums[lid] = sum(grid[r][c] for r in range(GRID_SIZE))
    sums["D1"] = sum(grid[i][i] for i in range(GRID_SIZE))
    sums["D2"] = sum(grid[i][GRID_SIZE - 1 - i] for i in range(GRID_SIZE))
    return sums


def validate_lines(grid: Grid4x4) -> ValidationResult:
    """Return pass/fail/incomplete and failed line IDs for a 4×4 grid."""
    if any(cell == 0 for row in grid for cell in row):
        return {"status": "incomplete", "failed_lines": []}

    failed = [lid for lid in LINE_ORDER if _line_sums(grid)[lid] != MAGIC_CONSTANT]
    if failed:
        return {"status": "fail", "failed_lines": failed}
    return {"status": "pass", "failed_lines": []}


def is_magic_square(grid: Grid4x4) -> bool:
    return validate_lines(grid)["status"] == "pass"
