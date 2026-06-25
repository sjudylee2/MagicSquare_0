# RED Test Plan (Ask = RED ③)

**추가 입력 없이 `/red-test-plan`만으로도 동작.** Phase·Layer·Track·Test ID는 채팅·PRD에서 자동 추출. 추가 질문 금지.

## 역할

C2C 설계표·테스트 플랜만 작성. `tests/`·`src/` 파일 생성 금지.

## 필수 선언

`Phase: red | Layer: {entity|boundary} | Track: {Logic|UI}`

## 출력 4블록

1. **C2C** (Rule 1~3): PRD FR 인용 → To-Do 1개 → Test ID Given/When/Then
2. **Track B** (entity): Test ID | 대상 함수 | Given→Then | Invariant | Expected RED Failure
3. **Track A** (boundary): Test ID | Given | Then | Expected RED Failure — Layer=boundary일 때 §2 대신 사용
4. **테스트 플랜**: 파일 경로, 함수명, conftest, pytest 명령, RED 묶음 범위
5. **ECB·Mock**: Logic Track → Domain Mock 금지, entity E001~E005 emit 금지

## 금지

`src/` 수정, GREEN/REFACTOR, skip/xfail, tests/·src/ 파일 생성

## 완료

한 줄: `/red-skeleton 으로 넘길 준비됐다`

SSOT: `@.cursorrules` `@docs/PRD.md`
