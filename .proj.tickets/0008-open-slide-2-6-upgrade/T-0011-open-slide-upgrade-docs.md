---
id: T-0011
title: Write the open-slide upgrade rules and ADR-0010
epic: 0008-open-slide-2-6-upgrade
status: todo
blocked_by: [T-0010]
docs_only: true
verbatim: true
---

## Context

T-0010 lands open-slide 2.6.0 with the agent panel and the in-app update switched off. This ticket
writes down why both settings exist, the rule that open-slide is upgraded only through an epic, the
restart rule, and the re-check every later upgrade epic runs, where agents read them, and records
the decisions in ADR-0010. Spec `.proj.specs/0008-open-slide-2-6-upgrade/spec.en.md` (revision 4)
gives every text in full in `traceability.md` (T3–T5, with T4 as amended by the stage-4 ruling).

This is a documentation-only ticket: every region it lands is prose in `AGENTS.md`, an ADR and
`docs/README.md`. It is blocked by T-0010 so that the text describes settings already on `main`.
It follows its approved acceptance checklist (workflow stage 5); the R3 override does not apply to
it.

## Deliverable

Lands T3, T4 and T5. All three are verbatim regions:

- `AGENTS.md`: from the `### Updating open-slide` heading to the end of the file, replacing B0's
  `### Updating open-slide skills` section (T3).
- `docs/adr/0010-open-slide-upgrade-switches.md`: the whole file, T4 with `{ADR_DATE}` replaced by
  the date of the commit that adds the file (T4).
- `docs/README.md`: the one line T5 adds, directly after the line for the highest-numbered ADR
  below 0010 (T5).

No other file changes outside this ticket file and the epic's review and report files.

## Acceptance criteria

Traced to `traceability.md`; judged against B0 `a43482af0b264121b645748d6fb948f7b171605a` as M28
and M33 state, and against this ticket's latest recorded B for scope.

- **AC8.** `AGENTS.md` matches T3 for the replaced region and nothing else in it changes (M28);
  `docs/adr/0010-open-slide-upgrade-switches.md` equals T4 with `{ADR_DATE}` equal to
  `git log --diff-filter=A --format=%cs -- <file>`, and `docs/README.md` gains T5's line only
  (M33).
- **AC2 (M8).** `python3 scripts/verify-project.py` passes and the `scripts/` unit tests pass on
  this ticket's final HEAD.
- **AC9 (M34).** Every path in `git diff --name-only <B0> HEAD` is an allowed path.

The acceptance checklist is written into this file at stage 5 and approved before any other file
changes. Each verbatim region is compared with its target text by a script whose source and full
output go in this ticket.

## 給使用者（zh-TW）

這張票把 spec 逐字給出的三段文字落地：

- `AGENTS.md` 的「Updating open-slide」段落（T3）：只透過 epic 升級 open-slide、兩個開關存在的理由、dev server 怎麼啟動和重啟、不要用 open-slide 桌面 app，以及之後每次升級都要跑的開關檢查。
- ADR-0010（T4，已套用 stage 4 修改）：記錄兩項決定、被否決的方案、後果和驗證 harness。
- `docs/README.md` 的 ADR-0010 索引行（T5）。

這張票要等 T-0010 落地才開始，讓文件描述的是已經生效的設定。它是純文件票，照你核准的 checklist 執行，逐字段落用 script 比對。正文以英文為準。

## Comments

### 2026-12-12 — Stage 4 breakdown approval

Question put to the repository owner through the question tool: "Epic 0008 要怎麼拆票？", with
option A, one code ticket carrying T1–T5 (recommended), and option B, T-0010 as a code ticket for
T1, T2, the lockfile and the managed skills plus this ticket (`docs_only: true`, `verbatim: true`,
T3–T5, blocked by T-0010), which needs the spec and T4 amended. The owner answered: "B：兩張票".

The parent then showed the spec amendments E1–E4 and the two-ticket table: T-0010; and this ticket,
`docs_only: true` and `verbatim: true` with the three regions listed under Deliverable, blocked by
T-0010, carrying M28 and M33, plus M8 and M34 on its own final HEAD (AC8; AC2's M8 and AC9's M34).
The question was: "E1–E4 的修改文字（含不重新審查），和上面這兩張票的拆法，要照這樣核准嗎？" The
owner answered: "核准".

The ruling and amendments are recorded in `traceability.md`, "Stage-4 ruling (2026-12-12)".
