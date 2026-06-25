# Golden Master

**전제: 대상 Test ID pytest PASS**

## 절차

1. `tests/_approval.py` — `assert_coords_approved` (없으면 생성)
2. 테스트에 golden 경로 연결: `tests/golden/{case_key}_approved.txt`
3. 기준 생성:

```bash
set UPDATE_GOLDEN=1
python -m pytest <대상 테스트> -v
```

4. 검증 (UPDATE_GOLDEN 없음) → matched 확인

## 규칙

- golden 수동 편집으로 통과 우회 금지
- 1-index row,col, row-major 포맷 고정

## 보고

golden 파일 경로 · matched 여부 · diff 있으면 요약
