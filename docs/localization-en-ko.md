# English–Korean localization

This branch introduces English and Korean output policies for eight research skills and Korean-to-English manuscript routing for writing and polishing. It is an incremental migration, not a complete localization.

## Defaults

- Interaction and analysis: explicit English or Korean preference, otherwise language of the request; English for ambiguous requests.
- Publication manuscripts: academic English unless a Korean draft is explicitly requested.
- Evidence, citations, formulas, identifiers and technical terms are preserved.

## Status

Initial entrypoint changes: writing, polishing, paper-xray, paper-card, literature-pipeline, academic-search, reviewer, statistics.
Writing and polishing route Korean notes to new language fragments. Legacy Chinese resources remain in the tree until reference and test auditing is complete. Chinese-only PDF translation, presentation, Word, patent and logging runtimes are not migrated by this change. Do not advertise this branch as fully localized.

## 검증 및 남은 작업

영어·한국어 지침과 논문 작성 라우팅을 먼저 변경합니다. 나머지 Skill, 문서, 템플릿, 실행 스크립트, 글꼴 및 회귀 테스트는 후속 변경 대상입니다. 기존 연구 검증 절차와 저작권 고지는 유지합니다.
