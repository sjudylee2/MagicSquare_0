from magic_square.validate import validate_lines

VALID_4X4 = [
    [16, 3, 2, 13],
    [5, 10, 11, 8],
    [9, 6, 7, 12],
    [4, 15, 14, 1],
]

LINE_ORDER = ["R1", "R2", "R3", "R4", "C1", "C2", "C3", "C4", "D1", "D2"]


def test_empty_grid_is_incomplete():
    grid = [[0] * 4 for _ in range(4)]
    result = validate_lines(grid)
    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []


def test_partially_filled_grid_is_incomplete():
    grid = [row[:] for row in VALID_4X4]
    grid[3][3] = 0
    result = validate_lines(grid)
    assert result["status"] == "incomplete"
    assert result["failed_lines"] == []


def test_valid_magic_square_passes():
    result = validate_lines(VALID_4X4)
    assert result["status"] == "pass"
    assert result["failed_lines"] == []


def test_wrong_row_fails_with_row_id():
    grid = [row[:] for row in VALID_4X4]
    grid[1][0] = 1
    result = validate_lines(grid)
    assert result["status"] == "fail"
    assert "R2" in result["failed_lines"]


def test_wrong_diagonal_d2_fails():
    grid = [row[:] for row in VALID_4X4]
    grid[0][3] = 1
    result = validate_lines(grid)
    assert result["status"] == "fail"
    assert "D2" in result["failed_lines"]


def test_multiple_failed_lines_sorted():
    grid = [[1] * 4 for _ in range(4)]
    result = validate_lines(grid)
    assert result["status"] == "fail"
    assert result["failed_lines"] == LINE_ORDER


def test_t2_row_sum_not_34_is_fail():
    """T2: complete grid; R2∩C2 cell 10→11 so R2 and C2 sum to 35."""
    grid = [row[:] for row in VALID_4X4]
    grid[1][1] = 11
    result = validate_lines(grid)
    assert result["status"] == "fail"
    assert "R2" in result["failed_lines"]
    assert "C2" in result["failed_lines"]
