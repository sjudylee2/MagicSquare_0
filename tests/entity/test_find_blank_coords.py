from magic_square.locate import find_blank_coords

from tests._approval import assert_coords_approved


def test_d_loc_01_blank_coords_row_major(grid_g1):
    # Given: G1 격자(0이 2개) When: find_blank_coords(grid_g1)
    # Then: [(2,3),(4,4)] (1-index, row-major)
    coords = find_blank_coords(grid_g1)
    assert coords == [(2, 3), (4, 4)]
    assert_coords_approved("d_loc_01_blank_coords_row_major", coords)
