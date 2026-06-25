from magic_square.constants import BLANK_CELL, MAX_CELL_VALUE

Grid4x4 = list[list[int]]


def find_not_exist_nums(grid: Grid4x4) -> list[int]:
    present = {v for row in grid for v in row if v != BLANK_CELL}
    return [n for n in range(1, MAX_CELL_VALUE + 1) if n not in present]
