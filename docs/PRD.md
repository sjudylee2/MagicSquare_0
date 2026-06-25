# Magic Square 4×4 — PRD (SSOT)

## §1 문제 정의

부분 마방진(빈칸 2개) 학습자가 행·열만 확인하다 10선(행4·열4·대각2) 전체를 놓쳐 완료 착각·반복 수정에 빠진다.

## §2 핵심 기능

| FR ID | 요구 | 우선순위 |
|-------|------|----------|
| FR-VAL-01 | `validate_lines` — 10선 합 34 검증 | P0 |
| FR-LOC-01 | `find_blank_coords` — 빈칸(0) 좌표 탐색 | P0 |
| FR-IN-01 | boundary 입력 검증 (None·크기) | P0 |
| FR-VAL-02 | `is_magic_square` — 완전 격자 마방진 판별 | P1 |

## §3 격자 규약

- 4×4 `list[list[int]]`, `0` = 빈칸, `1`~`16` = 채운 칸
- 마방 상수 = **34** (`MAGIC_CONSTANT` SSOT)
- 10선: R1~R4, C1~C4, D1(↘), D2(↙)

## §4 validate_lines 계약

```
validate_lines(grid) -> { status, failed_lines }
```

| status | 조건 | failed_lines |
|--------|------|--------------|
| incomplete | 빈칸(0) 존재 | `[]` |
| pass | 16칸 + 10선 모두 34 | `[]` |
| fail | 16칸 + 34 아닌 선 존재 | 해당 LineId (정렬) |

## §5 find_blank_coords 계약

- 입력: 4×4 격자
- 출력: `[(row, col), ...]` — 1-index, row-major (I6)
- G1 SSOT: 빈칸 `(2,3)`, `(4,4)`

## §6 boundary 입력 계약

| 코드 | 조건 |
|------|------|
| E003 | `grid is None` |
| E001 | 행·열 크기 ≠ 4×4 |
| E002 | 빈칸(0) 0개 |

## §7 is_magic_square 계약

- 입력: 4×4 격자 (완전 채움)
- 출력: `bool` — `validate_lines(grid)["status"] == "pass"`
- G0 SSOT: `tests/conftest.py` `grid_g0` 픽스처

## §8 비범위 (Out)

- Solver / 자동 채우기
- PyQt GUI — `validation_app.py` ✅
- 1~16 중복 검증

## §9 성공 기준

1. `pytest tests/ -v` 전부 PASS
2. Golden Master matched (D-LOC-01)
3. RED → GREEN → REFACTOR 순서 준수
