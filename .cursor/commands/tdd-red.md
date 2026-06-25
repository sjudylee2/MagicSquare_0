# TDD RED

현재 사이클은 **RED** 단계다. 아래 절차만 따른다.

## 허용 범위

| 구역 | RED에서 |
|------|---------|
| `tests/` | 수정 **가능** |
| `src/` | 수정 **금지** (읽기만) |

## 절차

1. 사용자가 지정한 테스트 케이스(예: T2) 또는 계약을 `tests/`에 **실패하는 테스트**로 추가한다.
2. 테스트는 `.cursorrules`·README의 `validate_lines` 계약을 따른다.
   - `MAGIC_CONSTANT` = 34 (테스트에 리터럴 `34` 산재 가능, `src/` SSOT는 GREEN에서)
   - 10선 ID: R1~R4, C1~C4, D1, D2
   - `failed_lines` 정렬: `R1,R2,R3,R4,C1,C2,C3,C4,D1,D2`
3. `@pytest.mark.skip`, `xfail`, `assert True` 등 우회 **금지**.
4. RED 확인 — **FAIL이 정상**:

```bash
pytest tests/test_validate_lines.py -v
```

5. 결과 보고:
   - 추가한 테스트 함수명
   - 실패 원인 (`NotImplementedError` / assertion)
   - `N failed` 요약 (`src/` 미구현이면 FAIL이 정상)

## 금지

- `src/` 수정으로 테스트를 통과시키기
- skip/xfail로 실패 숨기기
- 요청 범위 밖 테스트·기능 추가

## RED 완료 체크리스트

- [ ] `tests/`에 새 failing test 추가됨
- [ ] `pytest`에서 해당 테스트 **FAIL**
- [ ] `src/` diff 없음

## 참고

- `validate_lines`가 이미 구현된 상태면 새 테스트가 즉시 PASS할 수 있다. 진짜 RED 확인이 필요하면 이전 GREEN을 되돌리기 **전에** 사용자에게 확인한다 (`src/` 수정은 GREEN 단계).
- 다음 단계: `/tdd-green`
