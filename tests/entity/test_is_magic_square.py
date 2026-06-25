from magic_square.validate import is_magic_square


def test_d_val_01_complete_grid_is_magic_square(grid_g0):
    # Given: G0 완전 마방진 When: is_magic_square(grid_g0) Then: True
    assert is_magic_square(grid_g0) is True
