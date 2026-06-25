import pytest

VALID_4X4 = [
    [16, 3, 2, 13],
    [5, 10, 11, 8],
    [9, 6, 7, 12],
    [4, 15, 14, 1],
]


@pytest.fixture
def grid_g0():
    """G0: complete valid 4×4 magic square."""
    return [row[:] for row in VALID_4X4]


@pytest.fixture
def grid_g1():
    """G1: blanks at (2,3) and (4,4) — I6 row-major, 1-based coords."""
    grid = [row[:] for row in VALID_4X4]
    grid[1][2] = 0
    grid[3][3] = 0
    return grid
