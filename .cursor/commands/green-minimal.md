# GREEN Minimal (Respond = GREEN)

**추가 입력 없이 동작.** RED 1묶음당 최소 구현. 1커밋 = 1 RED 묶음.

## 절차

1. RED 재확인 — 의도적 fail 상태인지 pytest 실행
2. `src/` 최소 구현 (하드코딩·매직넘버 금지 → `constants.py` SSOT)
3. `pytest.fail` 제거 → 실제 assert로 교체
4. PASS 확인:

```bash
python -m pytest <단일 테스트> -v
python -m pytest <파일> -v
```

## 금지

- 이번 RED 묶음 외 ID 동시 해결
- REFACTOR
- assert 완화
- entity에서 E001~E005 emit (boundary만 허용)
- ECB: entity → boundary/control import 금지

## 보고

PASS Test ID · 변경 파일 · 회귀 실패 시 즉시 수정

git commit은 사용자 요청 시만.
