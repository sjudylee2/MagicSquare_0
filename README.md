# Magic Square (4×4)

## 핵심 문제

마방진의 핵심 문제는 ‘34를 못 맞춤’이 아니라, 행·열 중심의 불완전한 검증으로 10개 선(행 4·열 4·대각선 2) 전체를 끝까지 추적하지 못해 ‘완료’ 착각과 반복 수정에 빠지는 것이다.

프로그램의 중심은 풀이 알고리즘보다 **10개 선 검증을 실시간·누적·완료 불가능하게 만드는 UX**에 둔다.

## 이 README의 역할

**현재 단계: STEP 7 GUI 완료** — PyQt6 검증 데모 + U-GRID/U-VAL PASS (21 tests).

## 핵심 원칙

- **과잉 구현 금지** — 요청 범위 밖 기능·미요청 리팩터링 금지
- **테스트가 먼저** — RED에서 실패 테스트를 먼저 둔다

## 격자 (Grid4x4)

- 4×4 `list[list[int]]`, `0` = 빈칸, `1`~`16` = 채운 칸
- `MAGIC_CONSTANT` = 34, `GRID_SIZE` = 4 — `constants.py` SSOT
- 10선: R1~R4, C1~C4, D1, D2

## 계층 (Dual-Track + ECB)

| 계층 | 경로 | 역할 |
|------|------|------|
| Entity | `src/magic_square/` | `validate_lines`, `find_blank_coords` |
| Boundary | `src/magic_square/boundary/` | `locate_blanks`, `validation_app` (PyQt6) |
| Tests | `tests/` | entity / boundary / 계약 테스트 |

## 파일 구조

```
.
├── README.md
├── docs/
│   ├── PRD.md              # 요구사항 SSOT
│   └── test_plan.md        # Test ID 목록
├── Report/
│   ├── 01.REPORT.md
│   ├── 02.REPORT.md
│   ├── 03.REPORT.md
│   └── 04.REPORT.md
├── Prompting/
│   ├── 01.Export-Transcript.md
│   ├── 02.Export-Transcript.md
│   ├── 03.Export-Transcript.md
│   └── 04.Export-Transcript.md
├── .cursor/
│   ├── commands/           # /tdd-red, /red-test-plan, /export …
│   └── skills/             # magic-square-tdd, magic-square-docs
├── pyproject.toml
├── src/magic_square/
│   ├── constants.py
│   ├── validate.py
│   ├── locate.py
│   ├── missing.py           # find_not_exist_nums
│   └── boundary/
│       ├── locate.py
│       ├── grid_io.py
│       ├── display.py
│       └── validation_app.py   # PyQt6 GUI
└── tests/
    ├── test_validate_lines.py
    ├── entity/
    │   ├── test_find_blank_coords.py
    │   ├── test_find_not_exist_nums.py
    │   └── test_is_magic_square.py
    ├── boundary/
    │   ├── test_input_find_blank.py
    │   ├── test_grid_io.py
    │   └── test_validation_display.py
    ├── golden/
    └── _approval.py
```

## TDD / ARRR

1. **RED** (`/red-test-plan` → `/red-skeleton`) — `tests/`만
2. **GREEN** (`/green-minimal`) — `src/`만
3. **REFACTOR** (`/refactor-smell` → `/refactor-safe`)
4. **Repeat** (`/export`) — Report + Transcript

## 테스트 실행

```bash
pytest -q
```

현재: **21 passed**

## GUI 실행 (PyQt6)

```bash
pip install -e ".[ui]"
python -m magic_square.boundary.validation_app
```

G1 격자(빈칸 2칸) 표시 → 숫자 입력 → **[검증]** → `status` / `failed_lines` 표시.

## 환경 설정

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
```

## 문서

| 문서 | 설명 |
|------|------|
| [docs/PRD.md](docs/PRD.md) | 요구사항 SSOT |
| [docs/test_plan.md](docs/test_plan.md) | Test ID 현황 |
| [Report/01.REPORT.md](Report/01.REPORT.md) | ARRR 1사이클 |
| [Report/03.REPORT.md](Report/03.REPORT.md) | D-VAL-01 |
| [Report/04.REPORT.md](Report/04.REPORT.md) | PyQt6 GUI |

## 다음 단계

- D-SOL-01 Solver (범위 외 · 별도 승인)
- REFACTOR: `validate_grid` 회귀 Golden (선택)
