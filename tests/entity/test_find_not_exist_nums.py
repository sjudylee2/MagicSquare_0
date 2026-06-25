from magic_square.missing import find_not_exist_nums


def test_d_mis_01_g1_missing_nums_sorted(grid_g1):
    # Given: G1 (빈칸 2개, 값 1·11 미포함) When: find_not_exist_nums(grid_g1)
    # Then: [1, 11] 오름차순
    assert find_not_exist_nums(grid_g1) == [1, 11]
