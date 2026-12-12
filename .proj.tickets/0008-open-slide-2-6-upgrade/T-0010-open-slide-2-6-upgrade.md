---
id: T-0010
title: Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off
epic: 0008-open-slide-2-6-upgrade
status: todo
blocked_by: []
---

## Context

The repository runs `@open-slide/core` 2.2.0. Version 2.6.0 brings the error panel, export fixes
and the new Themes gallery, but also an agent panel that can change any file from the dev UI and a
one-click update that can cross a major version, both outside the review either delivery track
requires. Spec `.proj.specs/0008-open-slide-2-6-upgrade/spec.en.md` (revision 4) and its
`traceability.md` define the change; this ticket lands the upgrade and both switches and verifies
them. The documentation (T3–T5) lands in T-0011, after this ticket ("Stage-4 ruling").

This is a code ticket: it changes build configuration (`package.json`, the lockfile,
`open-slide.config.ts`). The red step and the coverage report table are overridden for it (owner
ruling R3, spec Testing Decisions); every approval rule of hard rule 2 and workflow stage 5 still
applies. The test plan table lists matrix rows with their surface, harness and expected result, is
approved by the repository owner before the first check runs, and a table of measured results
replaces the coverage report table.

## Deliverable

`pnpm dev` on this branch runs open-slide 2.6.0 with the agent panel disabled and the in-app update
refused, every deck and the theme still render, and the public build still serves only the public
deck.

- `open-slide.config.ts` equals T1; `package.json` changes as T2 says; the lockfile is produced by
  `pnpm add @open-slide/core@2.6.0`. All three land in one commit (M35), before the first `pnpm dev`
  on 2.6.0; any running dev server is restarted afterwards.
- `pnpm sync:skills` rewrites the five managed skills under `.agents/skills/<name>/` as 2.6.0 ships
  them.
- No other file changes outside this ticket file and `.proj.specs/0008-open-slide-2-6-upgrade/`.

The definitions this ticket runs under (scratch copy and its groups, cwd guard, control run, switch
gate, HTTP and browser harnesses, console error, renders, walk a deck, public build) are in
`traceability.md` and are used as written there.

## Acceptance criteria

Traced to `traceability.md`; B0 is `a43482af0b264121b645748d6fb948f7b171605a`.

- **AC1.** `package.json` matches T2 and nothing else in it changes; the lockfile resolves
  `@open-slide/core` 2.6.0 and the other direct dependencies as at B0; `pnpm-workspace.yaml` is
  unchanged; in the switch copy `pnpm install --frozen-lockfile` succeeds without an ignored-builds
  warning on pnpm 11 and Node 22.13 or a later 22.x; T1, T2 and the lockfile change share one commit
  (M1–M4, M3b, M35). A warning or a failure at M4 stops the ticket for the repository owner.
- **AC2.** On the committed HEAD, `pnpm exec open-slide sync:skills --dry-run` reports the five
  managed skills unchanged; they remain symlinked; the LICENSE check passes with
  `THIRD_PARTY_NOTICES.md` unchanged (a missing or different LICENSE stops the ticket for the
  repository owner); the verifier and the `scripts/` unit tests pass on this ticket's final HEAD
  (M5–M8).
- **AC3.** `open-slide.config.ts` equals T1; `/__agent/status` answers `enabled: false` and
  `providers: []`; the two requests of M11 answer 404; on page 1 of `getting-started` the agent
  panel contains the disabled notice and no Connect button, provider card or text input (M9–M12).
- **AC4.** `scripts.dev` matches T2; in the switch copy `/__update-check` answers `latest: null`
  between two valid control runs, and `POST /__update-package` answers 409 with the copy unchanged;
  with `OSD_BASE=/x/` set, the dev server still serves at `/` (M13–M16, M18).
- **AC5.** `pnpm build` succeeds; in the base copy the root-relative `src` and `href` attributes of
  `dist/index.html` start with `/x/` when `OSD_BASE=/x/` and do not when it is unset (M19–M20).
- **AC6.** Behind the switch gate, in the dev server: the home page lists the three decks; walking
  each deck, every page renders; the theme gallery and every page of `fhsh-isiphs-universal`'s
  viewer render; present mode on `ctf-competition-practice` reaches its last step and leaves; Export
  as PDF builds one print frame per page on each deck. In the scaffold copy, a deck from
  `pnpm new:deck` renders, shows the error panel when broken, and renders again when fixed and
  reloaded (M21–M24, M30, M32, M36).
- **AC7.** In the public copy's public build, `slides/` holds only `ctf-competition-practice` after
  the filter; the home page, that deck and its embed render; the embeds of the two private decks
  show neither private deck title; `dist/` holds the public deck title and neither private one;
  `/themes` renders as M31 records (M25–M27, M31).
- **AC9.** `git diff <B0> HEAD -- slides/` and `git status --porcelain -- slides/` after the checks
  print nothing; every path in `git diff --name-only <B0> HEAD` is an allowed path; no scratch copy
  remains (M29, M34, M37).

AC8 belongs to T-0011. The test plan table (rows from the matrix above, with surface, harness and
expected result) is written into this file at stage 5 and approved before any other file changes.

## 給使用者（zh-TW）

這張票把 `@open-slide/core` 從 2.2.0 升到 2.6.0（lockfile 鎖在 2.6.0），同步五個 managed skills，並打開兩個開關：

- `open-slide.config.ts` 設 `agent: { enabled: false }`，dev UI 的 agent panel 不能連線，也不能送訊息。
- `dev` script 設 `OPEN_SLIDE_MANAGED_CORE=1`，dev UI 不再檢查新版本，也不能一鍵更新。

`open-slide.config.ts`、`package.json`、lockfile 三者放在同一個 commit。驗證分三類：

- HTTP 與 CLI 檢查，在拋棄式 worktree 裡跑。
- 瀏覽器檢查，等開關確認生效後才跑，範圍包括三份 deck、theme、簡報模式、PDF 匯出和錯誤面板。
- 公開站 build，確認只會出現公開 deck。

這張票沒有 red step，也沒有 coverage report table（R3），但 test plan table 仍要你明確核准後才開始。`AGENTS.md` 段落、ADR-0010 和索引行在 T-0011。正文以英文為準。

## Comments

### 2026-12-12 — Stage 4 breakdown approval

Question put to the repository owner through the question tool: "Epic 0008 要怎麼拆票？", with
option A, one code ticket carrying T1–T5 (recommended), and option B, this code ticket for T1, T2,
the lockfile and the managed skills plus T-0011 (`docs_only: true`, `verbatim: true`, T3–T5, blocked
by this ticket), which needs the spec and T4 amended. The owner answered: "B：兩張票".

The parent then showed the spec amendments E1–E4 and the two-ticket table: this ticket, a code
ticket with no keys, blocked by nothing, carrying M1–M27, M29–M32 and M34–M37 (AC1–AC7, AC9); and
T-0011. The question was: "E1–E4 的修改文字（含不重新審查），和上面這兩張票的拆法，要照這樣核准嗎？"
The owner answered: "核准".

The ruling and amendments are recorded in `traceability.md`, "Stage-4 ruling (2026-12-12)".
