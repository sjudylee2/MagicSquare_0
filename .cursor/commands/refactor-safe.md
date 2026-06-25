# Refactor Safe

`/refactor-smell` 표에서 선택한 **스멜 1개만** 실행.

## 원칙

- 입출력·예외·golden 포맷 변경 금지
- Change Budget: 파일≤3 · 클래스≤1 · 메서드≤3
- 기능 추가·버그 수정 금지 (별도 GREEN)
- assert 완화·skip 금지

## 완료 후

```bash
python -m pytest tests/ -v
```

golden matched (UPDATE_GOLDEN 없음) 확인.

golden diff: 의도적 → ISS 문서화 + UPDATE_GOLDEN=1 / 비의도 → 롤백

## 보고

변경 요약 · pytest 결과 · golden matched 여부
