---
name: magic-square-tdd
description: Magic Square Dual-Track TDD. Phase red/green/refactor, /red-test-plan, /red-skeleton, /green-minimal, /refactor-safe, C2C, pytest.fail 사용 시.
---

# Magic Square TDD Skill

## ARRR ↔ TDD

| ARRR | TDD | Command |
|------|-----|---------|
| Ask | RED | /red-test-plan → /red-skeleton |
| Respond | GREEN | /green-minimal → /golden-master |
| Refine | REFACTOR | /refactor-smell → /refactor-safe |
| Repeat | 다음 RED | /export |

## Phase 선언 (첫 줄)

`Phase: {red|green|refactor|repeat} | Layer: {entity|boundary} | Track: {Logic|UI}`

## C2C Rule 1~3

1. 판단 포함 To-Do만 변환
2. 1 To-Do : 1 Test Case
3. RED 먼저, 구현은 GREEN

## RED 금지

- `src/` 수정
- skip / xfail / assert 완화
- Logic Track Domain Mock

## GREEN

- 1커밋 = 1 RED 묶음
- `constants.py` SSOT

## Track 차이

| | Track B (Logic) | Track A (UI) |
|--|-----------------|--------------|
| 경로 | tests/entity/ | tests/boundary/ |
| Mock | Domain Mock 금지 | 허용 |
| 에러 | E001~E005 emit 금지 | boundary에서 허용 |

## pytest

```bash
python -m pytest tests/ -v
python -m pytest tests/entity/ -v
python -m pytest tests/boundary/ -v
```

SSOT: `.cursorrules`, `docs/PRD.md`
