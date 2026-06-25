"""Track A — U-GRID-01: 4×4 격자 입력 파싱."""

from magic_square.boundary.grid_io import build_grid, parse_cell


def test_u_grid_01_empty_cell_is_blank():
    assert parse_cell("") == 0
    assert parse_cell("0") == 0


def test_u_grid_01_filled_cell_parses_int():
    assert parse_cell("7") == 7


def test_u_grid_01_build_grid_from_rows():
    rows = [
        ["16", "3", "2", "13"],
        ["5", "10", "", "8"],
        ["9", "6", "7", "12"],
        ["4", "15", "14", ""],
    ]
    grid = build_grid(rows)
    assert grid[1][2] == 0
    assert grid[3][3] == 0
    assert grid[0][0] == 16
