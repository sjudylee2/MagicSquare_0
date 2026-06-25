from magic_square.constants import BLANK_CELL, GRID_SIZE


def parse_cell(text: str) -> int:
    stripped = text.strip()
    if stripped == "" or stripped == "0":
        return BLANK_CELL
    return int(stripped)


def build_grid(rows: list[list[str]]) -> list[list[int]]:
    return [[parse_cell(rows[r][c]) for c in range(GRID_SIZE)] for r in range(GRID_SIZE)]
