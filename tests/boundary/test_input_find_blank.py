"""Track A (UI) — U-IN-01~03, U-OUT-01: boundary 입력·출력."""

from magic_square.boundary.locate import locate_blanks


def test_u_in_01_grid_none_returns_e003():
    result = locate_blanks(None)
    assert result["error"] == "E003"


def test_u_in_02_grid_wrong_size_returns_e001():
    grid = [[0] * 4 for _ in range(3)]
    result = locate_blanks(grid)
    assert result["error"] == "E001"


def test_u_in_03_no_blanks_returns_e002():
    grid = [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1],
    ]
    result = locate_blanks(grid)
    assert result["error"] == "E002"


def test_u_out_01_g1_returns_blank_coords(grid_g1):
    result = locate_blanks(grid_g1)
    assert result["coords"] == [(2, 3), (4, 4)]
