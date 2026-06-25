# Refactor Smell (Refine ⑦ — 분석만)

**코드 수정·commit 금지.**

## 전제

```bash
python -m pytest tests/ -v
```

전부 PASS 아니면 중단하고 알려줘.

## 스멜 표

| 우선순위 | 스멜 | 위치 | 근거 | Budget 내 후보 |
|----------|------|------|------|----------------|
| P0/P1/P2 | Long Method | | | |
| | Duplicated Code | | | |
| | Mysterious Name | | | |
| | Magic Number | | | |
| | ECB 위반 | | | |
| | Feature Envy | | | |

Change Budget: 파일≤3 · 클래스≤1 · 메서드≤3

## 출력

표 + `/refactor-safe`에 넘길 후보 1~3개. P0 1개만 골라 실행하라고 안내.
