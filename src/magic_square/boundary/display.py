from magic_square.boundary.grid_io import build_grid
from magic_square.boundary.locate import locate_blanks
from magic_square.validate import ValidationResult, validate_lines


def format_validation_result(result: ValidationResult) -> str:
    status = result["status"]
    lines = [f"status: {status}"]
    if result["failed_lines"]:
        lines.append("failed_lines: " + ", ".join(result["failed_lines"]))
    return "\n".join(lines)


def validate_grid(rows: list[list[str]]) -> str:
    grid = build_grid(rows)
    blank = locate_blanks(grid)
    if "error" in blank:
        return f"error: {blank['error']}"
    return format_validation_result(validate_lines(grid))
