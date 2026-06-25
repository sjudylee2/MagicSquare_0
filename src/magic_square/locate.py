from .constants import BLANK_CELL

Grid4x4 = list[list[int]]


def find_blank_coords(grid: Grid4x4) -> list[tuple[int, int]]:
    return [
        (r + 1, c + 1)
        for r, row in enumerate(grid)
        for c, v in enumerate(row)
        if v == BLANK_CELL
    ]
