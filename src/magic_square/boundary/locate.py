from magic_square.constants import BLANK_CELL, GRID_SIZE
from magic_square.locate import find_blank_coords

Grid = list[list[int]]


def locate_blanks(grid: Grid | None) -> dict:
    if grid is None:
        return {"error": "E003"}
    if len(grid) != GRID_SIZE or any(len(row) != GRID_SIZE for row in grid):
        return {"error": "E001"}
    if not any(cell == BLANK_CELL for row in grid for cell in row):
        return {"error": "E002"}
    return {"coords": find_blank_coords(grid)}
