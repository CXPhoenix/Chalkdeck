---
id: T-0010
title: Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off
epic: 0008-open-slide-2-6-upgrade
status: processing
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

### 2026-12-13 — B

B = `fde3940bc6fd734a6a914df9e072c6788bb272c4` (`origin/main` after PR #18). The branch
`tickets/T-0010/open-slide-2-6-upgrade` starts there. B0 stays
`a43482af0b264121b645748d6fb948f7b171605a`; every file this ticket touches is identical at B0 and B
(`git diff --stat a43482a fde3940` lists only `.proj.specs/0008-…` and `.proj.tickets/0008-…`).

### 2026-12-13 — Test plan table

Under R3 there is no red step and no mutation column: each row is one check, run once in the order
below, and its result goes into the measured-results table that replaces the coverage report table.
Definitions (scratch copy, cwd guard, control run, switch gate, HTTP and browser harnesses, console
error, renders, walk a deck, public build) are `traceability.md`'s, used as written.

**Toolchain for every `node`/`pnpm` command:** Node 22.22.3 and pnpm 11.14.0, by putting
`<node22>/bin` first on `PATH` (`<node22>` is the local nvm install of v22.22.3; the default shell
Node is 24.x, which M4 does not allow). Browser harness: the `agent-browser` CLI (Chromium), a fresh
profile per origin, 1440×900, English set through the language switcher on each origin first.
`<tmp>` is a fresh directory outside the repository per scratch group; local paths are written as
placeholders here.

**Work before the checks (the approved change, not rows):**

1. W1 — In the working checkout, with no `pnpm dev` running: `pnpm add @open-slide/core@2.6.0`
   (range set to `^2.6.0` if it writes another); set `scripts.dev` per T2; write
   `open-slide.config.ts` as T1. One commit with all three files (M35). The install output is kept
   for M4's comparison.
2. W2 — `pnpm sync:skills`; commit the rewritten managed skills (if any) in their own commit.

**Rows:**

| # | Matrix | Surface · harness | Where | Check | Expected | AC |
|---|---|---|---|---|---|---|
| 1 | M1 | file | working checkout, HEAD | `node -p "require('./package.json').dependencies['@open-slide/core']"` | `^2.6.0` | AC1 |
| 2 | M13 | file | HEAD | `node -p "require('./package.json').scripts.dev"` | `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev` | AC4 |
| 3 | M2 | file | B0 vs HEAD | script: parse `package.json` at B0 and HEAD, drop `scripts.dev` and `dependencies['@open-slide/core']`, compare; also compare raw bytes with only those two values substituted | equal in both comparisons | AC1 |
| 4 | M3 | file | B0 vs HEAD | script: read `importers: '.':` in `pnpm-lock.yaml` at B0 and HEAD; for `@open-slide/core`, `react`, `react-dom`, `@types/react`, `@types/react-dom`, take `version:` up to the first `(` | core `2.6.0`; the other four equal B0 | AC1 |
| 5 | M3b | Git | B0 vs HEAD | `git diff --exit-code <B0> HEAD -- pnpm-workspace.yaml` | exit 0, no output | AC1 |
| 6 | M35 | Git | HEAD | `git show --stat --format=%H $(git log --reverse --format=%H <B0>..HEAD -- package.json \| head -1)` | lists `package.json`, `pnpm-lock.yaml`, `open-slide.config.ts` | AC1 |
| 7 | M9 | file | HEAD | script: extract T1's fenced block from `traceability.md`, compare bytes with `open-slide.config.ts` (LF, one final newline) | identical | AC3 |
| 8 | M6 | file | HEAD | for each of the five managed skills: `test -L .claude/skills/<n> && readlink .claude/skills/<n>` | each a symlink to `../../.agents/skills/<n>` | AC2 |
| 9 | M7 | file | working checkout after W1 | `head -1 node_modules/@open-slide/core/LICENSE`; `grep -F 'Copyright (c) 2026 Yiwei Ho' …/LICENSE`; `git diff --exit-code <B0> HEAD -- THIRD_PARTY_NOTICES.md` | `MIT License`; one match; exit 0. Missing or different LICENSE: stop and ask the owner | AC2 |
| 10 | M10 | HTTP · curl | working checkout, dev server | `curl -sS -i 'http://localhost:<port>/__agent/status'` | `200`; JSON `enabled: false`, `providers: []` | AC3 |
| 11 | M18 | HTTP · curl | working checkout, dev server started with `OSD_BASE=/x/` in the calling shell only, then stopped | `curl -sS -i 'http://localhost:<port>/'` | `200` at `/` | AC4 |
| 12 | M4 | CLI | **switch copy** (created now) | `cd <tmp> && pnpm install --frozen-lockfile`; also `node -v`, `pnpm -v` | exit 0; no "Ignored build scripts" warning; output recorded. Warning or failure: stop and ask the owner | AC1 |
| 13 | M5 | CLI | switch copy | `cd <tmp> && pnpm exec open-slide sync:skills --dry-run` | five managed skills reported unchanged | AC2 |
| 14 | M11 | HTTP · curl | switch copy, `pnpm dev` | `GET /__agent/sessions`; `POST /__agent/install` with `{"provider":"claude"}` | each `404`, body `{"error":"agent panel disabled"}` | AC3 |
| 15 | M15 (1) | HTTP · curl | switch copy, control run (guarded `env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev`) | `GET /__update-check` | `latest` is a version string (valid run) | AC4 |
| 16 | M14 | HTTP · curl | switch copy, `pnpm dev` | `GET /__update-check` | `200`; `latest: null`, `outdated: false` | AC4 |
| 17 | M16 | HTTP · curl + Git | switch copy, `pnpm dev` | `POST /__update-package`; then `cd <tmp> && git status --porcelain` | `409`; status prints nothing | AC4 |
| 18 | M15 (2) | HTTP · curl | switch copy, control run | as row 15 | valid. If row 15 or 18 is invalid, AC4 is not judged and the ticket cannot close. Copy removed afterwards | AC4 |
| 19 | M19 | CLI + file | **base copy** | `cd <tmp> && OSD_BASE=/x/ pnpm build`, then script over `dist/index.html`; then `pnpm build` with `OSD_BASE` unset, same script | every `src`/`href` starting with `/` starts with `/x/`; then none starts with `/x/`. Copy removed | AC5 |
| 20 | M20 | CLI | working checkout | `pnpm build` | exit 0 | AC5 |
| — | switch gate | — | — | rows 10, 14, 15, 16, 17, 18 passed | otherwise rows 21–26 do not run | — |
| 21 | M36 | browser | working checkout, dev server | `/` | renders; lists the three decks | AC6 |
| 22 | M21 | browser | working checkout | walk `ctf-competition-practice`, `fhsh-isiphs-demo`, `getting-started` | every page renders; page count of each recorded | AC6 |
| 23 | M22 | browser | working checkout | `/themes`, then `fhsh-isiphs-universal`, walk its viewer | gallery lists the theme with ≥1 swatch; every demo page renders | AC6 |
| 24 | M23 | browser | working checkout | present mode on `ctf-competition-practice`; right arrow until it stops advancing; Escape | no `[data-osd-step="pending"]` on the last slide; leaves; no console error | AC6 |
| 25 | M30 | browser | working checkout | per deck: replace `window.print` as M30 states, then Export as PDF from the command menu | stored frame count equals row 22's page count, for each deck | AC6 |
| 26 | M12 | browser | working checkout | `getting-started` page 1, agent toolbar button | panel holds `The agent panel is disabled in open-slide.config.ts.`; no `Connect` button, provider card or text input; panel closed afterwards | AC3 |
| 27 | M24 | CLI + browser | **scaffold copy** | `cd <tmp> && pnpm new:deck m24-check`; `pnpm dev`; open its page 1 | renders | AC6 |
| 28 | M32 | browser | scaffold copy | insert `const broken = ;` as the first line after the imports, save; remove it, save, reload | `[data-osd-slide-error]` appears; after reload the page renders. Copy removed | AC6 |
| 29 | M27 | CLI | **public copy** after the public build (filter under `bash -eo pipefail` with the guard, `OSD_BASE=/ pnpm build`, `cp dist/index.html dist/404.html`) | `ls -d slides/*/`; `grep -rF -l '<title>' dist/` for the public title, then each private title | only `slides/ctf-competition-practice/`; public title ≥1 file; each private title nothing. Public title not found: method invalid, AC7 not judged | AC7 |
| 30 | M25 | browser | public copy, `pnpm preview` | `/`, `/s/ctf-competition-practice`, `/s/ctf-competition-practice/embed` | all render; right arrow advances the embed | AC7 |
| 31 | M26 | browser | public copy | `/s/fhsh-isiphs-demo/embed`, `/s/getting-started/embed`, 10 s after load | page text holds neither private title | AC7 |
| 32 | M31 | browser | public copy | `/themes`, `/themes/fhsh-isiphs-universal` | both render; no private title; the path `slides/fhsh-isiphs-demo/index.tsx` shown is accepted (S3). Copy removed | AC7 |
| 33 | M29 | Git | working checkout after all checks | `git diff <B0> HEAD -- slides/`; `git status --porcelain -- slides/` | both print nothing | AC9 |
| 34 | M37 | Git | after the last group | `git worktree list` | no scratch copy | AC9 |
| 35 | M34 | Git | final HEAD | `git diff --name-only <B0> HEAD` | every path is an allowed path | AC9 |
| 36 | M8 | CLI | final HEAD | `python3 scripts/verify-project.py`; `python3 -m unittest discover -s scripts -p 'test_*.py'` | PASS; all tests pass | AC2 |

**Stop rules.** Any row whose result differs from Expected stops the ticket and goes to the
repository owner before anything else runs; rows 9, 12 and 29 name their own stop. If the agent
switch fails (rows 10, 14 or 26), the upgrade does not land until the owner decides. A scripted
check's source and full output go into the record.

### 2026-12-13 — Test plan table approval

The table above, as committed in `ab099ea`, was put to the repository owner in the conversation with
the question "要照這份 test plan table 核准 T-0010 嗎？". The owner answered: "核准".

Only the heading of the table's Comment changed after approval (the word "draft" removed); no row
changed.

### 2026-12-13 — Row change: console error excludes the next-themes message

Row 21 (M36), first run at HEAD `0792117`: the home page listed the three decks
(`/s/ctf-competition-practice`, `/s/fhsh-isiphs-demo`, `/s/getting-started`), with 0 error elements,
0 page errors and 0 failed requests, but one console error, `Encountered a script tag while
rendering React component. …`, so the row failed under the console-error rule and the ticket
stopped.

Question put to the repository owner: "要採用 A，把這一則 next-themes 的 console error
加進排除項目，然後重跑第 21 列並繼續嗎？", with options A (exclude that one message), B (judge it a
failure and stop) and C (compare 2.2.0's source first). The owner answered: "採用 A".

The ruling, its evidence and the amended console-error definition are in `traceability.md`,
"Ruling during T-0010 (2026-12-13)". It changes how rows 21–28 judge a console error: a console
message of level `error` whose text starts with `Encountered a script tag while rendering React
component` is excluded; every other console error still counts. Row 21 runs again from a fresh
navigation. No row's check or other Expected changes.
