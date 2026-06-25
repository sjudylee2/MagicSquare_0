"""Track A — U-VAL-01: 검증 결과 표시."""

from magic_square.boundary.display import format_validation_result


def test_u_val_01_pass_shows_status():
    text = format_validation_result({"status": "pass", "failed_lines": []})
    assert "pass" in text


def test_u_val_01_fail_lists_failed_lines():
    text = format_validation_result({"status": "fail", "failed_lines": ["R2", "C2"]})
    assert "fail" in text
    assert "R2" in text
    assert "C2" in text


def test_u_val_01_incomplete_shows_status():
    text = format_validation_result({"status": "incomplete", "failed_lines": []})
    assert "incomplete" in text


def test_u_val_01_g1_grid_validate_incomplete():
    from magic_square.boundary.display import validate_grid

    rows = [
        ["16", "3", "2", "13"],
        ["5", "10", "", "8"],
        ["9", "6", "7", "12"],
        ["4", "15", "14", ""],
    ]
    text = validate_grid(rows)
    assert "incomplete" in text
