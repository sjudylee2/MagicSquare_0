# Test Plan — Magic Square

## Track B (Logic / entity)

| Test ID | 함수 | Given | Then | 상태 |
|---------|------|-------|------|------|
| D-LOC-01 | `find_blank_coords` | G1 | `[(2,3),(4,4)]` | PASS |
| D-MIS-01 | `find_not_exist_nums` | G1 | `[1, 11]` | PASS |
| D-VAL-01 | `is_magic_square` | G0 완전 | `True` | PASS |

## Track A (UI / boundary)

| Test ID | Given | Then | 상태 |
|---------|-------|------|------|
| U-IN-01 | `grid=None` | E003 | PASS |
| U-IN-02 | 3×4 격자 | E001 | PASS |
| U-IN-03 | 빈칸 0개 | E002 | PASS |
| U-OUT-01 | 유효 G1 | `[(2,3),(4,4)]` | PASS |
| U-GRID-01 | 4×4 입력 파싱 | 빈칸→0 | PASS |
| U-VAL-01 | 검증 결과 표시 | status/failed_lines | PASS |

## validate_lines (세션 3)

| Test | 시나리오 | 상태 |
|------|----------|------|
| T1 | 빈 격자 → incomplete | PASS |
| T2 | R2·C2 합 ≠ 34 → fail | PASS |
| T3 | 완전 마방진 → pass | PASS |
