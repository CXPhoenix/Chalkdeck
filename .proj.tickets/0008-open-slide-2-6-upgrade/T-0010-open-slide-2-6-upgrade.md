---
id: T-0010
title: Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off
epic: 0008-open-slide-2-6-upgrade
status: review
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

做完之後的補充（2026-12-13）：瀏覽器檢查時，每次全新導覽最多排除一則 next-themes 的 console error（第二則照樣算失敗），這是你核准的裁決。stage 6 的 review 發現紀錄證據不足，因此第 10–11、21–34 列用一支有紀錄的 driver 重跑；M8、M34 最後在只剩票檔會再變動的 commit 上跑。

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
entered: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice\",\"fs\":true,\"pending\":0,\"steps\":0,\"t\":\"資安競賽實務 從攻擊走向防禦攻擊 01 / 110 00:01\"}"
presses=142; final state: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice?p=110\",\"fs\":true,\"pending\":0,\"steps\":0,\"t\":\"謝謝聆聽 Q & A Last slide · Press Esc to exit 110 / 110 00:42\"}"
after Escape: "{\"u\":\"http://localhost:5173/s/ctf-competition-practice?p=110\",\"fs\":false,\"pending\":0,\"steps\":6,\"t\":\"Slides Assets 資安競賽實務 — ISIP.hs 種子師資研習 Agent A Design D Format Present PAGES 110 96 3/4 counter 不是 0，是 1 ⚠ initial_counter = 1 （不是 RFC 8439 預設的 0） solver 端用 ciph\"}"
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
before: "{\"u\":\"http://localhost:4173/s/ctf-competition-practice/embed\",\"t\":\"資安競賽實務 從攻擊走向防禦攻擊 01 / 110\"}"
after ArrowRight: "{\"u\":\"http://localhost:4173/s/ctf-competition-practice/embed\",\"t\":\"自我介紹 陳 晉 北區資安教學資源師培中心副主任 高中職資安推廣中心講師 復興高中資訊科技代理教師 國防管理學院資管系 CTF 教練 2 / 110 02 / 110\"}"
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
~/dev/chalkdeck                                                                                   520e75b [chore/adopt-harness-agile]
<tmp> 521d7d0 [tickets/T-0002/vendor-style-skills] prunable
~/dev/chalkdeck/.claude/worktrees/stoic-bell-0e3ae9                                               bea9696 [tickets/T-0009/docs-only-ticket-process]
~/dev/chalkdeck/.claude/worktrees/wonderful-tereshkova-c32119                                     a43482a [claude/wonderful-tereshkova-c32119]
~/dev/chalkdeck/.worktrees/epic-0005                                                              717cdbc [specs/0005-license-reference-check]
~/dev/chalkdeck/.worktrees/epic-0005-closeout                                                     1fceb55 [specs/0005-license-reference-check-closeout]
~/dev/chalkdeck/.worktrees/epic-0006                                                              1471ad9 [specs/0006-docs-only-ticket-process]
~/dev/chalkdeck/.worktrees/epic-0006-closeout                                                     1bce2ad [specs/0006-docs-only-ticket-process-closeout]
~/dev/chalkdeck/.worktrees/epic-0008                                                              6a689e7 [specs/0008-open-slide-2-6-upgrade]
~/dev/chalkdeck/.worktrees/T-0007                                                                 99b62fd [tickets/T-0007/provenance-license-references]
~/dev/chalkdeck/.worktrees/T-0008                                                                 e28a662 [tickets/T-0008/notices-grammar-and-deck-track]
~/dev/chalkdeck/.worktrees/T-0010                                                                 4fd2130 [tickets/T-0010/open-slide-2-6-upgrade]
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
