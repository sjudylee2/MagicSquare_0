---
name: magic-square-docs
description: Magic Square 세션 Report·Transcript를 Report/·Prompting/에 생성. /export, repeat Phase, ARRR 완료 보고 시 사용.
---

# Magic Square Docs Skill

## 워크플로

### A — 입력 수집

- 직전 Report 1개 (형식 SSOT)
- `git status`, `git diff --stat`, `git log -3`
- `python -m pytest tests/ -v`
- Phase · Track · Test ID · Command

### B — 번호

`NN = max(Report/*.md, Prompting/*.md 번호) + 1`

### C — Report

`Report/NN.REPORT.md` — `report-template.md` 참조

### D — Transcript

`Prompting/NN.Export-Transcript.md` — `transcript-template.md` 참조

### E — README

문서 표에 Report NN 링크 추가

### F — 완료 보고

저장 경로 2개 + 한 줄 요약

## 금지

- git commit 임의 실행
- UPDATE_GOLDEN 임의 실행
- 채팅에 없는 pytest 결과 기재

템플릿: `report-template.md`, `transcript-template.md`, `phase-checklist.md`
