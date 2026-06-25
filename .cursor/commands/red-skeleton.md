# RED Skeleton (Ask = RED ④)

**추가 입력 없이 동작.** `/red-test-plan` 설계표 또는 채팅의 Test ID 기준으로 스켈레톤만 작성.

## 역할

`pytest.fail("RED: {Test ID} — …")` 스켈레톤만 `tests/`에 추가.

## 규칙

- AAA 주석 (Given / When / Then)
- Then은 `pytest.fail` 한 줄만 (또는 import 실패로 ERROR)
- assert 본문·skip·xfail·통과 더미 금지
- `src/` 수정 금지
- 상수는 `entity/constants.py` import (픽스처 데이터만)
- `tests/conftest.py`의 `grid_g1` 재사용

## 완료 후

```bash
python -m pytest <대상 테스트> -v
```

보고: Test ID · FAIL 한 줄 · 변경 파일(tests/만)

Skill `magic-square-tdd`가 있으면 자동 따름.
