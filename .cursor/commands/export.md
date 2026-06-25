# Export — 세션 보고서 + Transcript (`/export-session` 별칭)

**추가 입력 없이 즉시 실행.** 세션 주제·산출물·대화는 **현재 채팅 전체**에서 자동 추출. 추가 질문 금지.

## 번호 규칙

1. `Report/`·`Prompting/`의 기존 `NN.*` 파일 확인
2. 가장 큰 번호 + 1 (2자리: `01`, `02`, …)

## 생성 파일 (반드시 2개)

| 파일 | 설명 |
|------|------|
| `Report/NN.REPORT.md` | 세션 요약 보고서 |
| `Prompting/NN.Export-Transcript.md` | 대화 Export |

## 보고서 형식

- 제목: `# MagicSquare — {세션 주제}`
- 메타 표: 프로젝트, 단계, 날짜, 목적
- 섹션: 요약 / 핵심 결정·산출물 / 다음 단계
- Transcript 상호 링크

## Transcript 형식

- `_Exported on {날짜} from Cursor_`
- User / Cursor 턴 재구성
- 생성·변경 파일 목록 표

## 금지

- 기존 번호 파일 덮어쓰기
- 보고서만 또는 Transcript만 생성

Skill `magic-square-docs`가 있으면 checklist 따름.
