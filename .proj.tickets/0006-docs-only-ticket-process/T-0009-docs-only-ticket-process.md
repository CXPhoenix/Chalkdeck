---
id: T-0009
title: Write the documentation-only ticket process and the stricter code-ticket loop into the workflow
epic: 0006-docs-only-ticket-process
status: processing
blocked_by: []
docs_only: true
verbatim: true
---

## Context

The workflow assumes every ticket is code (stage 5 says only "Run `/implement`, which uses
`/tdd`"), gives two times for the coverage report table, and keeps the owner's ruling D1 only in a
ticket and agent memory. Epic 0005 also showed gaps in the code-ticket loop: batch-written tests,
mutations outside the approved table, and red evidence in loose blobs. Spec
`.proj.specs/0006-docs-only-ticket-process/spec.en.md` (revision 3) and its `traceability.md`
define the fix; this ticket lands all of it.

This is a documentation-only ticket: every region it lands is prose in `docs/`, `AGENTS.md`,
`GLOSSARY.md` and `.proj.specs/OPEN-QUESTIONS.md`. By Ruling R6 (Z1) it runs under T1's checklist,
T2's verbatim review and T8's keys before those texts are on `main`.

## Deliverable

Lands every target text of the spec, each in the region `traceability.md` names. All eight are
verbatim regions:

- `docs/agents/workflow.md`: T15 (stage 4 gate), T1 (stage 5), T2 (stage 6).
- `AGENTS.md`: T14 (pipeline row 5), T6 (hard rule 2).
- `docs/agents/issue-tracker.md`: T8 (the two frontmatter keys).
- `GLOSSARY.md`: T9 (Documentation-only ticket).
- `.proj.specs/OPEN-QUESTIONS.md`: T13 (OQ-9, OQ-10).

No other file changes outside this ticket file and the epic's review and report files.

## Acceptance criteria

Traced to `traceability.md`; judged against this ticket's latest recorded B.

- **AC1.** `docs/agents/workflow.md`: T1, T2, T15 match (rows K1–K15, A1–A8, L1–L9, V1–V3,
  C1–C3, Q1–Q9, S1–S6, T-rows); nothing else changes.
- **AC2.** `AGENTS.md`: T6, T14 match; nothing else changes.
- **AC3.** `docs/agents/issue-tracker.md`: T8 matches; `GLOSSARY.md`: T9 matches; nothing else
  changes in either.
- **AC4.** `.proj.specs/OPEN-QUESTIONS.md` ends with T13, numbered as the Drift definition says;
  nothing else changes.
- **AC5.** E1, on the GitHub file view of the pushed branch, recorded in Comments.
- **AC6.** X1–X5 against this ticket's B; X6, as the only ticket of the epic.
- **AC7.** The owner's approval of Z1 is recorded in Comments (below).

The acceptance checklist (T1's form) is written into this file at stage 5 and approved before any
other file changes.

## 給使用者（zh-TW）

這張票把 epic 0006 的 8 段目標文字，一次逐字落地到 workflow、`AGENTS.md`、tracker 設定、glossary 和 open questions。

做完之後：
- agent 從票的 frontmatter 就能判斷是純文件票還是 code ticket；
- 純文件票照一份你核准的檢查清單執行；
- code ticket 照「一列一個測試、每一輪 commit、事先寫好 mutation、紀錄附上 diff」的循環執行；
- 逐字段落在 stage 6 改用記錄下來的比對 script 檢查。

這張票本身就是第一張照這些規則執行的純文件票。正文以英文為準。

## Comments

### 2026-11-09 — Stage 4 breakdown approval (Z1)

Question put to the repository owner: "核准這份拆票嗎？", covering the one-ticket breakdown above,
the kind `docs_only: true` and `verbatim: true` with the eight regions listed under Deliverable, and
the self-application of Ruling R6 (Z1): this ticket runs under T1's checklist, T2's verbatim review
and T8's keys before those texts land. The proposal was shown in the conversation; this file did
not exist yet.

The owner answered: "核准，一張票".

### 2026-12-12 — Base B, drift check and checks at B

B: `71a9bab85f2fafbf67c019395a299c5225903302`

B is `origin/main` after PR #15 (`specs/0006-docs-only-ticket-process`) merged, fetched on
2026-12-12. Branch `tickets/T-0009/docs-only-ticket-process` was created from it, with no upstream
set. B0 (`traceability.md`) is `32a51620afcdffce920459ab662d7f42173b7217`.

**Drift (X5).** Output of `drift.sh` (source in the checklist Comment), run at B:

```text
B 71a9bab85f2fafbf67c019395a299c5225903302; B0 32a51620afcdffce920459ab662d7f42173b7217
  docs/agents/workflow.md  B 6a45617dd02976f26751379e3890ef4b977184c3  B0 6a45617dd02976f26751379e3890ef4b977184c3  equal
  AGENTS.md  B c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  B0 c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  equal
  docs/agents/issue-tracker.md  B 5e2c709675d1bad8a374602b2fa0f15ed0b05363  B0 5e2c709675d1bad8a374602b2fa0f15ed0b05363  equal
  GLOSSARY.md  B 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  B0 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  equal
  .proj.specs/OPEN-QUESTIONS.md  B 2d34a63c100aece7617544bb9c6e28c2cf02c177  B0 2d34a63c100aece7617544bb9c6e28c2cf02c177  equal
RESULT: no drift
```

Every target file is the same blob at B and B0, so no region drifted. The highest OQ number at B is
8, so T13's OQ-9 and OQ-10 need no renumbering.

**The three checks at B (Q8).** Output of `checks.sh` at B, before any change:

```text
HEAD 71a9bab85f2fafbf67c019395a299c5225903302; Python 3.13.11
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
Ran 346 tests in 10.191s

OK
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 0; check_style_skills 0
git status --short: []
RESULT: PASS
```

The interpreter is pinned to Python 3.13.11
(`/Users/phoenix/.uv.python.global/.venv/bin/python3.13`), the one `python3` runs in the owner's
interactive shell. Under Homebrew's Python 3.14.3, which a plain `sh` finds first on `PATH`, two
tests already fail at B: `test_i1_deep_nesting` (`test_verify_project.py`) and
`test_deeply_nested_baseline_is_a_baseline_line` (`test_check_style_skills.py`). Both expect
100,000-deep JSON nesting to fail to parse, and Python 3.14's `json` parses it. This ticket does
not change those tests; the finding is reported to the owner with the checklist.
