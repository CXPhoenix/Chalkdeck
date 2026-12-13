---
id: T-0010
title: Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off
epic: 0008-open-slide-2-6-upgrade
status: done
blocked_by: []
---

## Context

The repository runs `@open-slide/core` 2.2.0. Version 2.6.0 brings the error panel, export fixes
and the new Themes gallery, but also an agent panel that can change any file from the dev UI and a
one-click update that can cross a major version, both outside the review either delivery track
requires. Spec `.proj.specs/0008-open-slide-2-6-upgrade/spec.en.md` (revision 6) and its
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

做完之後的補充（2026-12-13）：

- 瀏覽器檢查時，每次全新導覽最多排除一則 React 開發模式的 `<script>` 警告（來自 next-themes），第二則照樣算失敗。這是你核准的裁決。
- stage 6 審了三輪。依方案 A，修訂後的判定先寫成 test plan table 修訂 2（`e0b9c32`）並經你核准，driver v5（`279e393`）也經你核准；run 5 用 v5 一次跑完第 10–34 列，347 項全部通過，log 在 `.proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/`。
- 第 35–36 列（允許路徑、verifier 與測試）最後在只剩票檔會再變動的 commit 上跑。
- 第 3 輪後只修紀錄：票裡的投影片文字、講者資料與本機 worktree 清單已遮蔽；證據強度上剩下的缺口列成已知限制，由你逐項裁決。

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

### 2026-12-13 — Work done (W1, W2)

- W1 `478dd65`: `pnpm add @open-slide/core@2.6.0` on Node 22.22.3 / pnpm 11.14.0 wrote `^2.6.0`
  itself; exit 0, no "Ignored build scripts" warning. `scripts.dev` set per T2; `open-slide.config.ts`
  written from T1's fenced block in `traceability.md`. One commit with the three files.
- W2 `0792117`: `pnpm sync:skills` reported `create-theme (updated)` and the other four unchanged.
  The update is upstream's: the theme demo's "2–3 pages" limit becomes one page per layout,
  matching 2.6.0's Themes gallery. `.claude/skills/` symlinks untouched.
- No dev server was running before W1 (`pgrep -fl open-slide` printed nothing).

### 2026-12-13 — Measured results (replaces the coverage report table, R3)

All rows ran on HEAD `0792117` (rows 1–20) or `4fd2130` (rows 21–36; `4fd2130` changes only this
ticket and `traceability.md` after `0792117`). Toolchain: Node 22.22.3, pnpm 11.14.0, agent-browser
0.29.1 (Chromium 150, headless), 1440×900, fresh profile per origin, English set through the
language switcher on each origin first. Scratch copies lived outside the repository; every command
in them ran as one invocation starting `cd <tmp> &&`, with the `git rev-parse --show-toplevel` guard
before the control runs and the filter script.

| # | Matrix | Measured | Result |
|---|---|---|---|
| 1 | M1 | `^2.6.0` | pass |
| 2 | M13 | `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev` | pass |
| 3 | M2 | JSON equal after dropping the two keys: True; raw equal after substituting the two values: True | pass |
| 4 | M3 | core 2.2.0 → 2.6.0; react, react-dom, @types/react, @types/react-dom 19.3.0 at B0 and HEAD | pass |
| 5 | M3b | exit 0, no output | pass |
| 6 | M35 | first commit touching `package.json` is `478dd65`: `open-slide.config.ts`, `package.json`, `pnpm-lock.yaml` | pass |
| 7 | M9 | byte-identical to T1; LF; one final newline | pass |
| 8 | M6 | five symlinks to `../../.agents/skills/<n>` | pass |
| 9 | M7 | `MIT License`; copyright line found once; notices diff exit 0 | pass |
| 10 | M10 | `200`, `{"enabled":false,"packageManager":"","providers":[]}` | pass |
| 11 | M18 | dev server with `OSD_BASE=/x/` exported: `GET /` → `200` (`/x/` also answered 200, not judged) | pass |
| 12 | M4 | switch copy: Node v22.22.3, pnpm 11.14.0, `pnpm install --frozen-lockfile` exit 0, no ignored-builds warning (0 matches) | pass |
| 13 | M5 | `0 added, 0 updated, 5 unchanged` | pass |
| 14 | M11 | both `404`, `{"error":"agent panel disabled"}` | pass |
| 15 | M15 (1) | control run: `{"current":"2.6.0","latest":"2.6.0","outdated":false}` — valid | pass |
| 16 | M14 | `200`, `{"current":"2.6.0","latest":null,"outdated":false}` | pass |
| 17 | M16 | `409`, `{"error":"open-slide is updated by the app that runs it."}`; `git status --porcelain` empty | pass |
| 18 | M15 (2) | control run: `latest":"2.6.0"` — valid; switch copy removed | pass |
| 19 | M19 | base copy: `/x/` build → 4 root-relative attributes, all `/x/…`; unset → 4, none `/x/`; copy removed | pass |
| 20 | M20 | `pnpm build` exit 0 (Vite's >500 kB chunk notice only) | pass |
| — | switch gate | rows 10, 14–18 passed before row 21 | met |
| 21 | M36 | first run failed on the next-themes console message (Comment above); rerun under the amended rule: decks `/s/ctf-competition-practice`, `/s/fhsh-isiphs-demo`, `/s/getting-started`; 0 error elements, 0 console errors (1 excluded), 0 failed requests | pass |
| 22 | M21 | pages 1→N in order, 0 error elements on every page, no console error: ctf-competition-practice **110**, fhsh-isiphs-demo **8**, getting-started **13** | pass |
| 23 | M22 | gallery lists the theme with 6 palette swatches outside its preview; viewer pages 01/03→03/03, 0 error elements; no console error | pass |
| 24 | M23 | Present entered fullscreen; 142 right-arrow presses to `110 / 110 … Last slide`, `data-osd-step="pending"` count 0; Escape left fullscreen; no console error | pass |
| 25 | M30 | stored frame counts 110 / 8 / 13, equal to row 22; no console error | pass |
| 26 | M12 | panel text holds `The agent panel is disabled in open-slide.config.ts.`; buttons inside: only `Close agent panel`; 0 text inputs; no provider names; closed afterwards (button 0×0, toolbar `aria-pressed=false`) | pass |
| 27 | M24 | scaffold copy: `pnpm new:deck m24-check` created the deck; page 1/5 renders (`M24 Check`); no console error | pass |
| 28 | M32 | `const broken = ;` → one `[data-osd-slide-error]` ("This slide doesn't compile…"); restored byte-identical, reloaded: page 1/5 renders, no console error; copy removed | pass |
| 29 | M27 | public copy: filter kept 1 (`kept=1`), excluded the two private decks; `ls` → `slides/ctf-competition-practice/`; public title in `dist/assets/ctf-competition-practice-*.js`; each private title: no file (exit 1) | pass |
| 30 | M25 | `/`, `/s/ctf-competition-practice` and its embed render with no console error; embed `01 / 110` → `02 / 110` on right arrow | pass |
| 31 | M26 | both private embeds after 10 s: `Slide not found: <id>`; neither private title | pass |
| 32 | M31 | `/themes` and `/themes/fhsh-isiphs-universal` render, no console error, no private title; the theme page shows `slides/fhsh-isiphs-demo/index.tsx` (accepted, S3); copy removed | pass |
| 33 | M29 | `git diff <B0> HEAD -- slides/` and `git status --porcelain -- slides/` print nothing | pass |
| 34 | M37 | `git worktree list` shows none of the four scratch copies | pass |
| 35 | M34 | 13 paths, all allowed | pass |
| 36 | M8 | `verify-project.py` PASS, exit 0; `scripts/` unit tests: 346 run, OK | pass |

**Not measured.** Typechecking: the repository has `tsconfig.json` but no TypeScript compiler or
typecheck script, and none was added; `agent?: OpenSlideAgentConfig` with `enabled?: boolean` was
confirmed by reading 2.6.0's `dist/config-*.d.ts`. The real print dialog and PDF file (out of scope).

**Harness notes (no row changed).** Row 25's first attempt tried to click the command-menu button and
option by name; on deck pages the button is not exposed and the option was covered by the dialog
overlay, so `window.print` was never reached (stored count `null`, a harness failure, not a result).
The recorded run opens the command menu with ⌘K, types `Export as PDF`, and presses Enter. Row 22's
saved output omits the per-page lines that read `error-elements=0`; the summary line per deck states
the count of pages with error elements (none).

### 2026-12-13 — Evidence

Scripts and the first commands' outputs are kept below; local paths are replaced by `<tmp>` and
`~`. HTTP outputs are full `curl -sS -i` responses as quoted in the table; they are reproduced in
full here.

**Script** (`rows1_9.py`)

````python
# Rows 1-9 of T-0010's test plan. Run from the working checkout root with Node 22 on PATH.
import json, re, subprocess

B0 = "a43482af0b264121b645748d6fb948f7b171605a"


def sh(*a, check=True):
    r = subprocess.run(a, capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"{a} -> {r.returncode}\n{r.stderr}")
    return r


def show(rev, path):
    return sh("git", "show", f"{rev}:{path}").stdout


print("row 1 (M1):", sh("node", "-p", "require('./package.json').dependencies['@open-slide/core']").stdout.strip())
print("row 2 (M13):", sh("node", "-p", "require('./package.json').scripts.dev").stdout.strip())

old_raw, new_raw = show(B0, "package.json"), show("HEAD", "package.json")
old, new = json.loads(old_raw), json.loads(new_raw)
for d in (old, new):
    d["scripts"].pop("dev"); d["dependencies"].pop("@open-slide/core")
subst = old_raw.replace('"dev": "open-slide dev"', '"dev": "OPEN_SLIDE_MANAGED_CORE=1 open-slide dev"', 1) \
               .replace('"@open-slide/core": "^2.2.0"', '"@open-slide/core": "^2.6.0"', 1)
print("row 3 (M2): json-equal-after-drop =", old == new, "; raw-equal-after-substitution =", subst == new_raw)


def importers(text):
    block = text.split("\nimporters:\n", 1)[1].split("\n\npackages:", 1)[0]
    block = block.split("\n  .:\n", 1)[1]
    out = {}
    for m in re.finditer(r"\n      '?([@\w/.-]+)'?:\n        specifier: (\S+)\n        version: (\S+)", "\n" + block):
        out[m.group(1)] = m.group(3).split("(", 1)[0]
    return out


names = ["@open-slide/core", "react", "react-dom", "@types/react", "@types/react-dom"]
a, b = importers(show(B0, "pnpm-lock.yaml")), importers(show("HEAD", "pnpm-lock.yaml"))
for n in names:
    print(f"row 4 (M3): {n}: B0={a.get(n)} HEAD={b.get(n)}")

r = sh("git", "diff", "--exit-code", B0, "HEAD", "--", "pnpm-workspace.yaml", check=False)
print("row 5 (M3b): exit", r.returncode, "output", repr(r.stdout))

first = sh("git", "log", "--reverse", "--format=%H", f"{B0}..HEAD", "--", "package.json").stdout.split()[0]
print("row 6 (M35):", sh("git", "show", "--stat", "--format=%H %s", first).stdout.strip())

tr = open(".proj.specs/0008-open-slide-2-6-upgrade/traceability.md", encoding="utf-8").read()
t1 = tr.split("### T1 — `open-slide.config.ts`", 1)[1].split("```ts\n", 1)[1].split("\n```\n", 1)[0] + "\n"
cfg = open("open-slide.config.ts", "rb").read()
print("row 7 (M9): identical =", cfg == t1.encode("utf-8"), "; CRLF =", b"\r" in cfg, "; ends with one LF =", cfg.endswith(b"\n") and not cfg.endswith(b"\n\n"))

for n in ["apply-comments", "create-slide", "create-theme", "current-slide", "slide-authoring"]:
    r = sh("sh", "-c", f"test -L .claude/skills/{n} && readlink .claude/skills/{n}", check=False)
    print(f"row 8 (M6): {n}: exit {r.returncode} -> {r.stdout.strip()}")

lic = open("node_modules/@open-slide/core/LICENSE", encoding="utf-8").read()
print("row 9 (M7): line1 =", repr(lic.splitlines()[0]), "; copyright matches =", lic.count("Copyright (c) 2026 Yiwei Ho"))
r = sh("git", "diff", "--exit-code", B0, "HEAD", "--", "THIRD_PARTY_NOTICES.md", check=False)
print("row 9 (M7): notices diff exit", r.returncode, "output", repr(r.stdout))
````

**Script** (`row19.py`)

````python
# Row 19 (M19): root-relative src/href attributes of dist/index.html. Arg: expected prefix mode "x" or "unset".
import re, sys
html = open("dist/index.html", encoding="utf-8").read()
vals = re.findall(r'\b(?:src|href)\s*=\s*"([^"]*)"', html) + re.findall(r"\b(?:src|href)\s*=\s*'([^']*)'", html)
rooted = [v for v in vals if v.startswith("/")]
print("root-relative attributes:", rooted)
if sys.argv[1] == "x":
    ok = bool(rooted) and all(v.startswith("/x/") for v in rooted)
else:
    ok = bool(rooted) and not any(v.startswith("/x/") for v in rooted)
print("PASS" if ok else "FAIL")
````

**Script** (`ab.py`)

````python
# Browser-harness helper for T-0010 (agent-browser 0.29.1, Chromium).
# Usage: python3 ab.py reset            -> clear console, page errors, network log
#        python3 ab.py judge [label]    -> print the "renders" / console-error verdict since the last reset
# Console error (traceability): console messages of type error, uncaught page exceptions, and requests
# that failed or answered >= 400, except requests to exactly /__agent/sessions answering 404, and (ruling A)
# console errors whose text starts with the next-themes script message.
import json, os, subprocess, sys
from urllib.parse import urlsplit

AB = os.environ["AB"]


def ab(*a):
    r = subprocess.run([AB, *a], capture_output=True, text=True)
    return r.stdout


def j(*a):
    out = ab(*a, "--json")
    return json.loads(out)["data"]


cmd = sys.argv[1]
if cmd == "reset":
    ab("console", "--clear"); ab("errors", "--clear"); ab("network", "requests", "--clear")
    print("reset")
    sys.exit(0)

label = sys.argv[2] if len(sys.argv) > 2 else ""
NT = "Encountered a script tag while rendering React component"  # ruling A, 2026-12-13
allmsgs = [m for m in j("console")["messages"] if m.get("type") == "error"]
msgs = [m for m in allmsgs if not m.get("text", "").startswith(NT)]
nt_excluded = len(allmsgs) - len(msgs)
errs = j("errors")["errors"]
bad, excluded = [], 0
for q in j("network", "requests")["requests"]:
    st = q.get("status")
    path = urlsplit(q["url"]).path
    if st is not None and st < 400:
        continue
    if st == 404 and path == "/__agent/sessions":
        excluded += 1
        continue
    bad.append((q["method"], q["url"], st))
alerts = ab("eval", "document.querySelectorAll('[data-osd-slide-error], [role=\"alert\"]').length").strip()
print(f"[{label}] url={ab('get', 'url').strip()} error-elements={alerts} console-errors={len(msgs)} "
      f"page-errors={len(errs)} failed-requests={len(bad)} excluded-agent-sessions-404={excluded} excluded-next-themes={nt_excluded}")
for m in msgs: print("  console:", m.get("text", "")[:300])
for e in errs: print("  pageerror:", json.dumps(e)[:300])
for b in bad: print("  request:", b)
ok = alerts == "0" and not msgs and not errs and not bad
print(f"[{label}] {'RENDERS/NO-CONSOLE-ERROR' if ok else 'FAIL'}")
````

**Script** (`walk.py`)

````python
# Walk a deck (traceability "Walk a deck"): editor view, page 1, ArrowRight until the last page.
# Usage: python3 walk.py <deck-id>. Prints each page shown, the error-element count on it, and the verdict.
import os, re, subprocess, sys, time

AB = os.environ["AB"]
SP = os.path.dirname(os.path.abspath(__file__))


def ab(*a):
    return subprocess.run([AB, *a], capture_output=True, text=True).stdout.strip()


def page():
    t = ab("eval", "(()=>{const b=[...document.querySelectorAll('button')].map(x=>x.innerText.trim()).find(s=>/^Notes\\s+page \\d+\\/\\d+$/.test(s));return b||'none'})()")
    m = re.search(r"(\d+)/(\d+)", t)
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def errs():
    return ab("eval", "document.querySelectorAll('[data-osd-slide-error], [role=\"alert\"]').length")


deck = sys.argv[1]
subprocess.run(["python3", "-I", f"{SP}/ab.py", "reset"], capture_output=True)
ab("open", f"http://localhost:5173/s/{deck}")
ab("wait", "--load", "networkidle")
time.sleep(1.5)
ab("eval", "document.activeElement && document.activeElement.blur(), 1")
seen, bad = [], []
cur, total = page()
print(f"{deck}: start page {cur}/{total}")
for _ in range(400):
    e = errs()
    seen.append(cur)
    print(f"  page {cur}/{total} error-elements={e}")
    if e != "0":
        bad.append(cur)
    if cur == total:
        break
    ab("press", "ArrowRight")
    time.sleep(0.6)
    nxt, total = page()
    if nxt == cur:
        print("  did not advance; stopping")
        break
    cur = nxt
print(f"{deck}: pages displayed={len(seen)} distinct={len(set(seen))} sequential={seen == list(range(1, len(seen) + 1))} pages-with-error-elements={bad}")
print(subprocess.run(["python3", "-I", f"{SP}/ab.py", "judge", f"walk-{deck}"], capture_output=True, text=True).stdout)
````

**Script** (`present.py`)

````python
# Row 24 (M23): present mode on ctf-competition-practice. Enter, ArrowRight until the state stops
# changing (URL, pending-step count, visible slide text), check no [data-osd-step="pending"], Escape.
import os, subprocess, time

AB = os.environ["AB"]
SP = os.path.dirname(os.path.abspath(__file__))


def ab(*a):
    return subprocess.run([AB, *a], capture_output=True, text=True).stdout.strip()


STATE = ("JSON.stringify({u:location.href,fs:!!document.fullscreenElement,"
         "pending:document.querySelectorAll('[data-osd-step=\"pending\"]').length,"
         "steps:document.querySelectorAll('[data-osd-step]').length,"
         "t:document.body.innerText.replace(/\\s+/g,' ').slice(0,160)})")

subprocess.run(["python3", "-I", f"{SP}/ab.py", "reset"], capture_output=True)
ab("open", "http://localhost:5173/s/ctf-competition-practice")
ab("wait", "--load", "networkidle"); time.sleep(1.5)
print("before:", ab("get", "url"))
ab("find", "role", "button", "click", "--name", "Present", "--exact")
time.sleep(2)
print("entered:", ab("eval", STATE)[:300])
prev, same, presses = None, 0, 0
while presses < 2000:
    s = ab("eval", STATE)
    if s == prev:
        same += 1
        if same >= 3:
            break
    else:
        same = 0
    prev = s
    ab("press", "ArrowRight"); presses += 1
    time.sleep(0.25)
print(f"presses={presses}; final state:", prev[:400])
ab("press", "Escape"); time.sleep(1.5)
print("after Escape:", ab("eval", STATE)[:300])
print(subprocess.run(["python3", "-I", f"{SP}/ab.py", "judge", "row24-present"], capture_output=True, text=True).stdout)
````

**Script** (`pdf.py`)

````python
# Row 25 (M30): Export as PDF from the command menu, with window.print replaced beforehand by a
# function that stores the print-frame count and dispatches afterprint. Usage: python3 pdf.py <deck> <pages>
# The command menu is opened with Meta+k, filtered by typing "Export as PDF", and the option run with Enter.
import os, subprocess, sys, time

AB = os.environ["AB"]
SP = os.path.dirname(os.path.abspath(__file__))
deck, pages = sys.argv[1], int(sys.argv[2])


def ab(*a):
    return subprocess.run([AB, *a], capture_output=True, text=True).stdout.strip()


HOOK = ("window.__m30=null;window.print=function(){window.__m30=document.querySelectorAll("
        "'#os-print-root .os-print-frame').length;window.dispatchEvent(new Event('afterprint'));};'hooked'")
subprocess.run(["python3", "-I", f"{SP}/ab.py", "reset"], capture_output=True)
ab("open", f"http://localhost:5173/s/{deck}")
ab("wait", "--load", "networkidle"); time.sleep(1.5)
print("hook:", ab("eval", HOOK))
ab("eval", "document.activeElement && document.activeElement.blur(), 1")
ab("press", "Meta+k"); time.sleep(0.8)
ab("keyboard", "type", "Export as PDF"); time.sleep(0.5)
print("menu:", [l.strip() for l in ab("snapshot", "-i", "-c").splitlines() if "option" in l or "combobox" in l][:3])
ab("press", "Enter")
val = "null"
for _ in range(240):
    time.sleep(0.5)
    val = ab("eval", "String(window.__m30)").strip('"')
    if val != "null":
        break
print(f"{deck}: stored frame count={val}, page count from row 22={pages}, equal={val == str(pages)}")
print(subprocess.run(["python3", "-I", f"{SP}/ab.py", "judge", f"row25-{deck}"], capture_output=True, text=True).stdout)
````

**Script** (`filter.sh`)

````bash
LIST=deploy/public-decks.txt
allow=$(grep -vE '^[[:space:]]*#|^[[:space:]]*$' "$LIST" 2>/dev/null | tr -d '\r' | sed 's/[[:space:]]//g' || true)
kept=0
for d in slides/*/; do
  [ -d "$d" ] || continue
  id=$(basename "$d")
  if printf '%s\n' "$allow" | grep -qx "$id"; then
    echo "publish : $id"; kept=$((kept+1))
  else
    echo "exclude : $id"; rm -rf "$d"
  fi
done
echo "kept=$kept" >> "$GITHUB_OUTPUT"
echo "→ $kept deck(s) will be published"
````

**Output** (`rows1_9.out`)

````
row 1 (M1): ^2.6.0
row 2 (M13): OPEN_SLIDE_MANAGED_CORE=1 open-slide dev
row 3 (M2): json-equal-after-drop = True ; raw-equal-after-substitution = True
row 4 (M3): @open-slide/core: B0=2.2.0 HEAD=2.6.0
row 4 (M3): react: B0=19.3.0 HEAD=19.3.0
row 4 (M3): react-dom: B0=19.3.0 HEAD=19.3.0
row 4 (M3): @types/react: B0=19.3.0 HEAD=19.3.0
row 4 (M3): @types/react-dom: B0=19.3.0 HEAD=19.3.0
row 5 (M3b): exit 0 output ''
row 6 (M35): 478dd65db5937df0fd01acacdd522d8315bf3ff5 🏗️ build: 升級 @open-slide/core 至 2.6.0，關閉 agent panel 與 app 內更新

 open-slide.config.ts |    5 +
 package.json         |    4 +-
 pnpm-lock.yaml       | 2625 ++++----------------------------------------------
 3 files changed, 196 insertions(+), 2438 deletions(-)
row 7 (M9): identical = True ; CRLF = False ; ends with one LF = True
row 8 (M6): apply-comments: exit 0 -> ../../.agents/skills/apply-comments
row 8 (M6): create-slide: exit 0 -> ../../.agents/skills/create-slide
row 8 (M6): create-theme: exit 0 -> ../../.agents/skills/create-theme
row 8 (M6): current-slide: exit 0 -> ../../.agents/skills/current-slide
row 8 (M6): slide-authoring: exit 0 -> ../../.agents/skills/slide-authoring
row 9 (M7): line1 = 'MIT License' ; copyright matches = 1
row 9 (M7): notices diff exit 0 output ''
````

**Output** (`row10.out`)

````
HTTP/1.1 200 OK
Vary: Origin
cache-control: no-store
content-type: application/json
Date: Sat, 12 Dec 2026 16:08:57 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 52

{"enabled":false,"packageManager":"","providers":[]}
````

**Output** (`row11.out`)

````
HTTP/1.1 200 OK
Vary: Origin
Content-Type: text/html
Cache-Control: no-cache
Etag: W/"684-c3ofMfw5Jh8dbccsK8lVYp1N8ww"
Date: Sat, 12 Dec 2026 16:09:09 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 1668

<!doctype html>
<html lang="en">
````

**Output** (`row12.out`)

````
v22.22.3
11.14.0
✓ Lockfile passes supply-chain policies (verified 1m ago)
Lockfile is up to date, resolution step is skipped
Packages: +122
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

dependencies:
+ @open-slide/core 2.6.0
+ react 19.3.0
+ react-dom 19.3.0

devDependencies:
+ @types/react 19.3.0
+ @types/react-dom 19.3.0

Done in 1.3s using pnpm v11.14.0
exit 0
````

**Output** (`row13.out`)

````
Dry run — no files written:
  = apply-comments (unchanged)
  = create-slide (unchanged)
  = create-theme (unchanged)
  = current-slide (unchanged)
  = slide-authoring (unchanged)

0 added, 0 updated, 5 unchanged.
````

**Output** (`row14.out`)

````
HTTP/1.1 404 Not Found
Vary: Origin
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:30 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 32

{"error":"agent panel disabled"}
----
HTTP/1.1 404 Not Found
Vary: Origin
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:30 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 32

{"error":"agent panel disabled"}
````

**Output** (`row15.out`)

````
HTTP/1.1 200 OK
Vary: Origin
cache-control: no-store
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:39 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 53

{"current":"2.6.0","latest":"2.6.0","outdated":false}
````

**Output** (`row16.out`)

````
HTTP/1.1 200 OK
Vary: Origin
cache-control: no-store
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:46 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 50

{"current":"2.6.0","latest":null,"outdated":false}
````

**Output** (`row17.out`)

````
HTTP/1.1 409 Conflict
Vary: Origin
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:46 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 58

{"error":"open-slide is updated by the app that runs it."}
---- git status
(end)
````

**Output** (`row18.out`)

````
HTTP/1.1 200 OK
Vary: Origin
cache-control: no-store
content-type: application/json
Date: Sat, 12 Dec 2026 16:09:54 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 53

{"current":"2.6.0","latest":"2.6.0","outdated":false}
````

**Output** (`row19.out`)

````
build /x/ exit 0
root-relative attributes: ['/x/assets/favicon-CiLACtJO.ico', '/x/assets/favicon-29jEF2vw.svg', '/x/assets/index-DAMldUjb.js', '/x/assets/index-CcAiwsTq.css']
PASS
build unset exit 0
root-relative attributes: ['/assets/favicon-CiLACtJO.ico', '/assets/favicon-29jEF2vw.svg', '/assets/index-C2cOJFk1.js', '/assets/index-D-DcAwdy.css']
PASS
````

**Output** (`row20.out`)

````
row 20 exit 0
````

**Output** (`row21.out`)

````
[row21-home] url=http://localhost:5173/ error-elements=0 console-errors=1 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0
  console: Encountered a script tag while rendering React component. Scripts inside React components are never executed when rendering on the client. Consider using template tag instead (https://developer.mozilla.org/en-US/docs/Web/HTML/Element/template).
[row21-home] FAIL
deck links:
"[\"/s/ctf-competition-practice\",\"/s/fhsh-isiphs-demo\",\"/s/getting-started\"]"
````

**Output** (`row21b.out`)

````
[row21-home] url=http://localhost:5173/ error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=1
[row21-home] RENDERS/NO-CONSOLE-ERROR
deck links:
"[\"/s/ctf-competition-practice\",\"/s/fhsh-isiphs-demo\",\"/s/getting-started\"]"
````

**Output** (`row22.out`)

````
ctf-competition-practice: start page 1/110
ctf-competition-practice: pages displayed=110 distinct=110 sequential=True pages-with-error-elements=[]
[walk-ctf-competition-practice] url=http://localhost:5173/s/ctf-competition-practice?p=110 error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[walk-ctf-competition-practice] RENDERS/NO-CONSOLE-ERROR

fhsh-isiphs-demo: start page 1/8
fhsh-isiphs-demo: pages displayed=8 distinct=8 sequential=True pages-with-error-elements=[]
[walk-fhsh-isiphs-demo] url=http://localhost:5173/s/fhsh-isiphs-demo?p=8 error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[walk-fhsh-isiphs-demo] RENDERS/NO-CONSOLE-ERROR

getting-started: start page 1/13
getting-started: pages displayed=13 distinct=13 sequential=True pages-with-error-elements=[]
[walk-getting-started] url=http://localhost:5173/s/getting-started?p=13 error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[walk-getting-started] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row23.out`)

````
[row23-gallery] url=http://localhost:5173/themes error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=1
[row23-gallery] RENDERS/NO-CONSOLE-ERROR
step 1: "01/03 err=0 h=FHSH AiSP × ISIP.hs Universal Theme"
step 2: "02/03 err=0 h=內容版型 Default（藍 · 等級 1） 字體 edukai 楷體 · Noto Sans TC"
step 3: "03/03 err=0 h=章節分隔 Section ISIP.hs · 等級 2（橘框）"
step 4: "03/03 err=0 h=章節分隔 Section ISIP.hs · 等級 2（橘框）"
[row23-viewer] url=http://localhost:5173/themes/fhsh-isiphs-universal error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=1
[row23-viewer] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row24.out`)

````
before: http://localhost:5173/s/ctf-competition-practice
entered: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice\",\"fs\":true,\"pending\":0,\"steps\":0,\"t\":<redacted>}"
presses=142; final state: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice?p=110\",\"fs\":true,\"pending\":0,\"steps\":0,\"t\":<redacted>}"
after Escape: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice?p=110\",\"fs\":false,\"pending\":0,\"steps\":6,\"t\":<redacted>}"
[row24-present] url=http://localhost:5173/s/ctf-competition-practice?p=110 error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row24-present] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row25.out`)

````
hook: "hooked"
menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
ctf-competition-practice: stored frame count=110, page count from row 22=110, equal=True
[row25-ctf-competition-practice] url=http://localhost:5173/s/ctf-competition-practice error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row25-ctf-competition-practice] RENDERS/NO-CONSOLE-ERROR

hook: "hooked"
menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
fhsh-isiphs-demo: stored frame count=8, page count from row 22=8, equal=True
[row25-fhsh-isiphs-demo] url=http://localhost:5173/s/fhsh-isiphs-demo error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row25-fhsh-isiphs-demo] RENDERS/NO-CONSOLE-ERROR

hook: "hooked"
menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
getting-started: stored frame count=13, page count from row 22=13, equal=True
[row25-getting-started] url=http://localhost:5173/s/getting-started error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row25-getting-started] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row26.out`)

````
"{\"text\":\"Agent\\nAGENT\\nConnect an agent\\n\\nDrive your coding agent from here instead of a terminal. Agents installed on this machine connect automatically and reuse their sign-in.\\n\\nThe agent panel is disabled in open-slide.config.ts.\",\"notice\":true,\"connectButtons\":0,\"buttons\":[\"Close agent panel\"],\"textInputs\":0,\"providerNames\":[]}"
✓ Done
panel open after close: true
[row26-agent-panel] url=http://localhost:5173/s/getting-started error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row26-agent-panel] RENDERS/NO-CONSOLE-ERROR
close buttons visible: "0x0@0"
toolbar: "false/null/null"
0
````

**Output** (`row27.out`)

````
page: "Notes
page 1/5"
slide headings: "M24 Check | 副標題"
[row27-m24] url=http://localhost:5173/s/m24-check error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row27-m24] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row28.out`)

````
import edukaiWoff2 from '@assets/fhsh-isiphs/fonts/edukai-fixed.woff2';
const broken = ;

broken: [data-osd-slide-error] count=1
error text: "This slide doesn't compile Showing the last working version until the error is fixed. Details Copy fix prompt"
restored
after reload: "Notes
page 1/5" headings: "M24 Check | 副標題"
[row28-after-fix] url=http://localhost:5173/s/m24-check error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=2 excluded-next-themes=1
[row28-after-fix] RENDERS/NO-CONSOLE-ERROR
?? slides/m24-check/
````

**Output** (`row29.out`)

````
publish : ctf-competition-practice
exclude : fhsh-isiphs-demo
exclude : getting-started
→ 1 deck(s) will be published
filter exit 0
kept=1
build exit 0
404 copied
--- row 29 (M27)
slides/ctf-competition-practice/
grep '資安競賽實務 — ISIP.hs 種子師資研習':
dist/assets/ctf-competition-practice-wA319dHE.js
  (exit 0)
grep 'FHSH AiSP × ISIP.hs — 範例 deck':
  (exit 1)
grep 'Getting started with open-slide':
  (exit 1)
````

**Output** (`row30.out`)

````
/ headings: "open-slide | open-slide | Slides"
[row30/] url=http://localhost:4173/ error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=0
[row30/] RENDERS/NO-CONSOLE-ERROR
/s/ctf-competition-practice headings: "資安競賽實務 — ISIP.hs 種子師資研習 | 資安競賽實務 | 從攻擊走向防禦攻擊"
[row30/s/ctf-competition-practice] url=http://localhost:4173/s/ctf-competition-practice error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=0
[row30/s/ctf-competition-practice] RENDERS/NO-CONSOLE-ERROR
before: "{\"u\":\"http://localhost:4173/s/ctf-competition-practice/embed\",\"t\":<redacted>}"
after ArrowRight: "{\"u\":\"http://localhost:4173/s/ctf-competition-practice/embed\",\"t\":<redacted>}"
[row30-embed] url=http://localhost:4173/s/ctf-competition-practice/embed error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=0
[row30-embed] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row31.out`)

````
fhsh-isiphs-demo: url=http://localhost:4173/s/fhsh-isiphs-demo/embed text="Slide not found: fhsh-isiphs-demo" 
  contains FHSH AiSP × ISIP.hs — 範例 deck: 0
  contains Getting started with open-slide: 0
getting-started: url=http://localhost:4173/s/getting-started/embed text="Slide not found: getting-started" 
  contains FHSH AiSP × ISIP.hs — 範例 deck: 0
  contains Getting started with open-slide: 0
````

**Output** (`row32.out`)

````
/themes: headings="open-slide | open-slide | Themes | FHSH AiSP × ISIP.hs"
  contains FHSH AiSP × ISIP.hs — 範例 deck: 0
  contains Getting started with open-slide: 0
  contains slides/fhsh-isiphs-demo/index.tsx: 0
[row32/themes] url=http://localhost:4173/themes error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=0
[row32/themes] RENDERS/NO-CONSOLE-ERROR
/themes/fhsh-isiphs-universal: headings="open-slide | open-slide | FHSH AiSP × ISIP.hs Universal | FHSH AiSP × ISIP.hs"
  contains FHSH AiSP × ISIP.hs — 範例 deck: 0
  contains Getting started with open-slide: 0
  contains slides/fhsh-isiphs-demo/index.tsx: 1
[row32/themes/fhsh-isiphs-universal] url=http://localhost:4173/themes/fhsh-isiphs-universal error-elements=0 console-errors=0 page-errors=0 failed-requests=0 excluded-agent-sessions-404=0 excluded-next-themes=0
[row32/themes/fhsh-isiphs-universal] RENDERS/NO-CONSOLE-ERROR
````

**Output** (`row33_36.out`)

````
HEAD 4fd21309fe04285a0ee8cd765c0eb13606c179ed
--- row 33 (M29)
diff exit 0
status done
--- row 34 (M37)
0
[redacted 2026-12-13 (stage-6 round-3 ruling A): 1 `git worktree list` lines naming other local worktrees and branches; none was a T-0010 scratch copy]
<tmp> 521d7d0 [tickets/T-0002/vendor-style-skills] prunable
[redacted 2026-12-13 (stage-6 round-3 ruling A): 10 `git worktree list` lines naming other local worktrees and branches; none was a T-0010 scratch copy]
--- row 35 (M34)
allowed .agents/skills/create-theme/SKILL.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/grill.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
allowed .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
allowed .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
allowed .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
allowed open-slide.config.ts
allowed package.json
allowed pnpm-lock.yaml
all allowed: True
--- row 36 (M8)
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
verify exit 
Ran 346 tests in 9.882s

OK
verify-project exit 0
````

### 2026-12-13 — Stage 6 findings and the remediation ruling

Stage 6 ran `/code-review` on B `fde3940` … HEAD `e1ff969` with two independent `harness-reviewer`
passes (Standards, Spec). Neither found a defect in the change itself (T1, T2, the lockfile, M35,
allowed paths and the vendored skill were confirmed). Both found the evidence in this ticket
weaker than the definitions require, and two places where the parent did not follow the stop rules:

- Row 25's first attempt returned `null`, not the Expected count; the parent classed it as a harness
  failure and re-ran with another trigger instead of stopping.
- Row 26's probe printed `panel open after close: true`; the parent judged the panel closed from
  other signals (button 0×0, `aria-pressed=false`) instead of stopping.

The parent put a five-point plan to the repository owner: (1) narrow the next-themes exclusion to at
most one message per fresh navigation, recorded as a row change; (2) re-run rows 21–32 with one
recorded driver that sets viewport, language and a fresh profile per origin, runs the scaffold copy
on another port, and records the driver's source, the servers' startup output, install output and
full HTTP bodies; (3) strengthen rows 22, 24 and 26 — every walked page positively shows slide
content, present mode records each press's step state so stepped pages are seen going from
`pending` to `revealed`, and the agent panel's closing is judged by visibility and the
accessibility tree — with no Expected changed; (4) correct the wording and scope findings and bump
the traceability revision; (5) run M8 and M34 last on a committed HEAD, with a later commit that
changes only this ticket file counting as that HEAD. The question was: "要照這 5 點補救方案進行嗎？"
The owner answered: "照方案進行".

The narrowed definition and the final-HEAD rule are in `traceability.md` (revision 5), "Ruling during
T-0010", in the commit that adds this Comment. Rows 10 and 11 are re-run too, to record their full
bodies and startup output; rows 12–20 stand.

**Corrections to earlier records in this ticket** (the earlier text is kept as written):

- The B record's parenthesis should read: the files T1 and T2 replace or edit (`open-slide.config.ts`,
  `package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`) are identical at B0 and B; the
  `git diff --stat a43482a fde3940` list holds only epic 0008's spec and ticket files.
- The row-change Comment said the first ruling changed how rows 21–28 judge a console error; the
  definition it amended is global, so rows 30–32 used it as well (each excluded 0 messages there).
- The Evidence preface said HTTP outputs were reproduced in full; row 11's body was cut to two lines.
  The re-run below records full bodies.
- Rows 1–9 ran as one Python script equivalent to the approved commands (row 6 printed `%H %s`
  instead of `%H`; row 9 counted the copyright line in Python instead of `grep -F`); outcomes do not
  depend on the difference.

### 2026-12-13 — Re-run with the recorded driver (rows 10–11, 21–34)

One driver (`driver.py`, source below) re-ran rows 10–11 and 21–34 on HEAD `ea61cf2`, which
changes only spec and ticket files after `0792117`. It starts and stops every server itself, reads
each port from the startup output, sets 1440×900 and English through the language switcher in a
fresh, empty profile per origin (dev `:5173`, scaffold copy `:5180`, preview `:4173`), runs every
scratch-copy command with that copy as its working directory (the driver's form of `cd <tmp> &&`),
runs the cwd guard before the filter, and stops at the first check that differs from Expected.

**Run history.**

1. Run 1 stopped in row 10 on a driver defect, not a check result: the HTTP body was split on
   `\r\n\r\n` after `text=True` had turned CRLF into LF, so the body did not parse. The response was
   `200`, `{"enabled":false,"packageManager":"","providers":[]}`. The exception was not the driver's
   stop type, so the dev server it had started was left running; the parent stopped those two
   processes (it had started them) and fixed both the split and the cleanup.
2. Run 2 passed rows 10, 11 and 21–23 and stopped in row 24 on the strengthened step check. The
   failure was in the check, not in open-slide: samples taken 0.25 s after a press caught page
   transitions, where the page indicator still showed the old page while the DOM held both pages'
   steps (press 12: `6 / 110`, pending 5, revealed 6 = page 6's six revealed plus page 7's five
   pending). Stepped pages themselves showed each press revealing one step (page 6: pending 6→0,
   revealed 0→6). The parent stopped and asked the repository owner: "要照這個方式修正第 24 列的判定，
   然後重跑 driver 嗎？", proposing to record a state only after two consecutive equal samples, to
   count a reveal only when the page is unchanged and revealed rises while pending falls, and to
   require at least one reveal and pending 0 on every stepped page before the next page; M23's
   Expected unchanged; the driver re-runs from row 21. The owner answered: "修正後重跑". Run 2's row 24
   lines are kept below.
3. Run 3, with that fix, passed every check: 186 PASS, 0 FAIL, in 310 s.

**Measured results of run 3** (these replace the earlier results of the same rows; rows 1–9 and
12–20 stand as recorded):

| # | Matrix | Measured (run 3) | Result |
|---|---|---|---|
| 10 | M10 | dev server started with `OPEN_SLIDE_MANAGED_CORE` and `OSD_BASE` unset in the caller; port 5173 from startup output; `200`, `{"enabled":false,"packageManager":"","providers":[]}` | pass |
| 11 | M18 | dev server started with `OSD_BASE=/x/` in the caller only; `GET /` → `200`, full 1668-byte body recorded; `GET /x/` also recorded (200), not judged | pass |
| 21 | M36 | home links exactly the three decks; renders; console errors 0 (next-themes seen 1, excluded 1) | pass |
| 22 | M21 | every page walked in order with slide content shown and 0 error elements: ctf-competition-practice 110, fhsh-isiphs-demo 8, getting-started 13 (131 page checks + 3 order checks + 3 judges) | pass |
| 23 | M22 | gallery card listed with 6 swatches outside the preview (colours recorded); viewer 01/03→03/03, each page with demo content; no console error | pass |
| 24 | M23 | fullscreen entered; 142 presses; 29 reveals (same page, revealed up, pending down); no stepped page left with pending steps; final `110 / 110`, Last slide, pending 0; Escape left fullscreen; no console error | pass |
| 25 | M30 | stored print-frame counts 110 / 8 / 13 equal to row 22; command menu showed `Export as PDF` selected before Enter; no console error | pass |
| 26 | M12 | panel holds the disabled notice; its only button is `Close agent panel`; 0 inputs; no provider names. After closing: close button 0×0 and not visible; neither `Connect an agent` nor `Close agent panel` in the accessibility tree | pass |
| 27 | M24 | scaffold copy installed (`--frozen-lockfile`, output recorded); `pnpm new:deck m24-check`; dev server on `:5180`; page 1/5 shows its slide; no console error | pass |
| 28 | M32 | `const broken = ;` inserted after the last import → one `[data-osd-slide-error]` ("This slide doesn't compile…"); file restored, SHA-256 identical before and after; reload: page 1/5 shows its slide, no console error | pass |
| 29 | M27 | public copy installed; guard ok; filter under `bash -eo pipefail` kept 1 (`kept=1`); `OSD_BASE=/ pnpm build` exit 0; `ls -d slides/*/` → only `slides/ctf-competition-practice/`; public title found in `dist/`; each private title: exit 1, no file | pass |
| 30 | M25 | preview `/`, `/s/ctf-competition-practice` (slide shown) and its embed render with no console error; embed `01 / 110` → `2 / 110` on the right-arrow key | pass |
| 31 | M26 | both private embeds read 10.0 s after load: `Slide not found: <id>`; neither private title | pass |
| 32 | M31 | `/themes` and `/themes/fhsh-isiphs-universal` render with no console error and no private title; the theme page shows `slides/fhsh-isiphs-demo/index.tsx` (S3) | pass |
| 33 | M29 | `git diff <B0> HEAD -- slides/` and `git status --porcelain -- slides/`: `(no output)` | pass |
| 34 | M37 | `git worktree list` holds no `t0010-` copy (the scratch copies are named `t0010-scaffold-copy` and `t0010-public-copy`; other sessions' worktrees are listed as `<other-tmp>/<name>`) | pass |

Next-themes exclusion across run 3: seen once in 13 observation windows and not at all in 5; never
twice, so no window relied on more than the one allowed exclusion.

Rows 35 (M34) and 36 (M8) run next, on the commit that adds this record; see the following Comment.

**Evidence added for earlier findings:** W1's `pnpm add` output and the base copy's install output
(row 19) are below.

**Driver source (`driver.py`, as run in run 3)**

````python
# T-0010 recorded driver: re-runs rows 10–11 and 21–34 of the approved test plan (stage-6 remediation).
# Usage: python3 -I driver.py <repo> <tmp>
#   <repo>  the working checkout of tickets/T-0010/open-slide-2-6-upgrade, committed and clean
#   <tmp>   an empty directory outside the repository, for scratch copies and browser profiles
# Environment: AB = agent-browser CLI, NODE22_BIN = bin directory of Node 22.x (with pnpm 11).
# Definitions (scratch copy, console error as narrowed in revision 5, renders, walk a deck, switch gate,
# public build) are traceability.md's. Any row whose result differs from Expected stops the driver.
import hashlib, json, os, re, signal, subprocess, sys, threading, time
from urllib.parse import urlsplit

REPO, TMP = os.path.realpath(sys.argv[1]), os.path.realpath(sys.argv[2])
AB, NODE22 = os.environ["AB"], os.environ["NODE22_BIN"]
HOME = os.path.expanduser("~")
B0 = "a43482af0b264121b645748d6fb948f7b171605a"
NT_PREFIX = "Encountered a script tag while rendering React component"
TITLES = {"public": "資安競賽實務 — ISIP.hs 種子師資研習",
          "fhsh-isiphs-demo": "FHSH AiSP × ISIP.hs — 範例 deck",
          "getting-started": "Getting started with open-slide"}
DECKS = ["ctf-competition-practice", "fhsh-isiphs-demo", "getting-started"]
SERVERS = []


def clean(s):
    s = s.replace(TMP, "<tmp>").replace(REPO, "<repo>")
    s = re.sub(r"<tmp>"']*/([^/\s\"']+)", r"<other-tmp>/\1", s)
    return s.replace(HOME, "~")


def out(*a):
    print(clean(" ".join(str(x) for x in a)), flush=True)


class Stop(Exception):
    pass


def expect(row, ok, what):
    out(f"[row {row}] {'PASS' if ok else 'FAIL'}: {what}")
    if not ok:
        raise Stop(f"row {row}: {what}")


def base_env(**extra):
    env = {k: v for k, v in os.environ.items() if k not in ("OPEN_SLIDE_MANAGED_CORE", "OSD_BASE")}
    env["PATH"] = NODE22 + os.pathsep + env["PATH"]
    env.update(extra)
    return env


def sh(cmd, cwd, env=None, check=True, show=True, label=None):
    """One invocation in `cwd` (the driver's form of `cd <dir> && cmd`)."""
    r = subprocess.run(cmd, cwd=cwd, env=env or base_env(), capture_output=True, text=True)
    if show:
        out(f"$ (cd {cwd}) {label or ' '.join(cmd)}  -> exit {r.returncode}")
        txt = (r.stdout + r.stderr).rstrip("\n")
        out(txt if txt else "(no output)")
    if check and r.returncode:
        raise Stop(f"command failed: {' '.join(cmd)}")
    return r


def guard(tmpdir):
    top = sh(["git", "rev-parse", "--show-toplevel"], tmpdir, show=False).stdout.strip()
    ok = os.path.realpath(top) == os.path.realpath(tmpdir)
    out(f"cwd guard: git rev-parse --show-toplevel = {top} -> {'ok' if ok else 'MISMATCH'}")
    if not ok:
        raise Stop("cwd guard failed")


class Server:
    def __init__(self, cmd, cwd, env, name):
        self.name, self.lines = name, []
        out(f"--- start {name}: (cd {cwd}) {' '.join(cmd)}; caller env OPEN_SLIDE_MANAGED_CORE="
            f"{env.get('OPEN_SLIDE_MANAGED_CORE', '<unset>')} OSD_BASE={env.get('OSD_BASE', '<unset>')}")
        self.p = subprocess.Popen(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                  text=True, start_new_session=True)
        threading.Thread(target=self._drain, daemon=True).start()
        SERVERS.append(self)
        self.port = None
        for _ in range(600):
            m = re.search(r"Local\s+http://localhost:(\d+)/", re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(self.lines)))
            if m:
                self.port = int(m.group(1))
                break
            time.sleep(0.1)
        time.sleep(0.5)
        out("startup output:\n" + re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(self.lines)).rstrip())
        if not self.port:
            raise Stop(f"{name}: no port in startup output")
        out(f"port read from startup output: {self.port}")

    def _drain(self):
        for line in self.p.stdout:
            self.lines.append(line.rstrip("\n"))

    def stop(self):
        if self.p.poll() is None:
            os.killpg(self.p.pid, signal.SIGINT)
            try:
                self.p.wait(10)
            except subprocess.TimeoutExpired:
                os.killpg(self.p.pid, signal.SIGKILL); self.p.wait()
        SERVERS.remove(self)
        out(f"--- stopped {self.name} (exit {self.p.returncode})")


def curl(port, path, method="GET", body=None):
    cmd = ["curl", "-sS", "-i"]
    if method != "GET":
        cmd += ["-X", method]
    if body is not None:
        cmd += ["-H", "Content-Type: application/json", "-d", body]
    cmd.append(f"http://localhost:{port}{path}")
    r = subprocess.run(cmd, capture_output=True, text=True)
    out(f"$ {' '.join(cmd)}  -> exit {r.returncode}")
    out(r.stdout.rstrip("\n") + (("\n" + r.stderr) if r.stderr else ""))
    status = int(r.stdout.split()[1]) if r.stdout.startswith("HTTP/") else None
    # text=True turns CRLF into LF, so the header/body separator is a blank line
    return status, r.stdout.split("\n\n", 1)[1] if "\n\n" in r.stdout else ""


class Browser:
    """One agent-browser session with a fresh profile for one origin."""

    def __init__(self, name, origin):
        self.env = dict(os.environ, AGENT_BROWSER_SESSION=name)
        self.origin = origin
        prof = os.path.join(TMP, f"profile-{name}")
        os.makedirs(prof)
        out(f"--- browser session {name}: fresh profile <tmp>/profile-{name} (empty), origin {origin}")
        self.ab("--profile", prof, "open", origin + "/")
        self.ab("set", "viewport", "1440", "900")
        self.ab("wait", "--load", "networkidle")
        self.ab("find", "role", "button", "click", "--name", "Change language"); time.sleep(0.5)
        self.ab("find", "role", "menuitemradio", "click", "--name", "English"); time.sleep(0.5)
        out(f"viewport={self.ev('window.innerWidth + \"x\" + window.innerHeight')} "
            f"html lang={self.ev('document.documentElement.lang')}")

    def ab(self, *a):
        return subprocess.run([AB, *a], env=self.env, capture_output=True, text=True).stdout.strip()

    def ev(self, js):
        v = self.ab("eval", js)
        try:
            return json.loads(v)
        except Exception:
            return v

    def j(self, *a):
        return json.loads(self.ab(*a, "--json"))["data"]

    def nav(self, path, settle=1.5):
        self.ab("console", "--clear"); self.ab("errors", "--clear"); self.ab("network", "requests", "--clear")
        self.ab("open", self.origin + path)
        self.ab("wait", "--load", "networkidle")
        time.sleep(settle)
        self.ev("document.activeElement && document.activeElement.blur(), 1")

    def judge(self, row, label):
        """Renders (error elements) + console error since the last nav(), as narrowed in revision 5."""
        msgs = [m for m in self.j("console")["messages"] if m.get("type") == "error"]
        nt = [m for m in msgs if m.get("text", "").startswith(NT_PREFIX)]
        counted = [m for m in msgs if not m.get("text", "").startswith(NT_PREFIX)] + nt[1:]
        errs = self.j("errors")["errors"]
        bad, excl = [], 0
        for q in self.j("network", "requests")["requests"]:
            st, u = q.get("status"), urlsplit(q["url"])
            if st is not None and st < 400:
                continue
            if st == 404 and u.path == "/__agent/sessions" and not u.query:
                excl += 1
                continue
            bad.append((q["method"], q["url"], st))
        elems = self.ev("document.querySelectorAll('[data-osd-slide-error], [role=\"alert\"]').length")
        out(f"[{label}] url={self.ab('get', 'url')} error-elements={elems} console-errors={len(counted)} "
            f"(next-themes seen {len(nt)}, excluded {min(len(nt), 1)}) page-errors={len(errs)} "
            f"failed-requests={len(bad)} excluded-/__agent/sessions-404={excl}")
        for m in counted:
            out("  console error:", m.get("text", "")[:400])
        for e in errs:
            out("  page error:", json.dumps(e, ensure_ascii=False)[:400])
        for b in bad:
            out("  failed request:", b)
        expect(row, elems == 0 and not counted and not errs and not bad, f"{label}: renders, no console error")

    def close(self):
        self.ab("close")


SLIDE_JS = ("(()=>{const m=document.querySelector('main');if(!m)return {main:false};const r=m.getBoundingClientRect();"
            "return {main:true,w:Math.round(r.width),h:Math.round(r.height),text:m.innerText.replace(/\\s+/g,' ').trim().slice(0,60),"
            "media:m.querySelectorAll('img,svg,canvas,video').length}})()")
NOTES_JS = ("(()=>{const b=[...document.querySelectorAll('button')].map(x=>x.innerText.trim())"
            ".find(s=>/^Notes\\s+page \\d+\\/\\d+$/.test(s));return b||'none'})()")


def notes_page(b):
    m = re.search(r"(\d+)/(\d+)", str(b.ev(NOTES_JS)))
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def walk(b, row, deck):
    """Walk a deck: editor view, page 1, ArrowRight until the last page; each page must show slide content."""
    b.nav(f"/s/{deck}")
    cur, total = notes_page(b)
    seen = []
    for _ in range(500):
        s = b.ev(SLIDE_JS)
        e = b.ev("document.querySelectorAll('[data-osd-slide-error], [role=\"alert\"]').length")
        shows = s.get("main") and s["w"] > 0 and s["h"] > 0 and (len(s["text"]) > 0 or s["media"] > 0)
        out(f"  {deck} page {cur}/{total}: error-elements={e} slide={s.get('w')}x{s.get('h')} media={s.get('media')} text={s.get('text')!r}")
        expect(row, e == 0 and shows, f"{deck} page {cur} shows its slide with no error element")
        seen.append(cur)
        if cur == total:
            break
        b.ab("press", "ArrowRight"); time.sleep(0.5)
        nxt, total = notes_page(b)
        if nxt == cur:
            break
        cur = nxt
    expect(row, seen == list(range(1, total + 1)), f"{deck}: pages displayed in order 1..{total} ({len(seen)} pages)")
    b.judge(row, f"walk {deck}")
    return len(seen)


def main():
    t0 = time.time()
    out(f"T-0010 driver; repo HEAD {sh(['git', 'rev-parse', 'HEAD'], REPO, show=False).stdout.strip()}")
    sh(["git", "status", "--porcelain"], REPO)
    sh(["node", "-v"], REPO); sh(["pnpm", "-v"], REPO); out(f"agent-browser {subprocess.run([AB, '--version'], capture_output=True, text=True).stdout.strip()}")
    ok_procs = subprocess.run(["pgrep", "-fl", "open-slide"], capture_output=True, text=True).stdout.strip()
    out(f"pgrep -fl open-slide: {ok_procs or '(none)'}")
    if ok_procs:
        raise Stop("an open-slide process is already running")

    # Rows 10–11: working checkout, HTTP.
    s = Server(["pnpm", "dev"], REPO, base_env(), "dev (working checkout)")
    st, body = curl(s.port, "/__agent/status")
    j = json.loads(body)
    expect(10, st == 200 and j.get("enabled") is False and j.get("providers") == [], "M10 /__agent/status")
    s.stop()
    s = Server(["pnpm", "dev"], REPO, base_env(OSD_BASE="/x/"), "dev with OSD_BASE=/x/ (working checkout)")
    st, _ = curl(s.port, "/")
    expect(11, st == 200, "M18 GET / answers 200 with OSD_BASE=/x/ in the calling shell")
    curl(s.port, "/x/")
    out("(GET /x/ recorded for reference; M18 judges / only)")
    s.stop()

    # Rows 21–26: working checkout, browser, behind the switch gate (rows 10, 14–18 passed in this ticket).
    s = Server(["pnpm", "dev"], REPO, base_env(), "dev (working checkout, browser rows)")
    b = Browser("t0010-dev", f"http://localhost:{s.port}")
    b.nav("/")
    links = b.ev("JSON.stringify([...new Set([...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>/^\\/s\\/[^/]+$/.test(h)))].sort())")
    out("deck links:", links)
    expect(21, json.loads(links) == sorted(f"/s/{d}" for d in DECKS), "M36 home lists the three decks")
    b.judge(21, "home")
    pages = {d: walk(b, 22, d) for d in DECKS}
    out("page counts:", pages)

    b.nav("/themes")
    sw = b.ev("(()=>{const li=[...document.querySelectorAll('li')].find(l=>l.querySelector('[aria-label=\"Open theme FHSH AiSP × ISIP.hs Universal\"]'));"
              "if(!li)return {listed:false};const prev=li.querySelector('[style*=\"--osd-bg\"]');"
              "const s=[...li.querySelectorAll('span[style*=background]')].filter(x=>!(prev&&prev.contains(x)));"
              "return {listed:true,swatches:s.length,colors:s.map(x=>x.style.background)}})()")
    out("gallery card:", sw)
    expect(23, sw.get("listed") and sw.get("swatches", 0) >= 1, "M22 gallery lists the theme with >=1 palette swatch")
    b.judge(23, "themes gallery")
    b.nav("/themes/fhsh-isiphs-universal")
    VIEW = ("(()=>{const m=document.body.innerText.match(/\\b(\\d{2})\\/(\\d{2})\\b/);const pv=document.querySelector('[aria-label=\"Theme preview\"]');"
            "const r=pv?pv.getBoundingClientRect():{width:0,height:0};return {pos:m?m[0]:null,w:Math.round(r.width),h:Math.round(r.height),"
            "text:pv?pv.innerText.replace(/\\s+/g,' ').trim().slice(0,60):'',err:document.querySelectorAll('[data-osd-slide-error], [role=\"alert\"]').length}})()")
    vseen = []
    for _ in range(50):
        v = b.ev(VIEW); out("  viewer:", v)
        expect(23, v["err"] == 0 and v["w"] > 0 and v["text"], f"viewer page {v['pos']} shows its demo page")
        vseen.append(v["pos"])
        if v["pos"] and v["pos"].split("/")[0] == v["pos"].split("/")[1]:
            break
        b.ab("press", "ArrowRight"); time.sleep(0.8)
    n = int(vseen[-1].split("/")[1])
    expect(23, vseen == [f"{i:02d}/{n:02d}" for i in range(1, n + 1)], f"viewer walked 01..{n:02d}")
    b.judge(23, "theme viewer")

    # Row 24: present mode, recording every press's step state.
    b.nav("/s/ctf-competition-practice")
    STATE = ("(()=>{const t=document.body.innerText;const m=t.match(/(\\d+) \\/ (\\d+)/);return {fs:!!document.fullscreenElement,"
             "page:m?m[0]:null,revealed:document.querySelectorAll('[data-osd-step=\"revealed\"]').length,"
             "pending:document.querySelectorAll('[data-osd-step=\"pending\"]').length,last:/Last slide/.test(t)}})()")
    b.ab("find", "role", "button", "click", "--name", "Present", "--exact"); time.sleep(2)
    def stable():
        # sample until two consecutive samples agree, so a page transition is not recorded mid-way
        a = b.ev(STATE)
        for _ in range(30):
            time.sleep(0.3)
            c = b.ev(STATE)
            if c == a:
                return c
            a = c
        return a

    prev = stable()
    out("  entered:", prev)
    expect(24, prev["fs"], "present mode entered (fullscreen)")
    same, presses, reveals, unfinished, last_of_page = 0, 0, 0, [], {}
    while presses < 2000 and same < 3:
        b.ab("press", "ArrowRight"); presses += 1
        cur = stable()
        if cur == prev:
            same += 1
            continue
        same = 0
        if cur["page"] == prev["page"]:
            kind = "reveal" if cur["revealed"] > prev["revealed"] and cur["pending"] < prev["pending"] else "other"
            reveals += kind == "reveal"
        else:
            kind = "page"
            if prev["pending"] > 0:
                unfinished.append(prev)
        out(f"  press {presses}: {kind} -> {cur}")
        prev = cur
    out(f"  presses={presses}; reveals={reveals}; pages left with pending steps={unfinished}; final={prev}")
    expect(24, reveals > 0, "steps were revealed one press at a time (same page, revealed up, pending down)")
    expect(24, not unfinished, "every stepped page reached pending 0 before the next page")
    expect(24, prev["last"] and prev["pending"] == 0 and prev["page"].replace(" ", "") == "110/110",
           "last slide reached; no [data-osd-step=pending] on it")
    b.ab("press", "Escape"); time.sleep(1.5)
    after = b.ev(STATE); out("  after Escape:", after)
    expect(24, not after["fs"], "Escape leaves present mode")
    b.judge(24, "present mode")

    # Row 25: Export as PDF from the command menu (opened with Meta+k, filtered, run with Enter).
    HOOK = ("window.__frames=null;window.print=function(){window.__frames=document.querySelectorAll("
            "'#os-print-root .os-print-frame').length;window.dispatchEvent(new Event('afterprint'));};'hooked'")
    for d in DECKS:
        b.nav(f"/s/{d}")
        out(f"  {d}: {b.ev(HOOK)}")
        b.ab("press", "Meta+k"); time.sleep(0.8)
        b.ab("keyboard", "type", "Export as PDF"); time.sleep(0.5)
        menu = [l.strip() for l in b.ab("snapshot", "-i", "-c").splitlines() if "option" in l or "combobox" in l]
        out("  command menu:", menu[:3])
        b.ab("press", "Enter")
        val = None
        for _ in range(240):
            time.sleep(0.5)
            val = b.ev("window.__frames")
            if val is not None:
                break
        out(f"  {d}: stored print-frame count={val}; walked page count={pages[d]}")
        expect(25, val == pages[d], f"M30 {d} frames equal pages")
        b.judge(25, f"export pdf {d}")

    # Row 26: agent panel on getting-started page 1.
    b.nav("/s/getting-started")
    out("  page:", notes_page(b))
    expect(26, notes_page(b)[0] == 1, "on page 1")
    b.ab("find", "role", "button", "click", "--name", "Open the agent panel"); time.sleep(1.5)
    PANEL = ("(()=>{const c=[...document.querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Close agent panel');"
             "let p=c;while(p&&!(p.innerText||'').includes('Connect an agent'))p=p.parentElement;if(!p)return {found:false};"
             "const t=p.innerText;return {found:true,text:t,notice:t.includes('The agent panel is disabled in open-slide.config.ts.'),"
             "buttons:[...p.querySelectorAll('button')].map(x=>(x.getAttribute('aria-label')||x.innerText).trim()),"
             "inputs:p.querySelectorAll('input,textarea,[contenteditable=\"\"],[contenteditable=true],[role=textbox]').length,"
             "providers:['Claude Code','Codex'].filter(n=>t.includes(n))}})()")
    pnl = b.ev(PANEL); out("  panel:", pnl)
    expect(26, pnl.get("found") and pnl["notice"] and not any(x.lower() == "connect" for x in pnl["buttons"])
           and pnl["inputs"] == 0 and not pnl["providers"], "M12 notice present; no Connect, provider card or input")
    b.ab("find", "role", "button", "click", "--name", "Close agent panel"); time.sleep(1.5)
    VIS = ("(()=>{const c=[...document.querySelectorAll('button')].find(x=>x.getAttribute('aria-label')==='Close agent panel');"
           "if(!c)return {inDom:false};const r=c.getBoundingClientRect();const cs=getComputedStyle(c);"
           "return {inDom:true,w:r.width,h:r.height,visible:r.width>0&&r.height>0&&cs.visibility!=='hidden'&&c.offsetParent!==null}})()")
    vis = b.ev(VIS)
    tree = b.ab("snapshot", "-c")
    out("  after close:", vis, "| 'Connect an agent' in accessibility tree:", "Connect an agent" in tree,
        "| 'Close agent panel' in accessibility tree:", "Close agent panel" in tree)
    expect(26, not vis.get("visible") and "Connect an agent" not in tree and "Close agent panel" not in tree,
           "panel closed afterwards (close button not visible; panel absent from the accessibility tree)")
    b.judge(26, "agent panel")
    b.close(); s.stop()
    sh(["git", "status", "--porcelain"], REPO)

    # Rows 27–28: scaffold copy on another port.
    sc = os.path.join(TMP, "t0010-scaffold-copy")
    sh(["git", "worktree", "add", "--detach", sc, "HEAD"], REPO)
    sh(["pnpm", "install", "--frozen-lockfile"], sc)
    sh(["pnpm", "new:deck", "m24-check"], sc)
    s = Server(["pnpm", "dev", "--port", "5180"], sc, base_env(), "dev (scaffold copy)")
    b = Browser("t0010-scaffold", f"http://localhost:{s.port}")
    b.nav("/s/m24-check")
    pg, sl = notes_page(b), b.ev(SLIDE_JS); out("  m24-check:", pg, sl)
    expect(27, pg[0] == 1 and sl.get("main") and (sl["text"] or sl["media"]), "M24 page 1 shows its slide")
    b.judge(27, "m24-check page 1")
    f = os.path.join(sc, "slides/m24-check/index.tsx")
    orig = open(f, "rb").read(); h0 = hashlib.sha256(orig).hexdigest()
    lines = orig.decode().split("\n")
    last_import = max(i for i, l in enumerate(lines) if l.startswith("import "))
    lines.insert(last_import + 1, "const broken = ;")
    open(f, "w").write("\n".join(lines))
    out(f"  inserted 'const broken = ;' as line {last_import + 2} (after the last import, line {last_import + 1}); sha256 before {h0}")
    n = 0
    for _ in range(40):
        n = b.ev("document.querySelectorAll('[data-osd-slide-error]').length")
        if n:
            break
        time.sleep(0.5)
    out("  error panel:", n, b.ev("(document.querySelector('[data-osd-slide-error]')||{innerText:''}).innerText.replace(/\\s+/g,' ').slice(0,160)"))
    expect(28, n >= 1, "M32 [data-osd-slide-error] appears")
    open(f, "wb").write(orig)
    h1 = hashlib.sha256(open(f, "rb").read()).hexdigest()
    out(f"  restored; sha256 after {h1}; identical={h0 == h1}")
    expect(28, h0 == h1, "file restored byte-identical")
    time.sleep(1.5)
    b.nav("/s/m24-check")
    pg, sl = notes_page(b), b.ev(SLIDE_JS); out("  after reload:", pg, sl)
    expect(28, pg[0] == 1 and sl.get("main") and (sl["text"] or sl["media"]), "page renders after the fix and reload")
    b.judge(28, "m24-check after fix")
    b.close(); s.stop()
    sh(["git", "status", "--porcelain"], sc)
    sh(["git", "worktree", "remove", "--force", sc], REPO)

    # Rows 29–32: public copy.
    pc = os.path.join(TMP, "t0010-public-copy")
    sh(["git", "worktree", "add", "--detach", pc, "HEAD"], REPO)
    sh(["pnpm", "install", "--frozen-lockfile"], pc)
    wf = sh(["git", "show", f"{B0}:.github/workflows/deploy-pages.yml"], REPO, show=False).stdout
    body = wf.split("- name: Filter to allowlisted decks", 1)[1].split("run: |\n", 1)[1]
    script = []
    for l in body.split("\n"):
        if l.startswith("          ") or l == "":
            script.append(l[10:])
        else:
            break
    fpath = os.path.join(TMP, "filter.sh")
    open(fpath, "w").write("\n".join(script).rstrip() + "\n")
    out("filter script (run: of 'Filter to allowlisted decks' at B0):\n" + open(fpath).read())
    gho = os.path.join(TMP, "github_output.txt"); open(gho, "w").close()
    guard(pc)
    sh(["bash", "-eo", "pipefail", fpath], pc, env=base_env(GITHUB_OUTPUT=gho))
    out("GITHUB_OUTPUT:", open(gho).read().strip())
    sh(["pnpm", "build"], pc, env=base_env(OSD_BASE="/"), label="OSD_BASE=/ pnpm build")
    sh(["cp", "dist/index.html", "dist/404.html"], pc)
    ls = sh(["sh", "-c", "ls -d slides/*/"], pc).stdout.split()
    expect(29, ls == ["slides/ctf-competition-practice/"], "M27 only the public deck after the filter")
    pub = sh(["grep", "-rF", "-l", TITLES["public"], "dist/"], pc, check=False)
    expect(29, pub.returncode == 0 and pub.stdout.strip(), "M27 positive control: public title found in dist/")
    for d in ("fhsh-isiphs-demo", "getting-started"):
        r = sh(["grep", "-rF", "-l", TITLES[d], "dist/"], pc, check=False)
        expect(29, r.returncode == 1 and not r.stdout.strip(), f"M27 private title of {d} absent from dist/")
    s = Server(["pnpm", "preview"], pc, base_env(), "preview (public copy)")
    b = Browser("t0010-public", f"http://localhost:{s.port}")
    for path in ("/", "/s/ctf-competition-practice"):
        b.nav(path)
        out(f"  {path}:", b.ev("[...document.querySelectorAll('h1,h2,h3')].map(h=>h.innerText.replace(/\\s+/g,' ')).slice(0,3).join(' | ')"))
        if path != "/":
            sl = b.ev(SLIDE_JS); out("  slide:", sl)
        b.judge(30, f"public {path}")
    b.nav("/s/ctf-competition-practice/embed")
    POS = "(document.body.innerText.match(/(\\d+) \\/ (\\d+)/)||[null])[0]"
    p1 = b.ev(POS); b.ab("press", "ArrowRight"); time.sleep(1); p2 = b.ev(POS)
    out(f"  embed position before={p1} after ArrowRight={p2}")
    expect(30, p1 and p2 and p1 != p2, "M25 embed advances on the right-arrow key")
    b.judge(30, "public embed")
    for d in ("fhsh-isiphs-demo", "getting-started"):
        b.nav(f"/s/{d}/embed", settle=0)
        t_load = time.monotonic(); time.sleep(10)
        txt = b.ev("document.body.innerText")
        out(f"  /s/{d}/embed after {time.monotonic() - t_load:.1f} s: {txt!r}")
        expect(31, TITLES["fhsh-isiphs-demo"] not in txt and TITLES["getting-started"] not in txt,
               f"M26 {d} embed holds neither private title")
    for path in ("/themes", "/themes/fhsh-isiphs-universal"):
        b.nav(path)
        txt = b.ev("document.body.innerText")
        out(f"  {path}: contains private titles: {[k for k in ('fhsh-isiphs-demo', 'getting-started') if TITLES[k] in txt]}; "
            f"shows slides/fhsh-isiphs-demo/index.tsx: {'slides/fhsh-isiphs-demo/index.tsx' in txt}")
        expect(32, TITLES["fhsh-isiphs-demo"] not in txt and TITLES["getting-started"] not in txt, f"M31 {path} holds no private title")
        b.judge(32, f"public {path}")
    b.close(); s.stop()
    sh(["git", "worktree", "remove", "--force", pc], REPO)

    # Rows 33–34.
    r = sh(["git", "diff", B0, "HEAD", "--", "slides/"], REPO)
    r2 = sh(["git", "status", "--porcelain", "--", "slides/"], REPO)
    expect(33, not r.stdout and not r2.stdout, "M29 slides/ unchanged and clean")
    wl = sh(["git", "worktree", "list"], REPO).stdout
    expect(34, "t0010-" not in wl, "M37 no t0010 scratch copy in git worktree list")
    out(f"driver finished in {time.time() - t0:.0f} s; all rows passed")


if __name__ == "__main__":
    try:
        main()
    except BaseException as e:
        out(f"STOPPED: {type(e).__name__}: {e}")
        for s in list(SERVERS):
            s.stop()
        sys.exit(1)
````

**Run 3 output (`driver.log`, complete)**

````
T-0010 driver; repo HEAD ea61cf2f412913ba47004e72fdf87b974180f996
$ (cd <repo>) git status --porcelain  -> exit 0
(no output)
$ (cd <repo>) node -v  -> exit 0
v22.22.3
$ (cd <repo>) pnpm -v  -> exit 0
11.14.0
agent-browser agent-browser 0.29.1
pgrep -fl open-slide: (none)
--- start dev (working checkout): (cd <repo>) pnpm dev; caller env OPEN_SLIDE_MANAGED_CORE=<unset> OSD_BASE=<unset>
startup output:
$ OPEN_SLIDE_MANAGED_CORE=1 open-slide dev

   open-slide   v2.6.0  ready in 322 ms

  ┃  Local    http://localhost:5173/
  ┃  Network  use --host to expose
port read from startup output: 5173
$ curl -sS -i http://localhost:5173/__agent/status  -> exit 0
HTTP/1.1 200 OK
Vary: Origin
cache-control: no-store
content-type: application/json
Date: Sat, 12 Dec 2026 17:39:42 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 52

{"enabled":false,"packageManager":"","providers":[]}
[row 10] PASS: M10 /__agent/status
--- stopped dev (working checkout) (exit 0)
--- start dev with OSD_BASE=/x/ (working checkout): (cd <repo>) pnpm dev; caller env OPEN_SLIDE_MANAGED_CORE=<unset> OSD_BASE=/x/
startup output:
$ OPEN_SLIDE_MANAGED_CORE=1 open-slide dev

   open-slide   v2.6.0  ready in 340 ms

  ┃  Local    http://localhost:5173/
  ┃  Network  use --host to expose
port read from startup output: 5173
$ curl -sS -i http://localhost:5173/  -> exit 0
HTTP/1.1 200 OK
Vary: Origin
Content-Type: text/html
Cache-Control: no-cache
Etag: W/"684-c3ofMfw5Jh8dbccsK8lVYp1N8ww"
Date: Sat, 12 Dec 2026 17:39:43 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 1668

<!doctype html>
<html lang="en">
  <head>
    <script type="module">import { injectIntoGlobalHook } from "/@react-refresh";
injectIntoGlobalHook(window);
window.$RefreshReg$ = () => {};
window.$RefreshSig$ = () => (type) => type;</script>

    <script type="module" src="/@vite/client"></script>

    <meta charset="UTF-8" />
    <link rel="icon" href="./favicon.ico" sizes="32x32" />
    <link rel="icon" href="./favicon.svg" type="image/svg+xml" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>open-slide</title>
    <style>
      html {
        background-color: oklch(0.99 0 0);
      }
      html.dark {
        background-color: oklch(0.145 0 0);
      }
      html[data-translucent] {
        background-color: transparent;
      }
    </style>
    <script>
      // Apply the stored theme before first paint; next-themes only runs
      // after the bundle loads, which flashes white for dark-mode users.
      let stored = null;
      try {
        stored = localStorage.getItem('theme');
      } catch (_) {}
      const dark =
        stored === 'dark' ||
        (stored !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches);
      document.documentElement.classList.toggle('dark', dark);
      document.documentElement.style.colorScheme = dark ? 'dark' : 'light';
      if (window.openSlideDesktop) {
        document.documentElement.dataset.shell = 'desktop';
        if (window.openSlideDesktop.translucent) document.documentElement.dataset.translucent = '';
      }
    </script>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="./main.tsx"></script>
  </body>
</html>
[row 11] PASS: M18 GET / answers 200 with OSD_BASE=/x/ in the calling shell
$ curl -sS -i http://localhost:5173/x/  -> exit 0
HTTP/1.1 200 OK
Vary: Origin
Content-Type: text/html
Cache-Control: no-cache
Etag: W/"681-vDAji16Tad6BHjH81uOa23qFdiw"
Date: Sat, 12 Dec 2026 17:39:43 GMT
Connection: keep-alive
Keep-Alive: timeout=5
Content-Length: 1665

<!doctype html>
<html lang="en">
  <head>
    <script type="module">import { injectIntoGlobalHook } from "/@react-refresh";
injectIntoGlobalHook(window);
window.$RefreshReg$ = () => {};
window.$RefreshSig$ = () => (type) => type;</script>

    <script type="module" src="/@vite/client"></script>

    <meta charset="UTF-8" />
    <link rel="icon" href="/favicon.ico" sizes="32x32" />
    <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>open-slide</title>
    <style>
      html {
        background-color: oklch(0.99 0 0);
      }
      html.dark {
        background-color: oklch(0.145 0 0);
      }
      html[data-translucent] {
        background-color: transparent;
      }
    </style>
    <script>
      // Apply the stored theme before first paint; next-themes only runs
      // after the bundle loads, which flashes white for dark-mode users.
      let stored = null;
      try {
        stored = localStorage.getItem('theme');
      } catch (_) {}
      const dark =
        stored === 'dark' ||
        (stored !== 'light' && matchMedia('(prefers-color-scheme: dark)').matches);
      document.documentElement.classList.toggle('dark', dark);
      document.documentElement.style.colorScheme = dark ? 'dark' : 'light';
      if (window.openSlideDesktop) {
        document.documentElement.dataset.shell = 'desktop';
        if (window.openSlideDesktop.translucent) document.documentElement.dataset.translucent = '';
      }
    </script>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/main.tsx"></script>
  </body>
</html>
(GET /x/ recorded for reference; M18 judges / only)
--- stopped dev with OSD_BASE=/x/ (working checkout) (exit 0)
--- start dev (working checkout, browser rows): (cd <repo>) pnpm dev; caller env OPEN_SLIDE_MANAGED_CORE=<unset> OSD_BASE=<unset>
startup output:
$ OPEN_SLIDE_MANAGED_CORE=1 open-slide dev

   open-slide   v2.6.0  ready in 252 ms

  ┃  Local    http://localhost:5173/
  ┃  Network  use --host to expose
port read from startup output: 5173
--- browser session t0010-dev: fresh profile <tmp>/profile-t0010-dev (empty), origin http://localhost:5173
viewport=1440x900 html lang=en
deck links: ["/s/ctf-competition-practice","/s/fhsh-isiphs-demo","/s/getting-started"]
[row 21] PASS: M36 home lists the three decks
[home] url=http://localhost:5173/ error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 21] PASS: home: renders, no console error
  ctf-competition-practice page 1/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 1 shows its slide with no error element
  ctf-competition-practice page 2/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 2 shows its slide with no error element
  ctf-competition-practice page 3/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 3 shows its slide with no error element
  ctf-competition-practice page 4/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 4 shows its slide with no error element
  ctf-competition-practice page 5/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 5 shows its slide with no error element
  ctf-competition-practice page 6/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 6 shows its slide with no error element
  ctf-competition-practice page 7/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 7 shows its slide with no error element
  ctf-competition-practice page 8/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 8 shows its slide with no error element
  ctf-competition-practice page 9/110: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: ctf-competition-practice page 9 shows its slide with no error element
  ctf-competition-practice page 10/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 10 shows its slide with no error element
  ctf-competition-practice page 11/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 11 shows its slide with no error element
  ctf-competition-practice page 12/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 12 shows its slide with no error element
  ctf-competition-practice page 13/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 13 shows its slide with no error element
  ctf-competition-practice page 14/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 14 shows its slide with no error element
  ctf-competition-practice page 15/110: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: ctf-competition-practice page 15 shows its slide with no error element
  ctf-competition-practice page 16/110: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: ctf-competition-practice page 16 shows its slide with no error element
  ctf-competition-practice page 17/110: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: ctf-competition-practice page 17 shows its slide with no error element
  ctf-competition-practice page 18/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 18 shows its slide with no error element
  ctf-competition-practice page 19/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 19 shows its slide with no error element
  ctf-competition-practice page 20/110: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: ctf-competition-practice page 20 shows its slide with no error element
  ctf-competition-practice page 21/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 21 shows its slide with no error element
  ctf-competition-practice page 22/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 22 shows its slide with no error element
  ctf-competition-practice page 23/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 23 shows its slide with no error element
  ctf-competition-practice page 24/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 24 shows its slide with no error element
  ctf-competition-practice page 25/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 25 shows its slide with no error element
  ctf-competition-practice page 26/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 26 shows its slide with no error element
  ctf-competition-practice page 27/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 27 shows its slide with no error element
  ctf-competition-practice page 28/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 28 shows its slide with no error element
  ctf-competition-practice page 29/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 29 shows its slide with no error element
  ctf-competition-practice page 30/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 30 shows its slide with no error element
  ctf-competition-practice page 31/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 31 shows its slide with no error element
  ctf-competition-practice page 32/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 32 shows its slide with no error element
  ctf-competition-practice page 33/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 33 shows its slide with no error element
  ctf-competition-practice page 34/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 34 shows its slide with no error element
  ctf-competition-practice page 35/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 35 shows its slide with no error element
  ctf-competition-practice page 36/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 36 shows its slide with no error element
  ctf-competition-practice page 37/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 37 shows its slide with no error element
  ctf-competition-practice page 38/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 38 shows its slide with no error element
  ctf-competition-practice page 39/110: error-elements=0 slide=840x808 media=3 text="9/11 找 'Redeem (treasury)' 範例請求 internal-development collect"
[row 22] PASS: ctf-competition-practice page 39 shows its slide with no error element
  ctf-competition-practice page 40/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 40 shows its slide with no error element
  ctf-competition-practice page 41/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 41 shows its slide with no error element
  ctf-competition-practice page 42/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 42 shows its slide with no error element
  ctf-competition-practice page 43/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 43 shows its slide with no error element
  ctf-competition-practice page 44/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 44 shows its slide with no error element
  ctf-competition-practice page 45/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 45 shows its slide with no error element
  ctf-competition-practice page 46/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 46 shows its slide with no error element
  ctf-competition-practice page 47/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 47 shows its slide with no error element
  ctf-competition-practice page 48/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 48 shows its slide with no error element
  ctf-competition-practice page 49/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 49 shows its slide with no error element
  ctf-competition-practice page 50/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 50 shows its slide with no error element
  ctf-competition-practice page 51/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 51 shows its slide with no error element
  ctf-competition-practice page 52/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 52 shows its slide with no error element
  ctf-competition-practice page 53/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 53 shows its slide with no error element
  ctf-competition-practice page 54/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 54 shows its slide with no error element
  ctf-competition-practice page 55/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 55 shows its slide with no error element
  ctf-competition-practice page 56/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 56 shows its slide with no error element
  ctf-competition-practice page 57/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 57 shows its slide with no error element
  ctf-competition-practice page 58/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 58 shows its slide with no error element
  ctf-competition-practice page 59/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 59 shows its slide with no error element
  ctf-competition-practice page 60/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 60 shows its slide with no error element
  ctf-competition-practice page 61/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 61 shows its slide with no error element
  ctf-competition-practice page 62/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 62 shows its slide with no error element
  ctf-competition-practice page 63/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 63 shows its slide with no error element
  ctf-competition-practice page 64/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 64 shows its slide with no error element
  ctf-competition-practice page 65/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 65 shows its slide with no error element
  ctf-competition-practice page 66/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 66 shows its slide with no error element
  ctf-competition-practice page 67/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 67 shows its slide with no error element
  ctf-competition-practice page 68/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 68 shows its slide with no error element
  ctf-competition-practice page 69/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 69 shows its slide with no error element
  ctf-competition-practice page 70/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 70 shows its slide with no error element
  ctf-competition-practice page 71/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 71 shows its slide with no error element
  ctf-competition-practice page 72/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 72 shows its slide with no error element
  ctf-competition-practice page 73/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 73 shows its slide with no error element
  ctf-competition-practice page 74/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 74 shows its slide with no error element
  ctf-competition-practice page 75/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 75 shows its slide with no error element
  ctf-competition-practice page 76/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 76 shows its slide with no error element
  ctf-competition-practice page 77/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 77 shows its slide with no error element
  ctf-competition-practice page 78/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 78 shows its slide with no error element
  ctf-competition-practice page 79/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 79 shows its slide with no error element
  ctf-competition-practice page 80/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 80 shows its slide with no error element
  ctf-competition-practice page 81/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 81 shows its slide with no error element
  ctf-competition-practice page 82/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 82 shows its slide with no error element
  ctf-competition-practice page 83/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 83 shows its slide with no error element
  ctf-competition-practice page 84/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 84 shows its slide with no error element
  ctf-competition-practice page 85/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 85 shows its slide with no error element
  ctf-competition-practice page 86/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 86 shows its slide with no error element
  ctf-competition-practice page 87/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 87 shows its slide with no error element
  ctf-competition-practice page 88/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 88 shows its slide with no error element
  ctf-competition-practice page 89/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 89 shows its slide with no error element
  ctf-competition-practice page 90/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 90 shows its slide with no error element
  ctf-competition-practice page 91/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 91 shows its slide with no error element
  ctf-competition-practice page 92/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 92 shows its slide with no error element
  ctf-competition-practice page 93/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 93 shows its slide with no error element
  ctf-competition-practice page 94/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 94 shows its slide with no error element
  ctf-competition-practice page 95/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 95 shows its slide with no error element
  ctf-competition-practice page 96/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 96 shows its slide with no error element
  ctf-competition-practice page 97/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 97 shows its slide with no error element
  ctf-competition-practice page 98/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 98 shows its slide with no error element
  ctf-competition-practice page 99/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 99 shows its slide with no error element
  ctf-competition-practice page 100/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 100 shows its slide with no error element
  ctf-competition-practice page 101/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 101 shows its slide with no error element
  ctf-competition-practice page 102/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 102 shows its slide with no error element
  ctf-competition-practice page 103/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 103 shows its slide with no error element
  ctf-competition-practice page 104/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 104 shows its slide with no error element
  ctf-competition-practice page 105/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 105 shows its slide with no error element
  ctf-competition-practice page 106/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 106 shows its slide with no error element
  ctf-competition-practice page 107/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 107 shows its slide with no error element
  ctf-competition-practice page 108/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 108 shows its slide with no error element
  ctf-competition-practice page 109/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 109 shows its slide with no error element
  ctf-competition-practice page 110/110: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: ctf-competition-practice page 110 shows its slide with no error element
[row 22] PASS: ctf-competition-practice: pages displayed in order 1..110 (110 pages)
[walk ctf-competition-practice] url=http://localhost:5173/s/ctf-competition-practice?p=110 error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 22] PASS: walk ctf-competition-practice: renders, no console error
  fhsh-isiphs-demo page 1/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 1 shows its slide with no error element
  fhsh-isiphs-demo page 2/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 2 shows its slide with no error element
  fhsh-isiphs-demo page 3/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 3 shows its slide with no error element
  fhsh-isiphs-demo page 4/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 4 shows its slide with no error element
  fhsh-isiphs-demo page 5/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 5 shows its slide with no error element
  fhsh-isiphs-demo page 6/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 6 shows its slide with no error element
  fhsh-isiphs-demo page 7/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 7 shows its slide with no error element
  fhsh-isiphs-demo page 8/8: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: fhsh-isiphs-demo page 8 shows its slide with no error element
[row 22] PASS: fhsh-isiphs-demo: pages displayed in order 1..8 (8 pages)
[walk fhsh-isiphs-demo] url=http://localhost:5173/s/fhsh-isiphs-demo?p=8 error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 22] PASS: walk fhsh-isiphs-demo: renders, no console error
  getting-started page 1/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 1 shows its slide with no error element
  getting-started page 2/13: error-elements=0 slide=840x808 media=4 text=<redacted>
[row 22] PASS: getting-started page 2 shows its slide with no error element
  getting-started page 3/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 3 shows its slide with no error element
  getting-started page 4/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 4 shows its slide with no error element
  getting-started page 5/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 5 shows its slide with no error element
  getting-started page 6/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 6 shows its slide with no error element
  getting-started page 7/13: error-elements=0 slide=840x808 media=10 text=<redacted>
[row 22] PASS: getting-started page 7 shows its slide with no error element
  getting-started page 8/13: error-elements=0 slide=840x808 media=0 text="05 / INSPECT & COMMENT Point at what's wrong. Toggle inspect"
[row 22] PASS: getting-started page 8 shows its slide with no error element
  getting-started page 9/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 9 shows its slide with no error element
  getting-started page 10/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 10 shows its slide with no error element
  getting-started page 11/13: error-elements=0 slide=840x808 media=0 text=<redacted>
[row 22] PASS: getting-started page 11 shows its slide with no error element
  getting-started page 12/13: error-elements=0 slide=840x808 media=3 text=<redacted>
[row 22] PASS: getting-started page 12 shows its slide with no error element
  getting-started page 13/13: error-elements=0 slide=840x808 media=0 text="RECAP That's the whole loop. 01 init npx @open-slide/cli ini"
[row 22] PASS: getting-started page 13 shows its slide with no error element
[row 22] PASS: getting-started: pages displayed in order 1..13 (13 pages)
[walk getting-started] url=http://localhost:5173/s/getting-started?p=13 error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 22] PASS: walk getting-started: renders, no console error
page counts: {'ctf-competition-practice': 110, 'fhsh-isiphs-demo': 8, 'getting-started': 13}
gallery card: {'colors': ['rgb(255, 255, 255)', 'rgb(0, 0, 0)', 'rgb(59, 130, 246)', 'rgb(107, 186, 231)', 'rgb(2, 132, 199)', 'rgb(30, 64, 175)'], 'listed': True, 'swatches': 6}
[row 23] PASS: M22 gallery lists the theme with >=1 palette swatch
[themes gallery] url=http://localhost:5173/themes error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 23] PASS: themes gallery: renders, no console error
  viewer: {'err': 0, 'h': 612, 'pos': '01/03', 'text': <redacted>, 'w': 1088}
[row 23] PASS: viewer page 01/03 shows its demo page
  viewer: {'err': 0, 'h': 612, 'pos': '02/03', 'text': <redacted>, 'w': 1088}
[row 23] PASS: viewer page 02/03 shows its demo page
  viewer: {'err': 0, 'h': 612, 'pos': '03/03', 'text': <redacted>, 'w': 1088}
[row 23] PASS: viewer page 03/03 shows its demo page
[row 23] PASS: viewer walked 01..03
[theme viewer] url=http://localhost:5173/themes/fhsh-isiphs-universal error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 23] PASS: theme viewer: renders, no console error
  entered: {'fs': True, 'last': False, 'page': '01 / 110', 'pending': 0, 'revealed': 0}
[row 24] PASS: present mode entered (fullscreen)
  press 1: page -> {'fs': True, 'last': False, 'page': '2 / 110', 'pending': 0, 'revealed': 0}
  press 2: page -> {'fs': True, 'last': False, 'page': '3 / 110', 'pending': 0, 'revealed': 0}
  press 3: page -> {'fs': True, 'last': False, 'page': '04 / 110', 'pending': 0, 'revealed': 0}
  press 4: page -> {'fs': True, 'last': False, 'page': '05 / 110', 'pending': 0, 'revealed': 0}
  press 5: page -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 6, 'revealed': 0}
  press 6: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 5, 'revealed': 1}
  press 7: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 4, 'revealed': 2}
  press 8: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 3, 'revealed': 3}
  press 9: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 2, 'revealed': 4}
  press 10: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 1, 'revealed': 5}
  press 11: reveal -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 0, 'revealed': 6}
  press 12: page -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 5, 'revealed': 0}
  press 13: reveal -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 4, 'revealed': 1}
  press 14: reveal -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 3, 'revealed': 2}
  press 15: reveal -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 2, 'revealed': 3}
  press 16: reveal -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 1, 'revealed': 4}
  press 17: reveal -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 0, 'revealed': 5}
  press 18: page -> {'fs': True, 'last': False, 'page': '08 / 110', 'pending': 0, 'revealed': 0}
  press 19: page -> {'fs': True, 'last': False, 'page': '9 / 110', 'pending': 0, 'revealed': 0}
  press 20: page -> {'fs': True, 'last': False, 'page': '10 / 110', 'pending': 0, 'revealed': 0}
  press 21: page -> {'fs': True, 'last': False, 'page': '11 / 110', 'pending': 0, 'revealed': 0}
  press 22: page -> {'fs': True, 'last': False, 'page': '12 / 110', 'pending': 0, 'revealed': 0}
  press 23: page -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 9, 'revealed': 0}
  press 24: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 8, 'revealed': 1}
  press 25: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 7, 'revealed': 2}
  press 26: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 6, 'revealed': 3}
  press 27: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 5, 'revealed': 4}
  press 28: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 4, 'revealed': 5}
  press 29: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 3, 'revealed': 6}
  press 30: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 2, 'revealed': 7}
  press 31: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 1, 'revealed': 8}
  press 32: reveal -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 0, 'revealed': 9}
  press 33: page -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 4, 'revealed': 0}
  press 34: reveal -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 3, 'revealed': 1}
  press 35: reveal -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 2, 'revealed': 2}
  press 36: reveal -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 1, 'revealed': 3}
  press 37: reveal -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 0, 'revealed': 4}
  press 38: page -> {'fs': True, 'last': False, 'page': '15 / 110', 'pending': 0, 'revealed': 0}
  press 39: page -> {'fs': True, 'last': False, 'page': '16 / 110', 'pending': 0, 'revealed': 0}
  press 40: page -> {'fs': True, 'last': False, 'page': '17 / 110', 'pending': 0, 'revealed': 0}
  press 41: page -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 4, 'revealed': 0}
  press 42: reveal -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 3, 'revealed': 1}
  press 43: reveal -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 2, 'revealed': 2}
  press 44: reveal -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 1, 'revealed': 3}
  press 45: reveal -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 0, 'revealed': 4}
  press 46: page -> {'fs': True, 'last': False, 'page': '19 / 110', 'pending': 1, 'revealed': 0}
  press 47: reveal -> {'fs': True, 'last': False, 'page': '19 / 110', 'pending': 0, 'revealed': 1}
  press 48: page -> {'fs': True, 'last': False, 'page': '20 / 110', 'pending': 0, 'revealed': 0}
  press 49: page -> {'fs': True, 'last': False, 'page': '21 / 110', 'pending': 0, 'revealed': 0}
  press 50: page -> {'fs': True, 'last': False, 'page': '22 / 110', 'pending': 0, 'revealed': 0}
  press 51: page -> {'fs': True, 'last': False, 'page': '23 / 110', 'pending': 0, 'revealed': 0}
  press 52: page -> {'fs': True, 'last': False, 'page': '24 / 110', 'pending': 0, 'revealed': 0}
  press 53: page -> {'fs': True, 'last': False, 'page': '25 / 110', 'pending': 0, 'revealed': 0}
  press 54: page -> {'fs': True, 'last': False, 'page': '26 / 110', 'pending': 0, 'revealed': 0}
  press 55: page -> {'fs': True, 'last': False, 'page': '27 / 110', 'pending': 0, 'revealed': 0}
  press 56: page -> {'fs': True, 'last': False, 'page': '28 / 110', 'pending': 0, 'revealed': 0}
  press 57: page -> {'fs': True, 'last': False, 'page': '29 / 110', 'pending': 0, 'revealed': 0}
  press 58: page -> {'fs': True, 'last': False, 'page': '30 / 110', 'pending': 0, 'revealed': 0}
  press 59: page -> {'fs': True, 'last': False, 'page': '31 / 110', 'pending': 0, 'revealed': 0}
  press 60: page -> {'fs': True, 'last': False, 'page': '32 / 110', 'pending': 0, 'revealed': 0}
  press 61: page -> {'fs': True, 'last': False, 'page': '33 / 110', 'pending': 0, 'revealed': 0}
  press 62: page -> {'fs': True, 'last': False, 'page': '34 / 110', 'pending': 0, 'revealed': 0}
  press 63: page -> {'fs': True, 'last': False, 'page': '35 / 110', 'pending': 0, 'revealed': 0}
  press 64: page -> {'fs': True, 'last': False, 'page': '36 / 110', 'pending': 0, 'revealed': 0}
  press 65: page -> {'fs': True, 'last': False, 'page': '37 / 110', 'pending': 0, 'revealed': 0}
  press 66: page -> {'fs': True, 'last': False, 'page': '38 / 110', 'pending': 0, 'revealed': 0}
  press 67: page -> {'fs': True, 'last': False, 'page': '39 / 110', 'pending': 0, 'revealed': 0}
  press 68: page -> {'fs': True, 'last': False, 'page': '40 / 110', 'pending': 0, 'revealed': 0}
  press 69: page -> {'fs': True, 'last': False, 'page': '41 / 110', 'pending': 0, 'revealed': 0}
  press 70: page -> {'fs': True, 'last': False, 'page': '42 / 110', 'pending': 0, 'revealed': 0}
  press 71: page -> {'fs': True, 'last': False, 'page': '43 / 110', 'pending': 0, 'revealed': 0}
  press 72: page -> {'fs': True, 'last': False, 'page': '44 / 110', 'pending': 0, 'revealed': 0}
  press 73: page -> {'fs': True, 'last': False, 'page': '45 / 110', 'pending': 0, 'revealed': 0}
  press 74: page -> {'fs': True, 'last': False, 'page': '46 / 110', 'pending': 0, 'revealed': 0}
  press 75: page -> {'fs': True, 'last': False, 'page': '47 / 110', 'pending': 0, 'revealed': 0}
  press 76: page -> {'fs': True, 'last': False, 'page': '48 / 110', 'pending': 0, 'revealed': 0}
  press 77: page -> {'fs': True, 'last': False, 'page': '49 / 110', 'pending': 0, 'revealed': 0}
  press 78: page -> {'fs': True, 'last': False, 'page': '50 / 110', 'pending': 0, 'revealed': 0}
  press 79: page -> {'fs': True, 'last': False, 'page': '51 / 110', 'pending': 0, 'revealed': 0}
  press 80: page -> {'fs': True, 'last': False, 'page': '52 / 110', 'pending': 0, 'revealed': 0}
  press 81: page -> {'fs': True, 'last': False, 'page': '53 / 110', 'pending': 0, 'revealed': 0}
  press 82: page -> {'fs': True, 'last': False, 'page': '54 / 110', 'pending': 0, 'revealed': 0}
  press 83: page -> {'fs': True, 'last': False, 'page': '55 / 110', 'pending': 0, 'revealed': 0}
  press 84: page -> {'fs': True, 'last': False, 'page': '56 / 110', 'pending': 0, 'revealed': 0}
  press 85: page -> {'fs': True, 'last': False, 'page': '57 / 110', 'pending': 0, 'revealed': 0}
  press 86: page -> {'fs': True, 'last': False, 'page': '58 / 110', 'pending': 0, 'revealed': 0}
  press 87: page -> {'fs': True, 'last': False, 'page': '59 / 110', 'pending': 0, 'revealed': 0}
  press 88: page -> {'fs': True, 'last': False, 'page': '60 / 110', 'pending': 0, 'revealed': 0}
  press 89: page -> {'fs': True, 'last': False, 'page': '61 / 110', 'pending': 0, 'revealed': 0}
  press 90: page -> {'fs': True, 'last': False, 'page': '62 / 110', 'pending': 0, 'revealed': 0}
  press 91: page -> {'fs': True, 'last': False, 'page': '63 / 110', 'pending': 0, 'revealed': 0}
  press 92: page -> {'fs': True, 'last': False, 'page': '64 / 110', 'pending': 0, 'revealed': 0}
  press 93: page -> {'fs': True, 'last': False, 'page': '65 / 110', 'pending': 0, 'revealed': 0}
  press 94: page -> {'fs': True, 'last': False, 'page': '66 / 110', 'pending': 0, 'revealed': 0}
  press 95: page -> {'fs': True, 'last': False, 'page': '67 / 110', 'pending': 0, 'revealed': 0}
  press 96: page -> {'fs': True, 'last': False, 'page': '68 / 110', 'pending': 0, 'revealed': 0}
  press 97: page -> {'fs': True, 'last': False, 'page': '69 / 110', 'pending': 0, 'revealed': 0}
  press 98: page -> {'fs': True, 'last': False, 'page': '70 / 110', 'pending': 0, 'revealed': 0}
  press 99: page -> {'fs': True, 'last': False, 'page': '71 / 110', 'pending': 0, 'revealed': 0}
  press 100: page -> {'fs': True, 'last': False, 'page': '72 / 110', 'pending': 0, 'revealed': 0}
  press 101: page -> {'fs': True, 'last': False, 'page': '73 / 110', 'pending': 0, 'revealed': 0}
  press 102: page -> {'fs': True, 'last': False, 'page': '74 / 110', 'pending': 0, 'revealed': 0}
  press 103: page -> {'fs': True, 'last': False, 'page': '75 / 110', 'pending': 0, 'revealed': 0}
  press 104: page -> {'fs': True, 'last': False, 'page': '76 / 110', 'pending': 0, 'revealed': 0}
  press 105: page -> {'fs': True, 'last': False, 'page': '77 / 110', 'pending': 0, 'revealed': 0}
  press 106: page -> {'fs': True, 'last': False, 'page': '78 / 110', 'pending': 0, 'revealed': 0}
  press 107: page -> {'fs': True, 'last': False, 'page': '79 / 110', 'pending': 0, 'revealed': 0}
  press 108: page -> {'fs': True, 'last': False, 'page': '80 / 110', 'pending': 0, 'revealed': 0}
  press 109: page -> {'fs': True, 'last': False, 'page': '81 / 110', 'pending': 0, 'revealed': 0}
  press 110: page -> {'fs': True, 'last': False, 'page': '82 / 110', 'pending': 0, 'revealed': 0}
  press 111: page -> {'fs': True, 'last': False, 'page': '83 / 110', 'pending': 0, 'revealed': 0}
  press 112: page -> {'fs': True, 'last': False, 'page': '84 / 110', 'pending': 0, 'revealed': 0}
  press 113: page -> {'fs': True, 'last': False, 'page': '85 / 110', 'pending': 0, 'revealed': 0}
  press 114: page -> {'fs': True, 'last': False, 'page': '86 / 110', 'pending': 0, 'revealed': 0}
  press 115: page -> {'fs': True, 'last': False, 'page': '87 / 110', 'pending': 0, 'revealed': 0}
  press 116: page -> {'fs': True, 'last': False, 'page': '88 / 110', 'pending': 0, 'revealed': 0}
  press 117: page -> {'fs': True, 'last': False, 'page': '89 / 110', 'pending': 0, 'revealed': 0}
  press 118: page -> {'fs': True, 'last': False, 'page': '90 / 110', 'pending': 0, 'revealed': 0}
  press 119: page -> {'fs': True, 'last': False, 'page': '91 / 110', 'pending': 0, 'revealed': 0}
  press 120: page -> {'fs': True, 'last': False, 'page': '92 / 110', 'pending': 0, 'revealed': 0}
  press 121: page -> {'fs': True, 'last': False, 'page': '93 / 110', 'pending': 0, 'revealed': 0}
  press 122: page -> {'fs': True, 'last': False, 'page': '94 / 110', 'pending': 0, 'revealed': 0}
  press 123: page -> {'fs': True, 'last': False, 'page': '95 / 110', 'pending': 0, 'revealed': 0}
  press 124: page -> {'fs': True, 'last': False, 'page': '96 / 110', 'pending': 0, 'revealed': 0}
  press 125: page -> {'fs': True, 'last': False, 'page': '97 / 110', 'pending': 0, 'revealed': 0}
  press 126: page -> {'fs': True, 'last': False, 'page': '98 / 110', 'pending': 0, 'revealed': 0}
  press 127: page -> {'fs': True, 'last': False, 'page': '99 / 110', 'pending': 0, 'revealed': 0}
  press 128: page -> {'fs': True, 'last': False, 'page': '100 / 110', 'pending': 0, 'revealed': 0}
  press 129: page -> {'fs': True, 'last': False, 'page': '101 / 110', 'pending': 0, 'revealed': 0}
  press 130: page -> {'fs': True, 'last': False, 'page': '102 / 110', 'pending': 0, 'revealed': 0}
  press 131: page -> {'fs': True, 'last': False, 'page': '103 / 110', 'pending': 0, 'revealed': 0}
  press 132: page -> {'fs': True, 'last': False, 'page': '104 / 110', 'pending': 0, 'revealed': 0}
  press 133: page -> {'fs': True, 'last': False, 'page': '105 / 110', 'pending': 0, 'revealed': 0}
  press 134: page -> {'fs': True, 'last': False, 'page': '106 / 110', 'pending': 0, 'revealed': 0}
  press 135: page -> {'fs': True, 'last': False, 'page': '107 / 110', 'pending': 0, 'revealed': 0}
  press 136: page -> {'fs': True, 'last': False, 'page': '108 / 110', 'pending': 0, 'revealed': 0}
  press 137: page -> {'fs': True, 'last': False, 'page': '109 / 110', 'pending': 0, 'revealed': 0}
  press 138: page -> {'fs': True, 'last': False, 'page': '110 / 110', 'pending': 0, 'revealed': 0}
  press 139: other -> {'fs': True, 'last': True, 'page': '110 / 110', 'pending': 0, 'revealed': 0}
  presses=142; reveals=29; pages left with pending steps=[]; final={'fs': True, 'last': True, 'page': '110 / 110', 'pending': 0, 'revealed': 0}
[row 24] PASS: steps were revealed one press at a time (same page, revealed up, pending down)
[row 24] PASS: every stepped page reached pending 0 before the next page
[row 24] PASS: last slide reached; no [data-osd-step=pending] on it
  after Escape: {'fs': False, 'last': False, 'page': '96 / 110', 'pending': 0, 'revealed': 6}
[row 24] PASS: Escape leaves present mode
[present mode] url=http://localhost:5173/s/ctf-competition-practice?p=110 error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 24] PASS: present mode: renders, no console error
  ctf-competition-practice: hooked
  command menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
  ctf-competition-practice: stored print-frame count=110; walked page count=110
[row 25] PASS: M30 ctf-competition-practice frames equal pages
[export pdf ctf-competition-practice] url=http://localhost:5173/s/ctf-competition-practice error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 25] PASS: export pdf ctf-competition-practice: renders, no console error
  fhsh-isiphs-demo: hooked
  command menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
  fhsh-isiphs-demo: stored print-frame count=8; walked page count=8
[row 25] PASS: M30 fhsh-isiphs-demo frames equal pages
[export pdf fhsh-isiphs-demo] url=http://localhost:5173/s/fhsh-isiphs-demo error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 25] PASS: export pdf fhsh-isiphs-demo: renders, no console error
  getting-started: hooked
  command menu: ['- combobox "Commands" [expanded=true, ref=e5]: Export as PDF', '- option "Export as PDF" [selected, ref=e8]']
  getting-started: stored print-frame count=13; walked page count=13
[row 25] PASS: M30 getting-started frames equal pages
[export pdf getting-started] url=http://localhost:5173/s/getting-started error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 25] PASS: export pdf getting-started: renders, no console error
  page: (1, 13)
[row 26] PASS: on page 1
  panel: {'buttons': ['Close agent panel'], 'found': True, 'inputs': 0, 'notice': True, 'providers': [], 'text': <redacted>}
[row 26] PASS: M12 notice present; no Connect, provider card or input
  after close: {'h': 0, 'inDom': True, 'visible': False, 'w': 0} | 'Connect an agent' in accessibility tree: False | 'Close agent panel' in accessibility tree: False
[row 26] PASS: panel closed afterwards (close button not visible; panel absent from the accessibility tree)
[agent panel] url=http://localhost:5173/s/getting-started error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 26] PASS: agent panel: renders, no console error
--- stopped dev (working checkout, browser rows) (exit 0)
$ (cd <repo>) git status --porcelain  -> exit 0
(no output)
$ (cd <repo>) git worktree add --detach <tmp>/t0010-scaffold-copy HEAD  -> exit 0
HEAD 現在位於 ea61cf2 📝 docs: 記錄 T-0010 stage 6 的補救裁決，收窄 console error 排除條件
準備工作區（分離開頭指標 ea61cf2）
$ (cd <tmp>/t0010-scaffold-copy) pnpm install --frozen-lockfile  -> exit 0
✓ Lockfile passes supply-chain policies (verified 1h ago)
Lockfile is up to date, resolution step is skipped
Progress: resolved 1, reused 0, downloaded 0, added 0
Packages: +122
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Progress: resolved 122, reused 122, downloaded 0, added 121
Progress: resolved 122, reused 122, downloaded 0, added 122, done

dependencies:
+ @open-slide/core 2.6.0
+ react 19.3.0
+ react-dom 19.3.0

devDependencies:
+ @types/react 19.3.0
+ @types/react-dom 19.3.0

Done in 1.4s using pnpm v11.14.0
$ (cd <tmp>/t0010-scaffold-copy) pnpm new:deck m24-check  -> exit 0
✔ 已建立 slides/m24-check/index.tsx
  主題 fhsh-isiphs-universal｜品牌 fhsh｜等級 0｜起手 skeleton

  下一步：
    pnpm dev
    開 http://localhost:5173/s/m24-check
$ node scripts/new-deck.mjs m24-check
--- start dev (scaffold copy): (cd <tmp>/t0010-scaffold-copy) pnpm dev --port 5180; caller env OPEN_SLIDE_MANAGED_CORE=<unset> OSD_BASE=<unset>
startup output:
$ OPEN_SLIDE_MANAGED_CORE=1 open-slide dev --port 5180

   open-slide   v2.6.0  ready in 268 ms

  ┃  Local    http://localhost:5180/
  ┃  Network  use --host to expose
port read from startup output: 5180
--- browser session t0010-scaffold: fresh profile <tmp>/profile-t0010-scaffold (empty), origin http://localhost:5180
viewport=1440x900 html lang=en
  m24-check: (1, 5) {'h': 808, 'main': True, 'media': 3, 'text': <redacted>, 'w': 840}
[row 27] PASS: M24 page 1 shows its slide
[m24-check page 1] url=http://localhost:5180/s/m24-check error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 27] PASS: m24-check page 1: renders, no console error
  inserted 'const broken = ;' as line 12 (after the last import, line 11); sha256 before 5b9c38618dfe0646ef5dd92ddab936433bab725422f5655c3f1abe18ecfd027f
  error panel: 1 This slide doesn't compile Showing the last working version until the error is fixed. Details Copy fix prompt
[row 28] PASS: M32 [data-osd-slide-error] appears
  restored; sha256 after 5b9c38618dfe0646ef5dd92ddab936433bab725422f5655c3f1abe18ecfd027f; identical=True
[row 28] PASS: file restored byte-identical
  after reload: (1, 5) {'h': 808, 'main': True, 'media': 3, 'text': <redacted>, 'w': 840}
[row 28] PASS: page renders after the fix and reload
[m24-check after fix] url=http://localhost:5180/s/m24-check error-elements=0 console-errors=0 (next-themes seen 1, excluded 1) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=2
[row 28] PASS: m24-check after fix: renders, no console error
--- stopped dev (scaffold copy) (exit 0)
$ (cd <tmp>/t0010-scaffold-copy) git status --porcelain  -> exit 0
?? slides/m24-check/
$ (cd <repo>) git worktree remove --force <tmp>/t0010-scaffold-copy  -> exit 0
(no output)
$ (cd <repo>) git worktree add --detach <tmp>/t0010-public-copy HEAD  -> exit 0
HEAD 現在位於 ea61cf2 📝 docs: 記錄 T-0010 stage 6 的補救裁決，收窄 console error 排除條件
準備工作區（分離開頭指標 ea61cf2）
$ (cd <tmp>/t0010-public-copy) pnpm install --frozen-lockfile  -> exit 0
✓ Lockfile passes supply-chain policies (verified 1h ago)
Lockfile is up to date, resolution step is skipped
Progress: resolved 1, reused 0, downloaded 0, added 0
Packages: +122
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Progress: resolved 122, reused 122, downloaded 0, added 122, done

dependencies:
+ @open-slide/core 2.6.0
+ react 19.3.0
+ react-dom 19.3.0

devDependencies:
+ @types/react 19.3.0
+ @types/react-dom 19.3.0

Done in 1.3s using pnpm v11.14.0
filter script (run: of 'Filter to allowlisted decks' at B0):
LIST=deploy/public-decks.txt
allow=$(grep -vE '^[[:space:]]*#|^[[:space:]]*$' "$LIST" 2>/dev/null | tr -d '\r' | sed 's/[[:space:]]//g' || true)
kept=0
for d in slides/*/; do
  [ -d "$d" ] || continue
  id=$(basename "$d")
  if printf '%s\n' "$allow" | grep -qx "$id"; then
    echo "publish : $id"; kept=$((kept+1))
  else
    echo "exclude : $id"; rm -rf "$d"
  fi
done
echo "kept=$kept" >> "$GITHUB_OUTPUT"
echo "→ $kept deck(s) will be published"

cwd guard: git rev-parse --show-toplevel = <tmp>/t0010-public-copy -> ok
$ (cd <tmp>/t0010-public-copy) bash -eo pipefail <tmp>/filter.sh  -> exit 0
publish : ctf-competition-practice
exclude : fhsh-isiphs-demo
exclude : getting-started
→ 1 deck(s) will be published
GITHUB_OUTPUT: kept=1
$ (cd <tmp>/t0010-public-copy) OSD_BASE=/ pnpm build  -> exit 0

   open-slide   v2.6.0  building for production

transforming...
✓ 2559 modules transformed.
rendering chunks...
computing gzip size...
dist/index.html                                                    1.45 kB │ gzip:   0.72 kB
dist/assets/favicon-29jEF2vw.svg                                   2.41 kB │ gzip:   0.67 kB
dist/assets/favicon-CiLACtJO.ico                                   4.11 kB
dist/assets/geist-cyrillic-ext-wght-normal-DjL33-gN.woff2          7.42 kB
dist/assets/geist-vietnamese-wght-normal-6IgcOCM7.woff2            8.00 kB
dist/assets/geist-cyrillic-wght-normal-BEAKL7Jp.woff2             15.08 kB
dist/assets/geist-latin-ext-wght-normal-DC-KSUi6.woff2            16.51 kB
dist/assets/geist-latin-wght-normal-BgDaEnEv.woff2                29.40 kB
dist/assets/logo-DdX84ZgP.png                                     71.51 kB
dist/assets/slogon-mIsOLxd2.svg                                  109.62 kB │ gzip:  32.13 kB
dist/assets/logo-DhCFaStB.png                                    127.93 kB
dist/assets/webchall-master-CC1DmjiL.zip                         173.72 kB
dist/assets/section-img-CD1k1bsR.png                             175.03 kB
dist/assets/bluechall-master-DCNQBDxd.zip                        238.01 kB
dist/assets/shot-1-dc-verify-DAgNcp39.jpeg                       634.96 kB
dist/assets/slogon-C8iuGsWJ.svg                                1,226.99 kB │ gzip: 850.59 kB
dist/assets/cyberrange-2026-DhX67i45.png                       1,256.62 kB
dist/assets/788abeb3-37ac-4f36-9018-dae67dffe210-BZEKEYbj.png  1,477.99 kB
dist/assets/section-img-M_Pz5qan.png                           2,510.15 kB
dist/assets/edukai-fixed-CIymzGWo.woff2                        8,714.07 kB
dist/assets/index-D-DcAwdy.css                                   158.38 kB │ gzip:  24.71 kB
dist/assets/color-B-TDaiuT.js                                      0.83 kB │ gzip:   0.51 kB
dist/assets/render-DMiCrQET.js                                     1.55 kB │ gzip:   0.86 kB
dist/assets/images-DihK06Ox.js                                     1.81 kB │ gzip:   0.86 kB
dist/assets/raster-OJRYWeoU.js                                     2.90 kB │ gzip:   1.47 kB
dist/assets/fhsh-isiphs-universal.demo-Cg2wmBCq.js                 6.58 kB │ gzip:   2.45 kB
dist/assets/es-VynS4n7b.js                                        13.22 kB │ gzip:   5.19 kB
dist/assets/ooxml-C84W6ZLE.js                                     19.27 kB │ gzip:   5.69 kB
dist/assets/measure-BvVKqkUU.js                                   23.13 kB │ gzip:   9.29 kB
dist/assets/browser-DyoEb6bh.js                                   31.74 kB │ gzip:  12.18 kB
dist/assets/ctf-competition-practice-wA319dHE.js                  72.70 kB │ gzip:  21.34 kB
dist/assets/edukai-fixed-fo7R3Niy.js                             123.15 kB │ gzip:  35.16 kB
dist/assets/index-Ral7Wqe0.js                                  1,409.20 kB │ gzip: 423.96 kB

✓ built in 993ms
$ open-slide build
[plugin rolldown:vite-resolve] Module "node:path" has been externalized for browser compatibility, imported by "<tmp>/t0010-public-copy/node_modules/.pnpm/@open-slide+core@2.6.0_@types+react-dom@19.3.0_@types+react@19.3.0__@types+react@19.3.0_jiti@2.7.0/node_modules/@open-slide/core/src/agent/provider.ts". See https://vite.dev/guide/troubleshooting.html#module-externalized-for-browser-compatibility for more details.
(!) Some chunks are larger than 500 kB after minification. Consider:
- Using dynamic import() to code-split the application
- Use build.rolldownOptions.output.codeSplitting to improve chunking: https://rolldown.rs/reference/OutputOptions.codeSplitting
- Adjust chunk size limit for this warning via build.chunkSizeWarningLimit.
$ (cd <tmp>/t0010-public-copy) cp dist/index.html dist/404.html  -> exit 0
(no output)
$ (cd <tmp>/t0010-public-copy) sh -c ls -d slides/*/  -> exit 0
slides/ctf-competition-practice/
[row 29] PASS: M27 only the public deck after the filter
$ (cd <tmp>/t0010-public-copy) grep -rF -l 資安競賽實務 — ISIP.hs 種子師資研習 dist/  -> exit 0
dist/assets/ctf-competition-practice-wA319dHE.js
[row 29] PASS: M27 positive control: public title found in dist/
$ (cd <tmp>/t0010-public-copy) grep -rF -l FHSH AiSP × ISIP.hs — 範例 deck dist/  -> exit 1
(no output)
[row 29] PASS: M27 private title of fhsh-isiphs-demo absent from dist/
$ (cd <tmp>/t0010-public-copy) grep -rF -l Getting started with open-slide dist/  -> exit 1
(no output)
[row 29] PASS: M27 private title of getting-started absent from dist/
--- start preview (public copy): (cd <tmp>/t0010-public-copy) pnpm preview; caller env OPEN_SLIDE_MANAGED_CORE=<unset> OSD_BASE=<unset>
startup output:
$ open-slide preview

   open-slide   v2.6.0  preview · ready in 235 ms

  ┃  Local    http://localhost:4173/
  ┃  Network  use --host to expose
port read from startup output: 4173
--- browser session t0010-public: fresh profile <tmp>/profile-t0010-public (empty), origin http://localhost:4173
viewport=1440x900 html lang=en
  /: open-slide | open-slide | Slides
[public /] url=http://localhost:4173/ error-elements=0 console-errors=0 (next-themes seen 0, excluded 0) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 30] PASS: public /: renders, no console error
  /s/ctf-competition-practice: 資安競賽實務 — ISIP.hs 種子師資研習 | 資安競賽實務 | 從攻擊走向防禦攻擊
  slide: {'h': 844, 'main': True, 'media': 3, 'text': <redacted>, 'w': 1160}
[public /s/ctf-competition-practice] url=http://localhost:4173/s/ctf-competition-practice error-elements=0 console-errors=0 (next-themes seen 0, excluded 0) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 30] PASS: public /s/ctf-competition-practice: renders, no console error
  embed position before=01 / 110 after ArrowRight=2 / 110
[row 30] PASS: M25 embed advances on the right-arrow key
[public embed] url=http://localhost:4173/s/ctf-competition-practice/embed error-elements=0 console-errors=0 (next-themes seen 0, excluded 0) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 30] PASS: public embed: renders, no console error
  /s/fhsh-isiphs-demo/embed after 10.0 s: 'Slide not found: fhsh-isiphs-demo'
[row 31] PASS: M26 fhsh-isiphs-demo embed holds neither private title
  /s/getting-started/embed after 10.0 s: 'Slide not found: getting-started'
[row 31] PASS: M26 getting-started embed holds neither private title
  /themes: contains private titles: []; shows slides/fhsh-isiphs-demo/index.tsx: False
[row 32] PASS: M31 /themes holds no private title
[public /themes] url=http://localhost:4173/themes error-elements=0 console-errors=0 (next-themes seen 0, excluded 0) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 32] PASS: public /themes: renders, no console error
  /themes/fhsh-isiphs-universal: contains private titles: []; shows slides/fhsh-isiphs-demo/index.tsx: True
[row 32] PASS: M31 /themes/fhsh-isiphs-universal holds no private title
[public /themes/fhsh-isiphs-universal] url=http://localhost:4173/themes/fhsh-isiphs-universal error-elements=0 console-errors=0 (next-themes seen 0, excluded 0) page-errors=0 failed-requests=0 excluded-/__agent/sessions-404=0
[row 32] PASS: public /themes/fhsh-isiphs-universal: renders, no console error
--- stopped preview (public copy) (exit -2)
$ (cd <repo>) git worktree remove --force <tmp>/t0010-public-copy  -> exit 0
(no output)
$ (cd <repo>) git diff a43482af0b264121b645748d6fb948f7b171605a HEAD -- slides/  -> exit 0
(no output)
$ (cd <repo>) git status --porcelain -- slides/  -> exit 0
(no output)
[row 33] PASS: M29 slides/ unchanged and clean
$ (cd <repo>) git worktree list  -> exit 0
[redacted 2026-12-13 (stage-6 round-3 ruling A): 11 `git worktree list` lines naming other local worktrees and branches; none was a T-0010 scratch copy]
<repo>                                                                 ea61cf2 [tickets/T-0010/open-slide-2-6-upgrade]
[row 34] PASS: M37 no t0010 scratch copy in git worktree list
driver finished in 310 s; all rows passed
````

**Run 2 output, row 24 only (from `entered` to the stop)**

````
[row 23] PASS: theme viewer: renders, no console error
  entered: {'fs': True, 'last': False, 'page': '01 / 110', 'pending': 0, 'revealed': 0}
[row 24] PASS: present mode entered (fullscreen)
  press 1: page -> {'fs': True, 'last': False, 'page': '2 / 110', 'pending': 0, 'revealed': 0}
  press 3: page -> {'fs': True, 'last': False, 'page': '3 / 110', 'pending': 0, 'revealed': 0}
  press 4: page -> {'fs': True, 'last': False, 'page': '05 / 110', 'pending': 0, 'revealed': 0}
  press 5: page -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 6, 'revealed': 0}
  press 6: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 5, 'revealed': 1}
  press 7: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 4, 'revealed': 2}
  press 8: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 3, 'revealed': 3}
  press 9: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 2, 'revealed': 4}
  press 10: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 1, 'revealed': 5}
  press 11: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 0, 'revealed': 6}
  press 12: step -> {'fs': True, 'last': False, 'page': '6 / 110', 'pending': 5, 'revealed': 6}
  press 13: page -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 4, 'revealed': 1}
  press 14: step -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 3, 'revealed': 2}
  press 15: step -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 2, 'revealed': 3}
  press 16: step -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 1, 'revealed': 4}
  press 17: step -> {'fs': True, 'last': False, 'page': '7 / 110', 'pending': 0, 'revealed': 5}
  press 19: page -> {'fs': True, 'last': False, 'page': '9 / 110', 'pending': 0, 'revealed': 0}
  press 21: page -> {'fs': True, 'last': False, 'page': '11 / 110', 'pending': 0, 'revealed': 0}
  press 22: page -> {'fs': True, 'last': False, 'page': '12 / 110', 'pending': 0, 'revealed': 0}
  press 23: step -> {'fs': True, 'last': False, 'page': '12 / 110', 'pending': 9, 'revealed': 0}
  press 24: page -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 8, 'revealed': 1}
  press 25: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 7, 'revealed': 2}
  press 26: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 6, 'revealed': 3}
  press 27: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 5, 'revealed': 4}
  press 28: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 4, 'revealed': 5}
  press 29: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 3, 'revealed': 6}
  press 30: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 2, 'revealed': 7}
  press 31: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 1, 'revealed': 8}
  press 32: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 0, 'revealed': 9}
  press 33: step -> {'fs': True, 'last': False, 'page': '13 / 110', 'pending': 4, 'revealed': 9}
  press 34: page -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 3, 'revealed': 1}
  press 35: step -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 2, 'revealed': 2}
  press 36: step -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 1, 'revealed': 3}
  press 37: step -> {'fs': True, 'last': False, 'page': '14 / 110', 'pending': 0, 'revealed': 4}
  press 39: page -> {'fs': True, 'last': False, 'page': '15 / 110', 'pending': 0, 'revealed': 0}
  press 40: page -> {'fs': True, 'last': False, 'page': '16 / 110', 'pending': 0, 'revealed': 0}
  press 41: page -> {'fs': True, 'last': False, 'page': '17 / 110', 'pending': 4, 'revealed': 0}
  press 42: page -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 3, 'revealed': 1}
  press 43: step -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 2, 'revealed': 2}
  press 44: step -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 1, 'revealed': 3}
  press 45: step -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 0, 'revealed': 4}
  press 46: step -> {'fs': True, 'last': False, 'page': '18 / 110', 'pending': 1, 'revealed': 4}
  press 47: page -> {'fs': True, 'last': False, 'page': '19 / 110', 'pending': 0, 'revealed': 1}
  press 48: page -> {'fs': True, 'last': False, 'page': '20 / 110', 'pending': 0, 'revealed': 1}
  press 49: step -> {'fs': True, 'last': False, 'page': '20 / 110', 'pending': 0, 'revealed': 0}
  press 50: page -> {'fs': True, 'last': False, 'page': '21 / 110', 'pending': 0, 'revealed': 0}
  press 51: page -> {'fs': True, 'last': False, 'page': '23 / 110', 'pending': 0, 'revealed': 0}
  press 53: page -> {'fs': True, 'last': False, 'page': '25 / 110', 'pending': 0, 'revealed': 0}
  press 55: page -> {'fs': True, 'last': False, 'page': '27 / 110', 'pending': 0, 'revealed': 0}
  press 57: page -> {'fs': True, 'last': False, 'page': '28 / 110', 'pending': 0, 'revealed': 0}
  press 58: page -> {'fs': True, 'last': False, 'page': '29 / 110', 'pending': 0, 'revealed': 0}
  press 59: page -> {'fs': True, 'last': False, 'page': '30 / 110', 'pending': 0, 'revealed': 0}
  press 60: page -> {'fs': True, 'last': False, 'page': '31 / 110', 'pending': 0, 'revealed': 0}
  press 61: page -> {'fs': True, 'last': False, 'page': '32 / 110', 'pending': 0, 'revealed': 0}
  press 62: page -> {'fs': True, 'last': False, 'page': '33 / 110', 'pending': 0, 'revealed': 0}
  press 63: page -> {'fs': True, 'last': False, 'page': '34 / 110', 'pending': 0, 'revealed': 0}
  press 64: page -> {'fs': True, 'last': False, 'page': '35 / 110', 'pending': 0, 'revealed': 0}
  press 65: page -> {'fs': True, 'last': False, 'page': '36 / 110', 'pending': 0, 'revealed': 0}
  press 66: page -> {'fs': True, 'last': False, 'page': '37 / 110', 'pending': 0, 'revealed': 0}
  press 67: page -> {'fs': True, 'last': False, 'page': '38 / 110', 'pending': 0, 'revealed': 0}
  press 68: page -> {'fs': True, 'last': False, 'page': '39 / 110', 'pending': 0, 'revealed': 0}
  press 69: page -> {'fs': True, 'last': False, 'page': '40 / 110', 'pending': 0, 'revealed': 0}
  press 70: page -> {'fs': True, 'last': False, 'page': '41 / 110', 'pending': 0, 'revealed': 0}
  press 71: page -> {'fs': True, 'last': False, 'page': '42 / 110', 'pending': 0, 'revealed': 0}
  press 72: page -> {'fs': True, 'last': False, 'page': '43 / 110', 'pending': 0, 'revealed': 0}
  press 73: page -> {'fs': True, 'last': False, 'page': '44 / 110', 'pending': 0, 'revealed': 0}
  press 74: page -> {'fs': True, 'last': False, 'page': '45 / 110', 'pending': 0, 'revealed': 0}
  press 75: page -> {'fs': True, 'last': False, 'page': '47 / 110', 'pending': 0, 'revealed': 0}
  press 76: page -> {'fs': True, 'last': False, 'page': '48 / 110', 'pending': 0, 'revealed': 0}
  press 78: page -> {'fs': True, 'last': False, 'page': '50 / 110', 'pending': 0, 'revealed': 0}
  press 80: page -> {'fs': True, 'last': False, 'page': '51 / 110', 'pending': 0, 'revealed': 0}
  press 81: page -> {'fs': True, 'last': False, 'page': '52 / 110', 'pending': 0, 'revealed': 0}
  press 82: page -> {'fs': True, 'last': False, 'page': '53 / 110', 'pending': 0, 'revealed': 0}
  press 83: page -> {'fs': True, 'last': False, 'page': '54 / 110', 'pending': 0, 'revealed': 0}
  press 84: page -> {'fs': True, 'last': False, 'page': '55 / 110', 'pending': 0, 'revealed': 0}
  press 85: page -> {'fs': True, 'last': False, 'page': '56 / 110', 'pending': 0, 'revealed': 0}
  press 86: page -> {'fs': True, 'last': False, 'page': '57 / 110', 'pending': 0, 'revealed': 0}
  press 87: page -> {'fs': True, 'last': False, 'page': '58 / 110', 'pending': 0, 'revealed': 0}
  press 88: page -> {'fs': True, 'last': False, 'page': '59 / 110', 'pending': 0, 'revealed': 0}
  press 89: page -> {'fs': True, 'last': False, 'page': '60 / 110', 'pending': 0, 'revealed': 0}
  press 90: page -> {'fs': True, 'last': False, 'page': '61 / 110', 'pending': 0, 'revealed': 0}
  press 91: page -> {'fs': True, 'last': False, 'page': '62 / 110', 'pending': 0, 'revealed': 0}
  press 92: page -> {'fs': True, 'last': False, 'page': '63 / 110', 'pending': 0, 'revealed': 0}
  press 93: page -> {'fs': True, 'last': False, 'page': '64 / 110', 'pending': 0, 'revealed': 0}
  press 94: page -> {'fs': True, 'last': False, 'page': '65 / 110', 'pending': 0, 'revealed': 0}
  press 95: page -> {'fs': True, 'last': False, 'page': '67 / 110', 'pending': 0, 'revealed': 0}
  press 97: page -> {'fs': True, 'last': False, 'page': '69 / 110', 'pending': 0, 'revealed': 0}
  press 99: page -> {'fs': True, 'last': False, 'page': '71 / 110', 'pending': 0, 'revealed': 0}
  press 101: page -> {'fs': True, 'last': False, 'page': '72 / 110', 'pending': 0, 'revealed': 0}
  press 102: page -> {'fs': True, 'last': False, 'page': '73 / 110', 'pending': 0, 'revealed': 0}
  press 103: page -> {'fs': True, 'last': False, 'page': '74 / 110', 'pending': 0, 'revealed': 0}
  press 104: page -> {'fs': True, 'last': False, 'page': '75 / 110', 'pending': 0, 'revealed': 0}
  press 105: page -> {'fs': True, 'last': False, 'page': '76 / 110', 'pending': 0, 'revealed': 0}
  press 106: page -> {'fs': True, 'last': False, 'page': '77 / 110', 'pending': 0, 'revealed': 0}
  press 107: page -> {'fs': True, 'last': False, 'page': '78 / 110', 'pending': 0, 'revealed': 0}
  press 108: page -> {'fs': True, 'last': False, 'page': '79 / 110', 'pending': 0, 'revealed': 0}
  press 109: page -> {'fs': True, 'last': False, 'page': '80 / 110', 'pending': 0, 'revealed': 0}
  press 110: page -> {'fs': True, 'last': False, 'page': '81 / 110', 'pending': 0, 'revealed': 0}
  press 111: page -> {'fs': True, 'last': False, 'page': '83 / 110', 'pending': 0, 'revealed': 0}
  press 113: page -> {'fs': True, 'last': False, 'page': '84 / 110', 'pending': 0, 'revealed': 0}
  press 114: page -> {'fs': True, 'last': False, 'page': '86 / 110', 'pending': 0, 'revealed': 0}
  press 116: page -> {'fs': True, 'last': False, 'page': '87 / 110', 'pending': 0, 'revealed': 0}
  press 117: page -> {'fs': True, 'last': False, 'page': '88 / 110', 'pending': 0, 'revealed': 0}
  press 118: page -> {'fs': True, 'last': False, 'page': '89 / 110', 'pending': 0, 'revealed': 0}
  press 119: page -> {'fs': True, 'last': False, 'page': '90 / 110', 'pending': 0, 'revealed': 0}
  press 120: page -> {'fs': True, 'last': False, 'page': '91 / 110', 'pending': 0, 'revealed': 0}
  press 121: page -> {'fs': True, 'last': False, 'page': '92 / 110', 'pending': 0, 'revealed': 0}
  press 122: page -> {'fs': True, 'last': False, 'page': '93 / 110', 'pending': 0, 'revealed': 0}
  press 123: page -> {'fs': True, 'last': False, 'page': '94 / 110', 'pending': 0, 'revealed': 0}
  press 124: page -> {'fs': True, 'last': False, 'page': '95 / 110', 'pending': 0, 'revealed': 0}
  press 125: page -> {'fs': True, 'last': False, 'page': '96 / 110', 'pending': 0, 'revealed': 0}
  press 126: page -> {'fs': True, 'last': False, 'page': '97 / 110', 'pending': 0, 'revealed': 0}
  press 127: page -> {'fs': True, 'last': False, 'page': '98 / 110', 'pending': 0, 'revealed': 0}
  press 128: page -> {'fs': True, 'last': False, 'page': '100 / 110', 'pending': 0, 'revealed': 0}
  press 130: page -> {'fs': True, 'last': False, 'page': '101 / 110', 'pending': 0, 'revealed': 0}
  press 131: page -> {'fs': True, 'last': False, 'page': '103 / 110', 'pending': 0, 'revealed': 0}
  press 133: page -> {'fs': True, 'last': False, 'page': '104 / 110', 'pending': 0, 'revealed': 0}
  press 134: page -> {'fs': True, 'last': False, 'page': '106 / 110', 'pending': 0, 'revealed': 0}
  press 136: page -> {'fs': True, 'last': False, 'page': '107 / 110', 'pending': 0, 'revealed': 0}
  press 137: page -> {'fs': True, 'last': False, 'page': '109 / 110', 'pending': 0, 'revealed': 0}
  press 139: page -> {'fs': True, 'last': True, 'page': '110 / 110', 'pending': 0, 'revealed': 0}
  presses=142; step advances=29; final={'fs': True, 'last': True, 'page': '110 / 110', 'pending': 0, 'revealed': 0}
[row 24] FAIL: stepped pages were seen with pending steps turning revealed on a press
STOPPED: Stop: row 24: stepped pages were seen with pending steps turning revealed on a press
--- stopped dev (working checkout, browser rows) (exit 0)
````

**W1 `pnpm add @open-slide/core@2.6.0` output**

````
✓ Lockfile passes supply-chain policies (verified 51d ago)

   ╭───────────────────────────────────────────────╮
   │                                               │
   │     Update available! 11.14.0 → 12.29.0.      │
   │     Changelog: https://pnpm.io/v/12.29.0      │
   │   To update, run: corepack use pnpm@12.29.0   │
   │                                               │
   ╰───────────────────────────────────────────────╯

Progress: resolved 1, reused 0, downloaded 0, added 0
Progress: resolved 33, reused 28, downloaded 3, added 0
Progress: resolved 147, reused 87, downloaded 11, added 0
Packages: +122
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Progress: resolved 169, reused 109, downloaded 13, added 121
Progress: resolved 169, reused 109, downloaded 13, added 122, done

dependencies:
+ @open-slide/core 2.6.0
+ react 19.3.0 (19.3.1 is available)
+ react-dom 19.3.0 (19.3.1 is available)

devDependencies:
+ @types/react 19.3.0 (19.3.3 is available)
+ @types/react-dom 19.3.0

Done in 3.4s using pnpm v11.14.0
````

**Row 19 base copy `pnpm install --frozen-lockfile` output**

````
✓ Lockfile passes supply-chain policies (verified 2m ago)
Lockfile is up to date, resolution step is skipped
Progress: resolved 1, reused 0, downloaded 0, added 0
Packages: +122
++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
Progress: resolved 122, reused 122, downloaded 0, added 122, done

dependencies:
+ @open-slide/core 2.6.0
+ react 19.3.0
+ react-dom 19.3.0

devDependencies:
+ @types/react 19.3.0
+ @types/react-dom 19.3.0

Done in 1.3s using pnpm v11.14.0
````

### 2026-12-13 — Rows 35–36 on the final HEAD

Run on `c14e385`, with `git status --porcelain` empty, after every other record was committed. Under
the stage-6 ruling (`traceability.md`, "Ruling during T-0010"), the later commit that adds this
Comment changes only this ticket file and so counts as `c14e385`.

| # | Matrix | Measured | Result |
|---|---|---|---|
| 35 | M34 | 13 paths in `git diff --name-only <B0> HEAD`, all allowed (checker source and output below) | pass |
| 36 | M8 | `verify-project.py` PASS, exit 0; `scripts/` unit tests: 346 run, OK, exit 0 | pass |

With this, every row of the approved test plan has a latest result equal to its Expected: rows 1–9
and 12–20 from the first run, rows 10–11 and 21–34 from the driver's run 3, rows 35–36 here.

**Allowed-path checker (`m34.py`)**

````python
# Row 35 (M34): every path in `git diff --name-only <B0> HEAD` is an allowed path (traceability "Allowed paths").
# Run from the repository root.
import subprocess
B0 = "a43482af0b264121b645748d6fb948f7b171605a"
FILES = {"package.json", "pnpm-lock.yaml", "open-slide.config.ts", "AGENTS.md", "docs/README.md",
         "docs/adr/0010-open-slide-upgrade-switches.md"}
PREFIXES = tuple(f".agents/skills/{n}/" for n in
                 ("apply-comments", "create-slide", "create-theme", "current-slide", "slide-authoring")) + (
    ".proj.tickets/0008-open-slide-2-6-upgrade/", ".proj.specs/0008-open-slide-2-6-upgrade/")
print("HEAD", subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip())
paths = subprocess.check_output(["git", "diff", "--name-only", B0, "HEAD"], text=True).split("\n")
paths = [p for p in paths if p]
bad = [p for p in paths if not (p in FILES or p.startswith(PREFIXES))]
for p in paths:
    print(("allowed     " if p not in bad else "NOT ALLOWED ") + p)
print(f"{len(paths)} paths; not allowed: {len(bad)} -> {'PASS' if not bad else 'FAIL'}")
````

**Output**

````
$ git status --porcelain
(end of status)
$ python3 -I m34.py
HEAD c14e385f3bdc9942cb1f6434ac75a366ace8feb5
allowed     .agents/skills/create-theme/SKILL.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
allowed     open-slide.config.ts
allowed     package.json
allowed     pnpm-lock.yaml
13 paths; not allowed: 0 -> PASS
exit 0
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
exit 0
$ python3 -m unittest discover -s scripts -p 'test_*.py'
----------------------------------------------------------------------
Ran 346 tests in 9.851s

OK
exit 
(the 'exit' line above is empty because the shell is zsh, which has no PIPESTATUS; re-run without a pipe:)
$ python3 -m unittest discover -s scripts -p 'test_*.py' > /dev/null 2>&1; echo exit $?
exit 0
````

### 2026-12-13 — Stage 6 round 2 and plan A

The second stage-6 review (both axes, on `e1ff969..72f7ca4`) found no defect in the change and found
the remediation's records weaker than the rules. Medium findings: the three approvals during T-0010
("採用 A", "照方案進行", "修正後重跑") were recorded without the commit that holds what was approved,
and the changed checks of rows 22, 24, 26 and 27 were never written into this table; the driver
source recorded as "as run in run 3" differs from the file that ran (the path masking applied to the
record rewrote one regular expression into invalid Python; the file that ran is unchanged); row 24
checked a global reveal count; run 3 reused a browser session name whose run-2 session was never
closed, so a fresh profile is not shown; row 26's accessibility-tree check had no positive control;
rows 30 and 32 did not assert slide content; rows 12–20 had no recorded commands for the control
runs. Low findings included wording in revision 5, the self-check row, the Definitions entry not
carrying the rule, this ticket's Context naming revision 4, and local environment details and slide
text in the evidence.

The parent put plan A to the repository owner: write the amended rows into this table and the driver
into `.proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/`, commit them, and have the owner
approve that commit before anything runs; run rows 10–34 once with that driver, including the switch
and base copies; correct the wording findings; run M8 and M34 last on the final HEAD. The question
was: "要採用方案 A 嗎？" The owner answered: "採用方案 A". The wording corrections are in the commit
that adds this Comment (traceability and spec revision 6, this ticket's Context).

### 2026-12-13 — Test plan table, revision 2 (rows 10–34; awaiting the repository owner's approval)

Rows 1–9 stand as approved and recorded. Rows 10–34 below replace their earlier Check column and
make each Expected explicit; every Expected keeps the meaning of the approved table and of its
matrix row. Rows 35–36 run afterwards as approved, on the final HEAD under the rule in
`traceability.md` ("Ruling during T-0010"), with row 35 also checking this ticket's own scope.

**Harness.** All of rows 10–34 run in one invocation of
`.proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py` (sha256
`88047342cabffe827712d27475575e5e6dd310ff979273ff1363a1702d3f6280`), on the committed, clean
ticket branch, as `python3 -I driver.py <repo> <tmp>` with `<tmp>` an empty directory outside the
repository, Node 22.22.3 / pnpm 11.14.0 and agent-browser 0.29.1. The file that runs is the committed
file; its sha256 is printed first in the output and must equal the value above. The driver:

- prints every shell command exactly as run, with stdout and stderr in one stream and its exit code;
  every command in a scratch copy is one invocation starting `cd "<tmp>/<copy>" &&`, and the control
  runs and the filter add the `test "$(git rev-parse --show-toplevel)" = "<tmp>/<copy>" &&` guard in
  the same invocation;
- starts and stops every server itself, prints the caller's `OPEN_SLIDE_MANAGED_CORE` and `OSD_BASE`
  and the startup output, reads the port from it, and after stopping checks the port refuses;
- opens each origin (dev `:5173`, scaffold copy `:5180`, preview) in its own agent-browser session:
  it first closes any session of that name, launches with a new empty profile directory and shows the
  browser wrote into it, sets 1440×900, picks English in the language menu and reads back the menu's
  checked item, and stops if either is not as set;
- treats an agent-browser command that exits non-zero, an `eval` that does not return JSON, a missing
  page indicator, or a state that does not settle within 9 s as a stop;
- stops at the first check that differs from Expected, stops its servers and sessions, and exits 1.

Its output is written to `reports/T-0010/run.log` with local paths replaced by `<repo>`, `<tmp>` and
`~`; the log prints no slide text and lists no worktree other than the scratch copies.

| # | Matrix | Check (driver) | Expected |
|---|---|---|---|
| 10 | M10 | working checkout, `pnpm dev`; `GET /__agent/status` | `200`; JSON `enabled: false`, `providers: []` |
| 11 | M18 | working checkout, `pnpm dev` with `OSD_BASE=/x/` in the caller only; `GET /` | `200`; full body recorded |
| 12 | M4 | switch copy: `node -v && pnpm -v && pnpm install --frozen-lockfile` | Node 22.x, pnpm 11; exit 0; no `Ignored build scripts` |
| 13 | M5 | switch copy: `pnpm exec open-slide sync:skills --dry-run` | the five managed skills `(unchanged)`; `0 added, 0 updated, 5 unchanged` |
| 14 | M11 | switch copy, `pnpm dev`: `GET /__agent/sessions`; `POST /__agent/install` `{"provider":"claude"}` | each `404`, `{"error":"agent panel disabled"}` |
| 15 | M15 (1) | switch copy, guarded `env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev`; `GET /__update-check` | `200`; `latest` a version string |
| 16 | M14 | switch copy, `pnpm dev`; `GET /__update-check` | `200`; `latest: null`, `outdated: false` |
| 17 | M16 | same server; `POST /__update-package`; then `git status --porcelain` in the copy | `409`; status empty |
| 18 | M15 (2) | control run again, after row 17; copy removed afterwards | as row 15. Rows 15 and 18 both valid, or AC4 is not judged |
| 19 | M19 | base copy: install; `OSD_BASE=/x/ pnpm build`, then `pnpm build`; root-relative `src`/`href` of `dist/index.html` | at least one; all start with `/x/`, then none does |
| 20 | M20 | working checkout: `pnpm build` | exit 0 |
| — | switch gate | rows 10, 14–18 passed in this run | otherwise rows 21–26 do not run |
| 21 | M36 | dev: `/`; links of the form `/s/<id>` | exactly the three decks; no error element; no console error |
| 22 | M21 | walk each deck; on every page: `Notes page N/M`, `<main>` size, text length, media count | pages 1..M in order, each once; on every page `<main>` has a non-zero size and text or media, and no error element; no console error per deck. Page counts kept for row 25 |
| 23 | M22 | `/themes` card; then walk `/themes/fhsh-isiphs-universal` | card listed with ≥1 swatch outside its preview; viewer pages 01..NN in order, each with preview text and no error element; no console error |
| 24 | M23 | present mode on `ctf-competition-practice`; right arrow until three presses change nothing; state = fullscreen, URL `p`, player counters (all equal), counts of `revealed`/`pending` steps; a state is taken when two samples 0.3 s apart agree | enters fullscreen on page 1; a press on the same page raises `revealed` and lowers `pending`; a press that changes page moves one page forward and leaves the old page with `pending` 0; at least one page is entered with pending steps (positive control) and each such page gets at least one reveal; ends on M/M with URL `p` = M and `pending` 0; Escape leaves fullscreen; no console error |
| 25 | M30 | per deck: replace `window.print` as M30 states; ⌘K, type `Export as PDF`, check it is the selected option, Enter | stored frame count equals row 22's page count; no console error |
| 26 | M12 | `getting-started` page 1: accessibility tree before opening; open the agent toolbar button; tree and panel; close; tree and close-button box | before: tree non-empty without the panel; open: tree holds `Connect an agent` and `Close agent panel` (positive control); panel holds `The agent panel is disabled in open-slide.config.ts.`, no `Connect` button, no provider name, no input; after closing: tree non-empty without either string, close button not visible; no console error |
| 27 | M24 | scaffold copy: install; `pnpm new:deck m24-check`; `pnpm dev --port 5180`; page 1 | page 1 shows its slide (as row 22); no console error |
| 28 | M32 | insert `const broken = ;` after the last import; then restore the file and reload | `[data-osd-slide-error]` appears; sha256 identical after restoring; page 1 shows its slide; no console error; copy removed |
| 29 | M27 | public copy: install; guarded filter under `bash -eo pipefail` with `GITHUB_OUTPUT`; `OSD_BASE=/ pnpm build`; `cp`; `ls -d slides/*/`; `grep -rF -l` per title | only `slides/ctf-competition-practice/`; public title found (control); each private title: exit 1, no file |
| 30 | M25 | preview: `/` links; `/s/ctf-competition-practice` slide; its embed, counters before and after the right arrow | links exactly the public deck; the deck shows its slide; embed on page 1, then page 2 of the same total; no console error on each |
| 31 | M26 | `/s/<private>/embed` for both, text read 10 s after load | neither private title |
| 32 | M31 | `/themes`; `/themes/fhsh-isiphs-universal` | `/themes` lists the theme card, no private title; the theme page has preview text and names the public deck (control), no private title; the path `slides/fhsh-isiphs-demo/index.tsx` may show (S3); no console error on each |
| 33 | M29 | `git diff <B0> HEAD -- slides/`; `git status --porcelain -- slides/` | both empty |
| 34 | M37 | `git worktree list --porcelain` | no worktree under `<tmp>` |

Rows 35–36 as approved, with one addition to row 35: `git diff --name-only <B> HEAD` lists only this
ticket's Deliverable files (`package.json`, `pnpm-lock.yaml`, `open-slide.config.ts`, files under the
five managed skills, this ticket file, and files under `.proj.specs/0008-open-slide-2-6-upgrade/`).

### 2026-12-13 — Test plan table, revision 2: approval

Commit holding the approved table and driver: `e0b9c32e5bf72205477f4b30cde6551448723897` (driver
sha256 `88047342cabffe827712d27475575e5e6dd310ff979273ff1363a1702d3f6280`). Question put to the
repository owner: "要核准 `e0b9c32` 的 test plan table 修訂 2 和 driver v4 嗎？" The owner answered:
"核准". Nothing ran with the driver before this approval; a probe of the player counter selectors on
the dev server judged no row.

### 2026-12-13 — Run 4 (driver v4) stopped; driver v5 (awaiting approval)

Run 4 ran the approved driver v4 (sha256 `88047342…6280`) on `56529c0`. Rows 10–26 passed (switch
gate met; on the dev origin the harness showed the earlier session closed, 16 profile entries
written after launch, language menu `["English"]`, viewport `1440x900`). It stopped before row 27:
launching the scaffold origin's session printed `⚠ --profile ignored: daemon already running`, then
failed to connect. The driver stopped as designed, but left the scaffold copy in place; the parent
removed it (`git worktree remove --force`), and `git worktree list` holds no run-4 copy. Run 4's log
is kept with the evidence; no row is judged from it.

Cause, reproduced with a probe session that judged no row: right after `agent-browser close`, the
session stays in `agent-browser session list` for about 0.5–1 s (also when the closed session had
never been opened), and a launch with `--profile` inside that window is not given the new profile.

Driver v5 (`reports/T-0010/driver.py`, sha256
`e8f7c36956df0a175cf99edc02db22223a3fa9b1179b46c2770e25c9e9919757`) changes only the harness:

1. after closing a session, it waits until the name is absent from `agent-browser session list`
   (at most 15 s, else it stops) before launching;
2. a launch whose output contains `--profile ignored`, or that exits non-zero, is a stop;
3. on a stop it removes every scratch copy it created.

No Check or Expected of the test plan table, revision 2, changes. If approved, rows 10–34 run again
from the start with v5, so that every result comes from one run.

### 2026-12-13 — Driver v5: approval

Commit holding the approved driver: `279e393ff2a6414a5eb3117ae27d3f0aab96b959` (driver sha256
`e8f7c36956df0a175cf99edc02db22223a3fa9b1179b46c2770e25c9e9919757`). Question put to the
repository owner: "要核准 `279e393` 的 driver v5 嗎？" The owner answered: "核准". The test plan
table, revision 2, approved at `e0b9c32`, is unchanged.

### 2026-12-13 — Run 5 (driver v5): rows 10–34 measured

Run 5 ran the committed driver v5 on HEAD `636587f` (clean), with `<tmp>` empty and no open-slide
process before the run. Its first output line prints the driver's sha256,
`e8f7c36956df0a175cf99edc02db22223a3fa9b1179b46c2770e25c9e9919757`, equal to the approved value;
the same line still says "driver v4", a version string in `main()` that v5 did not update (the file
is v5). Result: 347 checks PASS, 0 FAIL, in 314 s; every server stopped with its port refusing
afterwards (9 of 9); no scratch copy left.

Evidence (in `.proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/`):

- `driver.py` — v5, sha256 `e8f7c369…9757`, the file that ran;
- `run.log` — run 5's complete output, sha256
  `e873d05c9621a580822667b0cb8f0e74d6fd148028850868baa62208b8ff8225`, 1307 lines; the results below
  come from it;
- `run4-stopped.log` — run 4's output (driver v4, stopped before row 27), sha256
  `0d7b4a4980a38971e657e912f2cc4deab34582b25f0da9bd0229c6427218e334`, kept as a record; no row is
  judged from it.

| # | Matrix | Measured (run 5) | Result |
|---|---|---|---|
| 10 | M10 | `200`, `{"enabled":false,"packageManager":"","providers":[]}`; caller env had neither variable; port 5173 from startup output | pass |
| 11 | M18 | caller `OSD_BASE=/x/` only; `GET /` → `200`, full body logged | pass |
| 12 | M4 | switch copy: `v22.22.3`, `11.14.0`, frozen install exit 0, no `Ignored build scripts` | pass |
| 13 | M5 | five managed skills `(unchanged)`; `0 added, 0 updated, 5 unchanged` | pass |
| 14 | M11 | both requests `404`, `{"error":"agent panel disabled"}` | pass |
| 15 | M15 (1) | guarded control run: `latest` a version string — valid | pass |
| 16 | M14 | `200`, `latest: null`, `outdated: false` | pass |
| 17 | M16 | `409`; switch copy `git status --porcelain` empty | pass |
| 18 | M15 (2) | guarded control run: valid; switch copy removed | pass |
| 19 | M19 | base copy: `/x/` build, every root-relative attribute starts with `/x/`; unset, none does; copy removed | pass |
| 20 | M20 | working checkout `pnpm build` exit 0 | pass |
| — | switch gate | rows 10, 14–18 passed before row 21 (logged) | met |
| 21 | M36 | links exactly the three decks; no error element; no console error | pass |
| 22 | M21 | pages in order, each once, each with `<main>` sized and holding text or media, no error element: 110 / 8 / 13; no console error | pass |
| 23 | M22 | card listed, 6 swatches outside the preview; viewer 01→03, each with preview text; no console error | pass |
| 24 | M23 | fullscreen on page 1; 141 presses; pages entered with pending steps {6: 6, 7: 5, 13: 9, 14: 4, 18: 4, 19: 1}, each revealed by as many presses as it had steps; every page change one forward with the old page at pending 0; final 110/110, URL `p=110`, pending 0; Escape left fullscreen; no console error | pass |
| 25 | M30 | `Export as PDF` selected each time; print frames 110 / 8 / 13 equal row 22; no console error | pass |
| 26 | M12 | tree before: no panel; open: `Connect an agent` and `Close agent panel` in the tree; panel: disabled notice, only `Close agent panel`, 0 inputs, no provider; after closing: neither string in a non-empty tree, close button not visible; no console error | pass |
| 27 | M24 | scaffold copy on `:5180`, its own fresh session; page 1 of `m24-check` shows its slide; no console error | pass |
| 28 | M32 | `[data-osd-slide-error]` appeared; sha256 identical after restoring; page 1 shows its slide after reload; no console error; copy removed | pass |
| 29 | M27 | guarded filter `kept=1`; only `slides/ctf-competition-practice/`; public title found; both private titles exit 1 | pass |
| 30 | M25 | public home links only the public deck; the deck shows its slide; embed (1, 110) → (2, 110); no console error on each | pass |
| 31 | M26 | both private embeds, 10.0 s after load: `Slide not found: <id>` | pass |
| 32 | M31 | `/themes` lists the card, no private title; theme page has preview text and the public deck title, no private title; no console error on each | pass |
| 33 | M29 | both commands empty | pass |
| 34 | M37 | 12 worktrees, none under `<tmp>` | pass |

On every origin the harness preconditions held and are logged: the session name absent before
launch, launch with the new profile (no `--profile ignored`), language menu `["English"]`, viewport
`1440x900`. The next-themes message was seen once in 13 observation windows and not in 5; never
twice. These results replace every earlier result of rows 10–34; rows 1–9 stand as recorded; rows
35–36 run next on the commit that adds this record.

### 2026-12-13 — Rows 35–36 on the final HEAD (`9326f88`)

Run on `9326f88`, with `git status --porcelain` empty, after every other record was committed. Under
the final-HEAD rule (`traceability.md`, "Ruling during T-0010") the commit that adds this Comment
changes only this ticket file and counts as `9326f88`. The script below ran as
`python3 -I <script>` from the repository root; its source is recorded unmodified, and it lives
outside the repository so that this commit changes only the ticket file.

| # | Matrix | Measured | Result |
|---|---|---|---|
| 35 | M34 | `<B0>..HEAD`: 16 paths, all epic allowed paths; `<B>..HEAD`: 11 paths, all within this ticket's Deliverable | pass |
| 36 | M8 | `verify-project.py` PASS, exit 0; `scripts/` unit tests OK, exit 0 | pass |

Every row of the approved test plan (rows 1–9 as first recorded; rows 10–34 from run 5 with the
approved driver v5 under the approved table revision 2; rows 35–36 here) now has a latest result
equal to its Expected. This table set replaces the coverage report table (R3).

**Script**

````python
# Rows 35 (M34) and 36 (M8) of T-0010, on the final HEAD. Run from the repository root: python3 -I <this file>
import subprocess

B0 = "a43482af0b264121b645748d6fb948f7b171605a"
B = "fde3940bc6fd734a6a914df9e072c6788bb272c4"
SKILLS = ("apply-comments", "create-slide", "create-theme", "current-slide", "slide-authoring")
SPEC_DIR = ".proj.specs/0008-open-slide-2-6-upgrade/"
TICKET_DIR = ".proj.tickets/0008-open-slide-2-6-upgrade/"
TICKET = TICKET_DIR + "T-0010-open-slide-2-6-upgrade.md"
# traceability.md "Allowed paths" (the epic)
EPIC_FILES = {"package.json", "pnpm-lock.yaml", "open-slide.config.ts", "AGENTS.md", "docs/README.md",
              "docs/adr/0010-open-slide-upgrade-switches.md"}
EPIC_PREFIXES = tuple(f".agents/skills/{n}/" for n in SKILLS) + (TICKET_DIR, SPEC_DIR)
# this ticket's Deliverable (test plan revision 2, row 35)
TICKET_FILES = {"package.json", "pnpm-lock.yaml", "open-slide.config.ts", TICKET}
TICKET_PREFIXES = tuple(f".agents/skills/{n}/" for n in SKILLS) + (SPEC_DIR,)


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


def judge(label, paths, files, prefixes):
    bad = [p for p in paths if not (p in files or p.startswith(prefixes))]
    for p in paths:
        print(("  allowed     " if p not in bad else "  NOT ALLOWED ") + p)
    print(f"{label}: {len(paths)} paths, {len(bad)} not allowed -> {'PASS' if not bad else 'FAIL'}")
    return not bad


print("HEAD", git("rev-parse", "HEAD").strip())
status = git("status", "--porcelain")
print("git status --porcelain:", repr(status))
ok = status == ""
names = lambda base: [p for p in git("diff", "--name-only", base, "HEAD").split("\n") if p]
print("$ git diff --name-only <B0> HEAD")
ok &= judge("row 35 (M34) epic allowed paths, B0..HEAD", names(B0), EPIC_FILES, EPIC_PREFIXES)
print("$ git diff --name-only <B> HEAD")
ok &= judge("row 35 this ticket's Deliverable, B..HEAD", names(B), TICKET_FILES, TICKET_PREFIXES)
for cmd in (["python3", "scripts/verify-project.py"],
            ["python3", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"]):
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"$ {' '.join(cmd)}\n{(r.stdout + r.stderr).rstrip()}\n(exit {r.returncode})")
    ok &= r.returncode == 0
print("row 36 (M8) and row 35:", "PASS" if ok else "FAIL")
````

**Output (complete)**

````
HEAD 9326f88557fef2c3d3b93aac8117bf118246e86e
git status --porcelain: ''
$ git diff --name-only <B0> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 (M34) epic allowed paths, B0..HEAD: 16 paths, 0 not allowed -> PASS
$ git diff --name-only <B> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 this ticket's Deliverable, B..HEAD: 11 paths, 0 not allowed -> PASS
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 9.811s

OK
(exit 0)
row 36 (M8) and row 35: PASS
````

### 2026-12-13 — Stage 6 round 3 and ruling A (records only)

The third stage-6 review (both axes, same prompt as round 2, on `72f7ca4..adff3d3`) found no defect
in the change and confirmed the approval order (table revision 2 and driver v4 committed in
`e0b9c32`, approved in `56529c0`, run 4 on `56529c0`; driver v5 committed in `279e393`, approved in
`636587f`, run 5 on `636587f`). It found record contradictions and remaining evidence gaps. The parent
judged that the measured outcome has been the same in runs 1, 3 and 5 and that each round raised the
level of detail asked for, and put three options to the repository owner: A, correct the records,
remove personal and local-environment details from this ticket, list the remaining evidence gaps as
known limitations for the owner to rule on item by item, and re-run rows 35–36 on the new HEAD; B, a
driver v6 and a fourth review; C, stop. The question was: "要採用 A 嗎？" The owner answered: "採用 A".

**Table revision 2, amendment 1 (the driver pin).** The table's Harness paragraph pins the driver's
sha256 to v4 (`88047342…6280`). Driver v5, approved by the owner at `279e393`, replaced that file;
the v5 approval Comment said the table was unchanged, which was wrong for this pin. Under ruling A
the pin reads: the committed `reports/T-0010/driver.py` at `279e393` and later, sha256
`e8f7c36956df0a175cf99edc02db22223a3fa9b1179b46c2770e25c9e9919757`, together with v5's three
additional stop conditions recorded in "Run 4 (driver v4) stopped; driver v5". Run 5 printed that
value. No Check or Expected changes.

**Surface of each row** (hard rule 4; the column revision 2 left out):

| Rows | Surface |
|---|---|
| 1–9 | file and Git (row 9 also reads `node_modules`) |
| 10, 11, 14–18 | HTTP against the dev server (curl) |
| 12, 13, 19, 20 | CLI (`pnpm`, `node`; row 19 also reads `dist/index.html`) |
| 21–26 | browser against the dev server in the working checkout |
| 27, 28 | CLI and browser in the scaffold copy (row 28 also edits a file there) |
| 29 | CLI and files of the public build |
| 30–32 | browser against `pnpm preview` of the public build |
| 33–35 | Git |
| 36 | CLI (`verify-project.py`, unit tests) |

**Corrections** (earlier text kept as written):

- Table revision 2 said the log "prints no slide text". It prints no slide content, but row 29's
  `grep` commands print the three deck titles, the private ones included, as the check requires.
- It said the driver "prints every shell command exactly as run". The commands run through `run()`
  and `http()` are; `git worktree list --porcelain` is printed as a count by design, and the
  `git show`, `git rev-parse`, `pgrep` and agent-browser calls are not printed as commands.
- The first rows 35–36 Comment (commit `72f7ca4`) said zsh has no `PIPESTATUS`; zsh has
  `$pipestatus` instead. Commit `279e393`'s subject says 「競態」, meaning a race condition.
- The run-4 cause was reproduced with two probe sessions that judged no row. Commands and output:

```
$ agent-browser --profile <tmp>/pp/a open about:blank   (session probe2)
$ agent-browser session list            ->  Active sessions: default, → probe2
$ agent-browser close                   ->  ✓ Browser closed
$ agent-browser session list            ->  Active sessions: default, → probe2
$ agent-browser --profile <tmp>/pp/b open about:blank
  ⚠ --profile ignored: daemon already running. Use 'agent-browser close' first to restart with new options.
  ✓ about:blank   (exit 0)
$ (poll) agent-browser session list     ->  probe2 gone after about 1 s
$ AGENT_BROWSER_SESSION=probe3 agent-browser close   (never opened)  ->  ✓ Browser closed
$ (poll) agent-browser session list     ->  probe3 listed, then gone after about 0.5 s
```

  The player-counter probe before table revision 2 read, on the dev server: embed `["01/110"]`, then
  `["02/110"]` after the right arrow; present mode `["01/110","1/110"]`, then `["02/110","2/110"]`
  and `?p=2`. It judged no row.
- Run 4's leftover scaffold copy was removed with `git worktree remove --force <tmp>/t0010-scaffold-copy`;
  `git worktree list --porcelain | grep -c run4/` then printed `0`.

**Redaction.** Under ruling A, slide text (per-page text from run 3, viewer and embed text, including
a speaker's name and biography from the public deck) and three `git worktree list` blocks naming
other local worktrees and branches were replaced in this file by `<redacted>` markers. The earlier
text remains in this branch's local commits; whether to rewrite them before pushing is the owner's
decision.

**Transitive dependencies, B0 → HEAD** (from `pnpm-lock.yaml`, `packages:`): 439 → 169 entries.
Added: `@rolldown/binding-wasm32-wasi@1.4.0`, `napi-windows-process-start-time@0.1.0` (a native
binding), `shipstyles@1.0.0`. Removed 236 names, among them `shadcn`, `@modelcontextprotocol/sdk`,
`express`, `hono`, `@hono/node-server`, `@dotenvx/dotenvx`, `ts-morph`, the `@babel/*` set,
`systeminformation` and `undici`. Changed 30, among them `vite` 8.3.4→8.4.2, `rolldown` and its
bindings 1.2.14→1.4.0, `@base-ui/react` 1.6.0→1.9.0, `emoji-picker-react` 4.19.1→5.1.4 (a major
version), `postcss` 8.5.30→8.5.34. AC1 governs direct dependencies only; this summary is for stage 7.

**Known limitations, for the owner's ruling item by item.** Each is a gap in how strongly a check
shows its result; in run 5 none of them changed an outcome.

| # | Limitation | Rows | Source |
|---|---|---|---|
| K1 | The public embed's check reads the player counters (1→2 of 110) but does not assert that slide content is drawn | 30 (M25) | round 3, Spec Missing 1 |
| K2 | "Shows its slide" measures `<main>`, which also holds editor chrome; no negative control shows a blank slide failing | 22, 27, 28, 30 | round 3, Spec Evidence 1 |
| K3 | A request recorded with status 0 would count as succeeded; page exceptions and `[role=alert]` have no positive control | 21–32 | round 3, Spec Evidence 2 |
| K4 | Row 12 checks `v22.` rather than 22.13 or later (measured v22.22.3) | 12 (M4) | round 3, Spec Evidence 3 |
| K5 | The fresh profile is shown by printed counts (0 entries before, 16–19 after) and by closing the session first, not asserted; first-load localStorage shows `open-slide:last-seen-version`, written by the app | 21–32 | round 3, Spec Evidence 4 |
| K6 | v5's wait for the session to leave `session list` does not check that command's exit code | 21–32 | round 3, Standards N8 |
| K7 | The theme viewer's position is the first `NN/NN` in the page text; its loop has no bound (a stuck viewer would hang, not pass) | 23 (M22) | round 3, Spec Evidence 5 |
| K8 | Step counts cover the whole document; after Escape the editor showed `revealed: 6`, not explained | 24 (M23) | round 3, Spec Evidence 6 |
| K9 | The `Connect` button check is an exact match; labelled variants are caught only by the provider-name check | 26 (M12) | round 3, Spec Evidence 7 |
| K10 | `pnpm build` in the base and public copies, which replaces `dist/` there, runs without the cwd guard | 19, 29 | round 3, Spec Evidence 9 |
| K11 | The control run is `exec env -u …`, one word more than the definition's text | 15, 18 | round 3, Spec Evidence 10 |
| K12 | The next-themes exclusion matches by prefix, so the same React text from another component would be excluded once per navigation; that it does not depend on either switch is read from source, not measured | 21–32 | rounds 2–3 (B17, 4-11) |
| K13 | Driver v4 and v5 were written and committed before their approval, as plan A set out; workflow stage 5 asks for approval before the affected test is written | 10–34 | round 3, Standards N12 |
| K14 | Revision 6's wording in `spec.en.md` and `traceability.md` (Definitions entry, self-check row) was not approved as committed text; the owner approved the rulings it records | — | round 3, Standards N11, Spec Missing 4 |
| K15 | Status stayed `review` while stage 5 re-ran rows under plan A | — | rounds 2–3 (B16) |
| K16 | The `dev` script needs a POSIX shell; the spec records this (Implementation Decisions) | — | rounds 1–3 (S4) |
| K17 | Rows 1–9 ran as one Python script equivalent to the approved commands (corrected earlier) | 1–9 | round 2 (4-12) |

### 2026-12-13 — Known limitations K1–K17: ruling

Commit holding the table: `8110713`. Question put to the repository owner through the question tool,
naming K1, K2, K3, K12, K13 and K14 and pointing to the full table: "T-0010 的已知限制 K1–K17（完整表在
票檔 commit 8110713 的「Known limitations」）：run 5 中沒有任何一項改變結果。要怎麼裁決？", with the
options "全部接受", "接受，但 K1 要補" and "逐項再討論". The owner answered: "全部接受". K1–K17 are
accepted as known limitations of T-0010's evidence; the driver does not change. Rows 35–36 run next on
the commit that adds this record.

### 2026-12-13 — Rows 35–36 on the final HEAD (`a5a8f77`)

`8110713` changed `traceability.md`, so rows 35–36 ran again, on `a5a8f77` with
`git status --porcelain` empty, after every other record was committed. The script is the one
recorded under "Rows 35–36 on the final HEAD (`9326f88`)", unchanged, run as `python3 -I <script>`
from the repository root (exit 0). The commit that adds this Comment changes only this ticket file
and counts as `a5a8f77`.

| # | Matrix | Measured | Result |
|---|---|---|---|
| 35 | M34 | `<B0>..HEAD`: 16 paths, all epic allowed paths; `<B>..HEAD`: 11 paths, all within this ticket's Deliverable | pass |
| 36 | M8 | `verify-project.py` PASS, exit 0; `scripts/` unit tests OK, exit 0 | pass |

Every row of the approved test plan now has a latest result equal to its Expected (rows 1–9 as first
recorded, rows 10–34 from run 5, rows 35–36 here), with K1–K17 accepted as known limitations.

**Output (complete)**

````
HEAD a5a8f7775fcd4cf1b8fa8670900077df79945f7d
git status --porcelain: ''
$ git diff --name-only <B0> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 (M34) epic allowed paths, B0..HEAD: 16 paths, 0 not allowed -> PASS
$ git diff --name-only <B> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 this ticket's Deliverable, B..HEAD: 11 paths, 0 not allowed -> PASS
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 9.932s

OK
(exit 0)
row 36 (M8) and row 35: PASS
````

### 2026-12-13 — Stage 7 security review

Report: [`review/security-T-0010.md`](../../.proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0010.md),
on B `fde3940` … HEAD `675ae44`, run with the project skill (not the built-in command): one
candidate `harness-reviewer` (11 candidates, no confidence threshold) and two independent
false-positive reviewers. Result: 0 confirmed findings introduced by this diff. One pre-existing
upstream issue, SEC-02 (cross-port localhost requests may pass the dev server's write guard through
`X-Forwarded-Host`; medium, confidence 0.8), on whose exploitability the two batches disagree; it is
put to the repository owner for triage. Rows 35–36 run again after the triage is recorded, because
this report adds a file outside the ticket.

### 2026-12-13 — Stage 7 triage

Question put to the repository owner: "SEC-02 要採用「記錄並轉成後續事項、不阻擋 T-0010」嗎？", with
the options to record it as a follow-up, to test it first, or to treat it as blocking. The owner
answered: "記錄並轉後續". SEC-02 does not block T-0010. The follow-ups (an upstream report, which is
an external publication and needs the owner's go-ahead; SEC-02 in epic 0008's close-out chain
analysis; whether to add a warning to AGENTS.md or ADR-0010, which needs a spec change; an optional
curl test in a scratch copy) are listed in the report's "Owner 分類". No finding is confirmed, so
stage 7 has nothing to fix. Rows 35–36 run next on the commit that adds this record.

### 2026-12-13 — Rows 35–36 on the final HEAD (`621d63e`)

Stage 7 added `review/security-T-0010.md`, so rows 35–36 ran again, on `621d63e` with
`git status --porcelain` empty, after every other record was committed. Same script as recorded under
"Rows 35–36 on the final HEAD (`9326f88`)", run as `python3 -I <script>` from the repository root
(exit 0). The commit that adds this Comment changes only this ticket file and counts as `621d63e`.

| # | Matrix | Measured | Result |
|---|---|---|---|
| 35 | M34 | `<B0>..HEAD`: 17 paths, all epic allowed paths; `<B>..HEAD`: 12 paths, all within this ticket's Deliverable | pass |
| 36 | M8 | `verify-project.py` PASS, exit 0; `scripts/` unit tests OK, exit 0 | pass |

**Output (complete)**

````
HEAD 621d63e9954c63dded8dfb2f001eec7705606b0a
git status --porcelain: ''
$ git diff --name-only <B0> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0010.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 (M34) epic allowed paths, B0..HEAD: 17 paths, 0 not allowed -> PASS
$ git diff --name-only <B> HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0010.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
row 35 this ticket's Deliverable, B..HEAD: 12 paths, 0 not allowed -> PASS
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 9.862s

OK
(exit 0)
row 36 (M8) and row 35: PASS
````

### 2026-12-13 — Stage 8: end-to-end, by surface

Question put to the repository owner: "要讓 stage 8 引用 run 5 的證據，在票檔補上依 surface 分類的
end-to-end 紀錄嗎？" The owner answered: "引用 run 5". Stage 8 therefore re-runs nothing: run 5
(`reports/T-0010/run.log`, sha256 `e873d05c…8225`, approved driver v5 on `636587f`) already exercised
the behaviour on the surfaces that run it. Line numbers below are `run.log`'s.

| Surface | What runs it | Rows (matrix) | ACs | Evidence in `run.log` |
|---|---|---|---|---|
| HTTP, dev server in the working checkout | `pnpm dev` on `:5173`, curl from the same machine, no `Origin` | 10 (M10), 11 (M18) | AC3, AC4 | start 8, 30; results 28, 99 |
| CLI, switch copy | `pnpm install --frozen-lockfile`, `sync:skills --dry-run` on Node 22.22.3 / pnpm 11.14.0 | 12 (M4), 13 (M5) | AC1, AC2 | 126, 137 |
| HTTP, switch copy | `pnpm dev` and the guarded control runs, curl | 14 (M11), 15/18 (M15), 16 (M14), 17 (M16) | AC3, AC4 | starts 138, 170, 191, 228; results 157–247 |
| CLI and built files, base copy | `OSD_BASE=/x/ pnpm build`, then `pnpm build`; `dist/index.html` | 19 (M19) | AC5 | 328–382 |
| CLI, working checkout | `pnpm build` | 20 (M20) | AC5 | 438 |
| — | switch gate | rows 10, 14–18 before any browser row | — | 439 |
| Browser (Chromium, agent-browser), dev UI in the working checkout | fresh profile, 1440×900, English | 21 (M36), 22 (M21), 23 (M22), 24 (M23), 25 (M30), 26 (M12) | AC3, AC6 | session 449–455; results 457–1064 |
| CLI and browser, scaffold copy dev UI on `:5180` | `pnpm new:deck`, an edited deck file, its own fresh profile | 27 (M24), 28 (M32) | AC6 | session 1111–1117; results 1119–1130 |
| CLI and built files, public copy | B0's filter under `bash -eo pipefail` with the guard, `OSD_BASE=/ pnpm build`, `grep` over `dist/` | 29 (M27) | AC7 | 1240–1252 |
| Browser, public build under `pnpm preview` | its own fresh profile | 30 (M25), 31 (M26), 32 (M31) | AC7 | session 1262–1268; results 1270–1292 |
| Git, working checkout | `git diff`, `git status`, `git worktree list` | 33 (M29), 34 (M37) | AC9 | 1304, 1306 |

Not covered by run 5 and covered elsewhere: rows 1–9 (file and Git; first run, recorded above) and
rows 35–36 (Git and CLI on the final HEAD `621d63e`). Not verified on any surface, by scope: the PDF
file that the operating system's print dialog writes (M30 stops at the print call), PPTX and HTML
export, Windows, and the open-slide desktop app. Known limitations K1–K17 (accepted) bound how
strongly some browser rows show their result.

### 2026-12-13 — Landed

PR #19 merged into `main` at 2026-12-13T05:08:55Z as merge commit
`3ea241e59f84061456d6cddd20328c31c96b7ca6`, head `5d903ac`, confirmed with `gh pr view 19`. The
repository owner asked "合併 PR #19" without naming a method; the parent used a merge commit, as for
PRs #15–#18, which keeps the commits this ticket's approvals and records cite. The tree of
`3ea241e` equals `5d903ac`'s (`git diff` prints nothing). `status` is now `done`.

This change is on its own branch, `specs/0008-open-slide-2-6-upgrade-t0010-landed` (from `3ea241e`),
at the owner's request ("開分支標記 done"): T-0011 is documentation-only and its scope item does not
allow this file, epic 0008's close-out has not started, and hard rule 1 gives T-0010 one ticket
branch, already used.

T-0011 is no longer blocked. Open for the repository owner, not part of this ticket: the SEC-02
follow-ups in `review/security-T-0010.md` ("Owner 分類"). After pulling `3ea241e`, stop every
running `pnpm dev`, run `pnpm install --frozen-lockfile`, and start it with `pnpm dev`.
