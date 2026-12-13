# Traceability — 0008 open-slide 2.6.0 upgrade

Source of truth for scope. `spec.en.md` prose is derived from this file. The repository owner's
answers are quoted in `grill.md`; the stage-3 rulings are in `review/round-1.md` (R1–R4) and
`review/round-2.md` (S1–S4).

Revision 3 applies S1–S3 and the parent fixes for round 2. Under S4 it is self-checked and not
reviewed again. Row IDs are kept stable: a changed row keeps its ID, M17 stays withdrawn, new rows
start at M34. The disposition of every round-1 and round-2 finding is in the last two sections.

Revision 4 adds the stage-4 ruling (2026-12-12) and amends T4 under it; see "Stage-4 ruling".

Revision 5 adds the two rulings made during T-0010 (2026-12-13) and one self-check row; see
"Ruling during T-0010". They change the Console error definition, which the Renders definition
and so AC6 and AC7 depend on (one exclusion added, then narrowed), and when M8 and M34 run; no
AC, row or target text changes.

Revision 6 writes the console-error exclusion into the Definitions entry itself, so that entry is
the one rule; corrects the revision-5 self-check row; and records the third ruling during T-0010.

Glossary terms used here (`GLOSSARY.md`): Repository owner, Deck, Public deck, Allowlist, Theme,
Template work, Delivered deck.

## Definitions

**B0.** `a43482af0b264121b645748d6fb948f7b171605a`, `origin/main` after PR #17 (epic 0006
close-out) merged. Revision 3 was written against `71a9bab`. Under R2 the tickets open only after
epic 0006's T-0009 lands on `main`; it landed with PR #16 (`e2a96b3`), this spec was rebased onto
`a43482a`, and every file T1–T5 replaces or edits was re-read there ("Rebase to the new B0",
below). A file that changed between `71a9bab` and B0 goes to the repository owner before a ticket
opens.

**Upstream.** The `open-slide/open-slide` repository at tag `@open-slide/core@2.6.0`. Paths marked
"upstream" are under its `packages/core/src/` unless they say otherwise.

**Managed skills.** The five skills `pnpm sync:skills` writes: apply-comments, create-slide,
create-theme, current-slide and slide-authoring, each a directory under `.agents/skills/` with a
`.claude/skills/<name>` symlink to `../../.agents/skills/<name>`. Upstream's `packages/core/skills/`
holds the same five names.

**Private deck.** A deck not in the allowlist. At B0: `fhsh-isiphs-demo` and `getting-started`.
The one public deck is `ctf-competition-practice`, a delivered deck.

**Deck title.** A deck's `meta.title` string at B0. Private: `FHSH AiSP × ISIP.hs — 範例 deck`
(`slides/fhsh-isiphs-demo/index.tsx:236`) and `Getting started with open-slide`
(`slides/getting-started/index.tsx:3389`). Public: `資安競賽實務 — ISIP.hs 種子師資研習`
(`slides/ctf-competition-practice/index.tsx:3365`). At B0 neither private title occurs under
`themes/`, `assets/` or upstream `packages/core/src/`.

**Scratch copy.** A fresh `git worktree add --detach <tmp> HEAD` of the ticket branch, made after
T1 and T2 are committed, followed by `pnpm install --frozen-lockfile` in it. Each group below gets
its own scratch copy, removed with `git worktree remove --force <tmp>` when the group ends:

- **switch copy:** M4, M5, M11 (POST), M14, M15, M16, in that order;
- **base copy:** M19;
- **scaffold copy:** M24, then M32;
- **public copy:** the public build, then M25–M27 and M31.

Every command in a scratch copy is one shell invocation that starts with `cd <tmp> &&`. A command
that deletes files, or starts a dev server without the update switch, is preceded in the same
invocation by `test "$(git rev-parse --show-toplevel)" = "<tmp>" &&`. After the last group,
`git worktree list` shows no scratch copy (M37).

**Dev server.** `pnpm dev` with no `--host` argument, started in the stated checkout with
`OPEN_SLIDE_MANAGED_CORE` not set in the calling shell; its port is read from its startup output.
**Restart** means stopping the process (Ctrl-C) and running `pnpm dev` again; the dev UI's restart
and the `r` key do not count, because they keep the environment and config the process started
with.

**Control run.** In the switch copy, with its dev server stopped:
`test "$(git rev-parse --show-toplevel)" = "<tmp>" && env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev`,
checked over HTTP only (no browser is opened against it), then stopped. It runs twice, once before
M14 and once after M16. A control run is valid when `GET /__update-check` answers with `latest` a
version string. Unless both are valid, AC4 is not judged and the ticket cannot close.

**HTTP harness.** `curl -sS -i 'http://localhost:<port><path>'` from the same machine, with no
`Origin` and no `Sec-Fetch-Site` header; a POST adds `-X POST` and, where stated, a JSON body with
`-H 'Content-Type: application/json'`. `localhost` reaches the dev server whether it listens on
`::1` or `127.0.0.1`, and upstream counts both as loopback (`http/request-guard.ts:78-81`). The
status line and the body are recorded. A refused connection is a failed check, not a pass.

**Browser harness.** `/agent-browser` or a native browser tool giving equivalent evidence
(`docs/agents/workflow.md` stage 8), on Chromium, in a fresh profile per origin (empty
localStorage), at a 1440×900 viewport, with the UI language set to English through the language
switcher on each origin before its first check.

**Console error.** From a fresh navigation to the page until its check ends: a console message of
level `error`, an uncaught page exception, or a network request that fails or answers with status
400 or above, read from the tool's network request list. Excluded: every request to exactly
`/__agent/sessions` that answers 404, however many, which T1 causes (M11). Any other failed request
counts, `/__agent/sessions/<id>` included. Also excluded (revision 6, "Ruling during T-0010"): from
each fresh navigation, at most one console message of level `error` whose text starts with
`Encountered a script tag while rendering React component`, React 19's development warning that the dev UI's
`next-themes` theme script causes; a second such message in the same window counts.

**Renders.** The page shows its slide, no element matches `[data-osd-slide-error], [role="alert"]`
(upstream `app/components/slide-error.tsx:84`, `:186`, `:222-224`), and there is no console error.

**Walk a deck.** In the dev UI's editor view, open page 1, then press the right-arrow key until
the last page is shown, so that every page is displayed once. The number of pages displayed is the
deck's page count.

**Switch gate.** In a ticket, the browser rows that run in the working checkout (M12, M21–M23, M30,
M36) run only after M10, M11, M14, M15 and M16 have passed in that ticket.

**Public build.** In the public copy: run the `run:` script of the step "Filter to allowlisted
decks" in `.github/workflows/deploy-pages.yml` at B0 verbatim under `bash -eo pipefail`, with
`GITHUB_OUTPUT` set to a temporary file, preceded by the `test … = "<tmp>"` guard; then
`OSD_BASE=/ pnpm build`; then `cp dist/index.html dist/404.html`; served with `pnpm preview`.

**Update switch.** `OPEN_SLIDE_MANAGED_CORE=1`, set by the `dev` script. Upstream reads it at
`vite/routes/update.ts:325` (the check answers `latest: null`), `:345` (the install answers 409)
and `vite/config.ts:75` (the base becomes `/` for every command that builds a Vite config: dev,
build and preview). Upstream documents it nowhere; the open-slide desktop app sets it
(`apps/desktop/src/main/server.ts:178`), and the 409 says so (`update.ts:346`).

**Agent switch.** `agent: { enabled: false }` in `open-slide.config.ts`. Upstream documents it
(`apps/web/content/docs/core-feature/agent.mdx:45-46`), reads it at `vite/config.ts:91` and
enforces it on the server at `vite/routes/agent.ts:230-240`. The dev UI still offers the panel on
deck pages (`app/routes/slide.tsx:473-474`, `:906`). Opened, it shows its fixed heading and
description and then the disabled notice instead of any provider card or Connect button
(`app/components/agent/connect-view.tsx:44-58`); there is no message input. R1 and S1 accept that
as disabled.

**Allowed paths.** The files a ticket of this epic may change: `package.json`, `pnpm-lock.yaml`,
`open-slide.config.ts`, `AGENTS.md`, `docs/README.md`,
`docs/adr/0010-open-slide-upgrade-switches.md`, files under the five managed skills'
`.agents/skills/<name>/`, and files under `.proj.tickets/0008-open-slide-2-6-upgrade/` and
`.proj.specs/0008-open-slide-2-6-upgrade/`.

## Rebase to the new B0 (2026-12-12)

The branch was rebased from `71a9bab` onto `a43482a` without conflicts; it adds only files under
`.proj.specs/0008-open-slide-2-6-upgrade/`. Blob comparison, `git rev-parse <commit>:<file>`:

| File | At `71a9bab` | At `a43482a` | Result |
|---|---|---|---|
| `open-slide.config.ts` (T1) | `2bdf113` | `2bdf113` | equal |
| `package.json` (T2) | `224f7bf` | `224f7bf` | equal |
| `AGENTS.md` (T3) | `c04e92e` | `9d32101` | changed |
| `docs/adr/0010-open-slide-upgrade-switches.md` (T4) | absent | absent | equal |
| `docs/README.md` (T5) | `1cf9d90` | `1cf9d90` | equal |
| `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `THIRD_PARTY_NOTICES.md`, `deploy/public-decks.txt`, `.github/workflows/deploy-pages.yml` | — | — | each equal |

`git diff --stat 71a9bab a43482a -- slides .agents/skills .claude/skills themes assets scripts`
prints nothing.

**`AGENTS.md`.** Epic 0006 (T-0009) changed two places: pipeline row 5 and hard rule 2. The region
T3 replaces, from `### Updating open-slide skills` to the end of the file, is byte-identical at both
commits, so T3 still applies as written and AC8's "nothing else in it changes" is judged against
B0 `a43482a`. Per the B0 definition, this change went to the repository owner before a ticket
opens; the owner accepted it as this epic's B0 on 2026-12-12 ("Accept").

**Rules epic 0006 added that bear on this epic's tickets** (not spec changes):

- Hard rule 2 now requires the test plan table to be approved explicitly before the first test is
  written or any file other than the ticket file changes, and the coverage report table before
  stage 6. The spec's override (Testing Decisions, R3) replaces only the red step and the coverage
  report table and keeps every approval rule, so it still holds.
- Stage 4 now records each ticket's kind (`docs_only`, and `verbatim` with its regions;
  `docs/agents/workflow.md:110`, `docs/agents/issue-tracker.md:78-85`). T1 and T2 change
  configuration, so a ticket that carries them is a code ticket. T3, T4 and T5 are prose given in
  full by this spec, so a ticket carrying only them could be `docs_only: true` and `verbatim: true`.
  The breakdown is decided at stage 4.

## Stage-4 ruling (2026-12-12)

Question put to the repository owner through the question tool: break the epic into A, one code
ticket carrying T1–T5 and every matrix row; or B, a code ticket for T1, T2, the lockfile and the
managed skills, plus a `docs_only: true`, `verbatim: true` ticket for T3–T5 blocked by it, which
needs the spec's "These tickets are code tickets" and T4's "their test plan tables" amended. The
parent recommended A. The owner answered "B：兩張票". The parent then put amendments E1–E4 and the
ticket table below to the owner, who answered "核准".

- **E1.** `spec.en.md`, Testing Decisions: the ticket that carries T1 and T2 is a code ticket; the
  ticket that carries only T3–T5 is documentation-only and outside the override; the override
  applies to the code ticket only.
- **E2.** T4's third bullet speaks of one code ticket and one documentation-only ticket.
- **E3.** This section.
- **E4.** `spec.zh-TW.md` follows E1. The spec becomes revision 4, self-checked and not reviewed
  again, as S4 allowed for revision 3.

| Ticket | Kind | Blocked by | Carries | Rows | ACs |
|---|---|---|---|---|---|
| T-0010 | code | — | T1, T2, the lockfile, `pnpm sync:skills` | M1–M27, M29–M32, M34–M37 | AC1–AC7, AC9 |
| T-0011 | `docs_only: true`, `verbatim: true` | T-0010 | T3, T4, T5 | M28, M33; M8 and M34 on its own final HEAD | AC8; AC2's M8 and AC9's M34 |

- M8 and M34 run in each ticket on that ticket's final HEAD. The allowed paths do not change; each
  ticket's Deliverable narrows them.
- M28's "nothing else changes" and T5's placement are judged against B0, as before. T-0010 changes
  neither `AGENTS.md` nor `docs/README.md`, so T-0011's B gives the same regions.
- Accepted consequence: from T-0010's landing until T-0011's, T1's comment names an `AGENTS.md`
  section ("Updating open-slide") that does not exist yet, and T3's upgrade and restart rules are
  not yet written. The owner chose B with this stated.
- Self-check of the amendments: E1 keeps every approval rule of R3 and names the one ticket the
  exemption covers; the documentation-only checklist of workflow stage 5 already runs the verifier
  and the `scripts/` tests last (M8) and has a scope item (M34). E2 changes T4, so M33 compares the
  ADR with T4 as amended. No other row, AC or target text changes.

## Ruling during T-0010 (2026-12-13): the next-themes console message

T-0010's row 21 (M36) found one console message of level `error` on the dev home page:
`Encountered a script tag while rendering React component. Scripts inside React components are never
executed when rendering on the client. …`. Its source: upstream `app/main.tsx:1`, `:10` wraps the
dev UI in `next-themes`'s `ThemeProvider`, and `next-themes@0.4.6` renders its theme script with
React's `createElement("script", { dangerouslySetInnerHTML … })`, which React 19 reports in
development builds. It appears on every dev UI page and does not depend on either switch or on any
deck. B0's lockfile has the same `next-themes@0.4.6` with React 19.3.0, so 2.2.0 likely logged it
too; that was not observed.

The parent put three options to the repository owner: A, exclude that one message from the console
error rule; B, judge it a failure and stop T-0010; C, first compare 2.2.0's source. The owner
answered "採用 A".

**Console error, amended.** The definition above stands, with one more exclusion: a console message
of level `error` whose text starts with `Encountered a script tag while rendering React component`.
Any other console error still counts. No other definition, row, AC or target text changes.

**Second ruling (T-0010 stage 6, 2026-12-13): the exclusion narrowed.** Both stage-6 reviewers
found the exclusion above wider than the owner's question ("this one next-themes console error"):
React prints the same text for any component that renders a `<script>`. The parent proposed a
remediation plan of five points for T-0010 and the owner answered "照方案進行". The two points that
bear on this file:

- **Console error, as narrowed.** From each fresh navigation, at most **one** console message of
  level `error` whose text starts with
  `Encountered a script tag while rendering React component` is excluded. A second such message in the same
  observation window counts as a console error, as does every other console error. This replaces
  the amended definition above; since revision 6 the Definitions entry carries it.
- **Final HEAD for M8 and M34 in a code ticket of this epic.** M8 and M34 run on a commit `C` after
  every other record is committed; a later commit that changes only the ticket file counts as `C`,
  as workflow stage 5 already allows for a documentation-only checklist.

**Third ruling (T-0010 stage 6, round 2, 2026-12-13).** The second stage-6 review found the
remediation's records weaker than the rules: approvals without the commit that holds what was
approved, changed checks never written into the test plan table, a recorded driver source that
differed from the one run, and driver checks that could pass a failing case. The parent proposed
plan A: write the amended rows into the ticket's test plan table and the driver into this epic's
`reports/T-0010/`, commit them, have the repository owner approve that commit, then run rows 10–34
once with it and run M8 and M34 last. The owner answered "採用方案 A". This file's part: the
Definitions entry for Console error carries the exclusion (above), and the self-check row is
corrected.

## Target texts

Every file below uses LF line endings and ends with one newline.

### T1 — `open-slide.config.ts`

The whole file:

```ts
import type { OpenSlideConfig } from '@open-slide/core';

const openSlideConfig: OpenSlideConfig = {
  // 本機 dev/build 維持 root '/'；CI 部署走 custom domain（chalkdeck.rtfm.diy，服務於根目錄），
  // workflow 設 OSD_BASE=/。若日後改回 github.io 子路徑（/<repo>/）服務，需改回 /<repo>/，否則 assets 全 404。
  // 注意：設了 OPEN_SLIDE_MANAGED_CORE=1 時 open-slide 一律用 '/'、不讀這裡的 base。
  // `pnpm dev` 有設；`pnpm build`、`pnpm preview` 沒設，所以會讀。不要把這個變數 export 到 shell。
  base: process.env.OSD_BASE || '/',
  // agent panel 停用：它讓本機 Claude Code／Codex 從 dev UI 直接改 repo 裡任何檔案，
  // 不經兩條軌道要求的審查；官方設定也無法把權限模式鎖在 Supervised。見 AGENTS.md「Updating open-slide」。
  agent: { enabled: false },
};

export default openSlideConfig;
```

### T2 — `package.json`

- `scripts.dev` becomes `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev`.
- `dependencies["@open-slide/core"]` becomes `^2.6.0`.
- Nothing else in the file changes.

The lockfile is produced by `pnpm add @open-slide/core@2.6.0`; if the range it writes is not
`^2.6.0`, set it to `^2.6.0` and run `pnpm install`. `pnpm up` is not used, so a newer 2.x on npm
does not change the result.

### T3 — `AGENTS.md`

Replaces the `### Updating open-slide skills` section, from its heading to the end of the file,
with:

````md
### Updating open-slide

`@open-slide/core` is upgraded only as template work: an epic through the pipeline, never from the
dev UI. Two settings keep it that way, and both stay until an epic removes them:

- The `dev` script sets `OPEN_SLIDE_MANAGED_CORE=1`, so the dev UI neither checks npm for a newer
  version nor installs one. Its one-click update would run `pnpm add @open-slide/core@latest`,
  which can cross a major version, then `open-slide sync:skills`, and restart the dev server,
  rewriting `package.json`, the lockfile and the managed skills outside review. Start the dev
  server with `pnpm dev`: `pnpm exec open-slide dev` and `npx open-slide dev` do not set the
  variable. Do not export the variable in a shell either: `pnpm build` and `pnpm preview` would
  then ignore the `base` in `open-slide.config.ts`. Do not open this repository in the open-slide
  desktop app, which runs its own copy of open-slide instead of the version pinned here.
- `open-slide.config.ts` sets `agent: { enabled: false }`. The in-app agent panel would let a local
  Claude Code or Codex change any file in the repository from the dev UI, without the review
  either delivery track requires, and open-slide offers no setting that holds its permission mode
  at Supervised. Deck pages still offer the panel; opened, it shows a notice that it is disabled
  and no way to connect an agent or send a message.

After pulling a commit that changes `package.json` or `open-slide.config.ts`, stop every running
`pnpm dev` and start it again: open-slide reads both only when the process starts, and its in-app
restart keeps the old ones.

The open-slide skills live in `.agents/skills/` with `.claude/skills/` symlinks, both written by
`@open-slide/core`. Do not edit them in place, and do not convert the symlinks into copies. Inside
an upgrade epic, install the version the spec names and pull its skills; do not use `pnpm up`,
which takes the newest version the range allows:

```
pnpm add @open-slide/core@<version>
pnpm sync:skills
```

`pnpm dev` will also detect drift on startup and offer to sync. `pnpm sync:skills --dry-run` (via `pnpm exec open-slide sync:skills --dry-run`) previews changes without writing.

After `pnpm add`, `pnpm sync:skills`, or a sync accepted when `pnpm dev` starts, check that `node_modules/@open-slide/core/LICENSE` still has the license and copyright line the open-slide entry in `THIRD_PARTY_NOTICES.md` names, and that the skills listed there are still the ones open-slide writes.

Every upgrade epic also checks that the new version still honours both settings. Make a throwaway
copy with `git worktree add --detach <tmp> HEAD` after committing, run `pnpm install` in it, run
every command there as one invocation that starts with `cd <tmp> &&`, and remove the copy with
`git worktree remove --force <tmp>` afterwards; never run these checks in a working checkout. Send
each request with `curl` from the same machine to `http://localhost:<port>` without an `Origin`
header, and open no browser against the copy:

- Under `pnpm dev`: `GET /__update-check` answers `latest: null`; `POST /__update-package` answers
  409; `GET /__agent/status` answers `enabled: false`; `GET /__agent/sessions` and
  `POST /__agent/install` answer 404.
- Before and after those requests, with `pnpm dev` stopped,
  `env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev` answers `GET /__update-check` with a
  version. Without both of those answers, `latest: null` proves nothing and the check has not
  passed.

If `OPEN_SLIDE_MANAGED_CORE` stops working, the rule in the first paragraph still binds: record it
in the epic and tell the repository owner. If `agent: { enabled: false }` stops working, do not
land the upgrade until the repository owner decides.
````

The paragraph that starts "`pnpm dev` will also detect drift" is B0's text verbatim. The paragraph
that starts "After `pnpm add`" is B0's text with `pnpm up` replaced by `pnpm add`. Every other line
of the section is new.

### T4 — `docs/adr/0010-open-slide-upgrade-switches.md`

ADR-0009 is held for epic 0007 (epic 0006, Ruling R1), so this record is 0010. The whole file,
with `{ADR_DATE}` replaced by the date of the commit that adds the file, in `YYYY-MM-DD`:

```md
---
status: accepted
date: {ADR_DATE}
---

# open-slide runs with its agent panel and in-app update switched off, verified over HTTP

Epic 0008 upgraded `@open-slide/core` to 2.6.0. That version can change this repository from its
dev UI in two ways that need no other tool: an agent panel that drives a local Claude Code or Codex
(2.3.0 onwards), and a one-click update that runs `pnpm add @open-slide/core@latest`, syncs the
managed skills and restarts the dev server (1.12.0 onwards, reworked in 2.5.0). Epic 0008 specifies
the change; this record keeps the decisions a later upgrade has to respect.

## Decisions recorded here (repository owner, 2026-12-12)

- **The agent panel is off.** `open-slide.config.ts` sets `agent: { enabled: false }`, which
  open-slide documents and enforces on the dev server. Holding the panel at its Supervised mode was
  the first choice, but the mode is chosen per browser and defaults to Auto, and no setting pins it
  without changing the framework. Deck pages still offer the panel; it shows a disabled notice and
  no way to connect or send a message, and that counts as off.
- **The in-app update is off.** The `dev` script sets `OPEN_SLIDE_MANAGED_CORE=1`, a variable the
  open-slide desktop app sets and upstream does not document. Under it the dev server reports no
  newer version and refuses the install with 409. Because it is undocumented, the written rule in
  `AGENTS.md` that open-slide is upgraded only through an epic is the fallback when it stops
  working.
- **Epic 0008's code ticket ran without a red step.** The owner exempted it from the red → green
  loop and from the coverage report table, because the behaviour belongs to a dependency and has
  no unit seam; its test plan table was still approved before any check ran. The epic's
  documentation, this record included, landed in a separate documentation-only ticket under an
  approved acceptance checklist. The exemption is that epic's alone and is not a precedent:
  another epic needs its own ruling.

## Rejected

- Holding the panel at Supervised per browser: the choice lives in each browser's storage and
  nothing enforces it.
- Blocking bypass mode in the project's Claude settings: Auto and Accept edits stay available, and
  the setting also constrains the owner's own Claude Code sessions.
- Patching `@open-slide/core`: Charter rule 4.

## Consequences

- The dev server always uses `/` as its base, whatever `OSD_BASE` says; `pnpm build` and
  `pnpm preview` still read it.
- Every deck page in the dev UI requests `/__agent/sessions` and gets 404.
- The home page's agent "New deck" entry and comment mode's agent action are gone;
  `pnpm new:deck` and the `apply-comments` skill remain.
- Charter rules 3 and 5 are read as rules about a deck's files: an upgrade may change how a
  delivered deck is presented at runtime, such as present-mode fades, as long as its files do not
  change and it still renders.
- Verification harness, chosen in the epic 0008 spec rather than by the owner: `curl` from the same
  machine to the dev server at `http://localhost:<port>` with no `Origin` header; `pnpm` and `git`
  commands in a throwaway `git worktree` of the branch whenever a failed switch could install a
  package or delete files; browser checks through `/agent-browser` or an equivalent tool, in a
  fresh profile.
```

### T5 — `docs/README.md`

One line added directly after the line for the highest-numbered ADR below 0010 in the list as it
stands at B0, and nothing else changes:

```md
- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。
```

## Matrix

`{surface × field × boundary} → {expected behaviour → AC}`. Every row reaches an AC. "S" marks a
row that runs only in a scratch copy, with its group; "G" marks a row behind the switch gate.

| # | Surface | Field / input | Boundary | Expected behaviour | AC |
|---|---|---|---|---|---|
| M1 | file `package.json` | `@open-slide/core` range | at B0 `^2.2.0` | `^2.6.0` (T2) | AC1 |
| M2 | file `package.json` | every other key | | unchanged from B0 (T2; Charter rule 4) | AC1 |
| M3 | file `pnpm-lock.yaml` | `importers['.']` versions, compared up to the first `(` | | `@open-slide/core` is `2.6.0`; `react`, `react-dom`, `@types/react`, `@types/react-dom` are as at B0 | AC1 |
| M3b | file `pnpm-workspace.yaml` | whole file | | unchanged from B0 | AC1 |
| M4 S switch | CLI | `pnpm install --frozen-lockfile` | pnpm 11, Node 22.x at 22.13 or later | exits 0 with no "Ignored build scripts" warning; `node -v`, `pnpm -v` and the output recorded. A warning or a failure stops the ticket and goes to the repository owner | AC1 |
| M5 S switch | CLI | `pnpm exec open-slide sync:skills --dry-run` on the committed HEAD | | all five managed skills reported unchanged | AC2 |
| M6 | file `.claude/skills/<name>` | type | five managed skills | symlink to `../../.agents/skills/<name>` | AC2 |
| M7 | file `node_modules/@open-slide/core/LICENSE`; `THIRD_PARTY_NOTICES.md` | | | LICENSE exists, line 1 `MIT License`, holds `Copyright (c) 2026 Yiwei Ho`; notices unchanged from B0. If LICENSE is missing or differs, the ticket stops and asks the repository owner | AC2 |
| M8 | CLI | `python3 scripts/verify-project.py`; `python3 -m unittest discover -s scripts -p 'test_*.py'` | on the ticket's final HEAD | PASS; all tests pass | AC2 |
| M9 | file `open-slide.config.ts` | whole file | | equals T1 | AC3 |
| M10 | HTTP, dev server in the working checkout | `GET /__agent/status` | | `200`; JSON with `enabled: false` and `providers: []`; other fields not judged | AC3 |
| M11 S switch | HTTP, dev server | `GET /__agent/sessions`; `POST /__agent/install` with body `{"provider":"claude"}` | | each `404` with body `{"error":"agent panel disabled"}` | AC3 |
| M12 G | browser, dev UI | deck `getting-started`, page 1: the agent toolbar button | R1, S1 | the panel opens; it contains the text `The agent panel is disabled in open-slide.config.ts.`; it contains no button labelled `Connect`, no provider card, and no text input. The panel is closed afterwards | AC3 |
| M13 | file `package.json` | `scripts.dev` | | equals T2 | AC4 |
| M14 S switch | HTTP, dev server | `GET /__update-check` | update switch on | `200`; `latest: null`, `outdated: false` | AC4 |
| M15 S switch | HTTP, control run | `GET /__update-check` | update switch off; before M14 and after M16 | both runs valid (Control run); otherwise AC4 is not judged | AC4 |
| M16 S switch | HTTP, dev server | `POST /__update-package` | update switch on | `409`; then `git status --porcelain` in the switch copy prints nothing | AC4 |
| M17 | — | withdrawn (round 1, 2-4) | | | — |
| M18 | HTTP, dev server in the working checkout | `GET /` | `OSD_BASE=/x/` exported in the calling shell only for this run | `200` at `/` | AC4 |
| M19 S base | CLI + file | `pnpm build`; `dist/index.html` | `OSD_BASE=/x/`, then unset | every `src` and `href` attribute in `dist/index.html` that starts with `/` starts with `/x/`, then none starts with `/x/` | AC5 |
| M20 | CLI | `pnpm build` in the working checkout | all three decks present | exits 0 | AC5 |
| M21 G | browser, dev UI | walk each of the three decks | | every page renders | AC6 |
| M22 G | browser, dev UI | `/themes`, then the theme `fhsh-isiphs-universal` | | the gallery lists the theme with at least one palette swatch; walking its viewer, every demo page renders | AC6 |
| M23 G | browser, dev UI | present mode on `ctf-competition-practice` | | enters; the right-arrow key is pressed until it no longer advances, and then the slide holds no element with `data-osd-step="pending"`; Escape leaves; no console error | AC6 |
| M24 S scaffold | CLI + browser | `pnpm new:deck m24-check`, then its page 1 in the scaffold copy's dev server | | the deck renders | AC6 |
| M25 S public | browser, public build | `/`, `/s/ctf-competition-practice` and `/s/ctf-competition-practice/embed` | public deck | all three render; in the embed, the right-arrow key advances | AC7 |
| M26 S public | browser, public build | `/s/fhsh-isiphs-demo/embed`, `/s/getting-started/embed` | private deck, 10 s after load | the page text holds neither private deck title | AC7 |
| M27 S public | CLI | `ls -d slides/*/` after the filter; `grep -rF -l '<title>' dist/` for the public deck title, then for each private deck title | | `ls` prints only `slides/ctf-competition-practice/`; the public title's `grep` prints at least one file, and each private title's prints nothing. If the public title is not found, the search method is invalid and AC7 is not judged | AC7 |
| M28 | file `AGENTS.md` | | | T3 replaces its region; nothing else changes | AC8 |
| M29 | Git | `git diff <B0> HEAD -- slides/`; `git status --porcelain -- slides/` in the working checkout after the checks | | both print nothing (covers `slides/.folders.json`) | AC9 |
| M30 G | browser, dev UI | Export as PDF from the command menu on each of the three decks | Chromium | before clicking, the harness replaces `window.print` with a function that stores `document.querySelectorAll('#os-print-root .os-print-frame').length` and dispatches `afterprint`; the stored count equals the deck's page count from M21 | AC6 |
| M31 S public | browser, public build | `/themes` and `/themes/fhsh-isiphs-universal` | S3 | both render; the theme page holds no private deck title. Its text includes the path `slides/fhsh-isiphs-demo/index.tsx`, which S3 accepts | AC7 |
| M32 S scaffold | browser, dev UI | the M24 deck after `const broken = ;` is inserted as the first line after its imports and saved | | an element matching `[data-osd-slide-error]` appears; after the line is removed and saved, the page is reloaded and renders | AC6 |
| M33 | file | `docs/adr/0010-open-slide-upgrade-switches.md`; `docs/README.md` | | the ADR equals T4 with `{ADR_DATE}` equal to `git log --diff-filter=A --format=%cs -- <file>`; README gains T5's line only | AC8 |
| M34 | Git | `git diff --name-only <B0> HEAD` | | every path is an allowed path | AC9 |
| M35 | Git | `git show --stat` of the first commit that changes `package.json` | Order of work | it also changes `pnpm-lock.yaml` and `open-slide.config.ts` | AC1 |
| M36 G | browser, dev UI | the home page `/` | | renders; it lists the three decks | AC6 |
| M37 | Git | `git worktree list` after the last scratch group | | lists no scratch copy | AC9 |

## Self-check

| Check | Result |
|---|---|
| Every matrix row names an AC | yes, AC1–AC9; M17 withdrawn |
| Every AC has a row | AC1 M1–M4, M35; AC2 M5–M8; AC3 M9–M12; AC4 M13–M16, M18; AC5 M19–M20; AC6 M21–M24, M30, M32, M36; AC7 M25–M27, M31; AC8 M28, M33; AC9 M29, M34, M37 |
| A check that could install or delete runs in a scratch copy, in its own group, with a cwd guard | M4, M5, M11, M14–M16 (switch); M19 (base); M24, M32 (scaffold); public build, M25–M27, M31 (public) |
| A browser check in the working checkout that could trigger an install if a switch failed | M12, M21–M23, M30, M36, all behind the switch gate |
| A null or empty result has a control | M14 by M15, before and after; M27's private-title search by its public-title search |
| HTTP target matches where the server listens | `localhost`, which reaches `::1` and `127.0.0.1`; a refused connection fails |
| Console-error rule vs T1 | the 404s on exactly `/__agent/sessions` are excluded; `/__agent/sessions/<id>` is not; fresh profiles keep stale ids out |
| S1 wording in every text that describes the panel | the Agent switch definition, M12, T1, T3, T4 and the spec say the panel shows a disabled notice and no way to connect; none says "only" |
| New guarantees vs existing rules | T3 changes one word of B0's license paragraph and says so; T2 leaves `build` without the switch (M19); "Do not touch `package.json`, `open-slide.config.ts`" is a slide-authoring rule and this is template work; the test-gate override is narrowed to the red step and the coverage table and keeps every approval rule (spec, R3); T4 is numbered 0010 because 0009 is held, and T5 is placed by number |
| Every row names its surface | file, Git, CLI, HTTP, or browser, in the Surface column |
| Console-error exclusions vs the rule (revision 6, corrected under the round-3 ruling) | two exclusions. (1) Requests to exactly `/__agent/sessions` answering 404, any number; T1 causes them, so this one exists because of the agent switch and covers only that path and status. (2) At most one console error per fresh navigation starting with React 19's development text for a `<script>` rendered by a component; that it does not depend on either switch is read from the source, not measured, and the same text from another component would also be excluded once per navigation (listed for the owner's ruling as a known limitation in T-0010). Neither covers a page exception, a failed request to another path, or any other console error. The HTTP switch rows (M10, M11, M14–M16) do not use this rule; the browser switch row M12 does, and its run used both exclusions |

## Disposition of round-1 findings

Unchanged from revision 2, where each P0, P1 and changing P2 was mapped to the revision that fixed
it; revision 3 supersedes the wording of the rows those fixes touched.

| Findings | Disposition |
|---|---|
| A: 1-1, 2-1, 4-1 | R1; M12 rewritten; wording corrected again under S1 |
| B: 2-2, 4-2 | Console error defined with a named exclusion |
| C: 1-2, 2-3, 4-12 | M27 uses a filtered listing and deck titles, with a positive control since revision 3 |
| 1-3, 3-8 | M18; T1's comment |
| 1-4, 2-8, 3-1, 3-13, 4-3, 4-4, 4-13 | T3's re-check paragraph |
| 1-5, 2-16, 3-4 | Surface column; harnesses; T4 |
| 1-6 | R4; M30 |
| 1-7, 2-11, 4-5 | Control run in a scratch copy, HTTP only |
| 2-4 | M17 withdrawn |
| 2-5 | M4 in a scratch copy |
| 2-6 | Public build defined |
| 2-7 | M11 names its requests |
| 2-9 | M19 uses `/x/` |
| 2-10, 3-9 | T2 pins the version |
| 3-2 | R2; B0 |
| 3-3 | R3; narrowed in revision 3 |
| 3-5, 3-6, 3-7, 3-14 | Spec and T3 corrected |
| 1-9, 2-13 | Walk a deck; M23 |
| 1-10, 2-17 | M29 |
| 1-11, 4-11 | M22; M31 |
| 1-12, 4-10 | M3, M3b |
| 1-13, 2-20 | M7 |
| 1-19 | R4; M32 |
| 2-12, 2-14, 2-15, 2-18, 2-19 | M16, M5, T3, M26, M10 |
| 3-10, 3-11, 3-15, 3-16, 3-17, 3-18, 4-6, 4-14, 4-7 | T1, T3 and spec wording; hard rule 1 |

Recorded without a change: 1-8, 4-8, 1-14, 1-15, 4-9, 1-16, 3-19, 1-17, 1-18, 3-12, 3-20, as
revision 2 listed.

## Disposition of round-2 findings

| Findings | Disposition |
|---|---|
| 2-1, 3-1, 4-5 | S1: M12 and AC3 say "contains the notice, no Connect button, provider card or input"; the Agent switch definition, T1, T3, T4 and the spec drop "only" |
| 1-2, 2-2, 3-2, 4-2 | S2: HTTP harness and T3 use `localhost`; `--host` is excluded by the Dev server definition; a refused connection fails |
| 4-8 | S3: M31 records the theme path as accepted by the owner; spec cites S3 |
| 1-1 | Allowed paths; M34 |
| 1-3 | M36 (dev home page); comment mode and `current.json` recorded below |
| 1-6, 2-17 | M35 |
| 1-7, 3-8 | B0 re-reads every file T1–T5 touches |
| 1-8 | M8 runs on the final HEAD |
| 1-9 | T3's re-check adds `POST /__agent/install` |
| 1-10 | M4's stop branch |
| 1-11, 4-14 | M4 records the install output; warnings stop the ticket |
| 1-12 | M25 adds the public home page |
| 1-17 | M37 |
| 2-3 | M30 replaces `window.print` and dispatches `afterprint` (upstream `app/lib/export-pdf.ts:186-190`, `:278-288`); the page count comes from M21 |
| 2-4, 4-4 | Scratch copy groups, order, `cd <tmp> &&`, cwd guard |
| 2-5, 2-6 | Console error: observation window from a fresh navigation; network list; exact-path exclusion; M32 reloads |
| 2-7 | M27's positive control |
| 2-8 | Renders uses `[data-osd-slide-error], [role="alert"]` |
| 2-9 | M5 runs on the committed HEAD in the switch copy |
| 2-10 | M16 drops the 10-second wait; 409 decides |
| 2-11 | Control run before M14 and after M16 |
| 2-12, 3-5, 3-7, 4-11, 4-15 | T3: control command with `env -u` and `pnpm exec`, HTTP only, "has not passed"; license paragraph says `pnpm add`; `pnpm up` named as not used |
| 2-13 | Walk a deck no longer claims steps in the editor; M23 checks `data-osd-step="pending"` (upstream `app/lib/step-context.tsx:259`) |
| 2-14, 2-20, 4-12 | Browser harness: fresh profile per origin, 1440×900, English on each origin; M12 closes the panel |
| 2-15 | M4 states Node 22.x; the filter runs under `bash -eo pipefail` |
| 2-16 | M29 compares B0 with HEAD |
| 2-18 | M19 names the attributes |
| 2-21 | M3 compares up to the first `(` |
| 2-22 | M33 ties the ADR date to the commit |
| 3-3, 3-16 | Spec: the override covers the red step and the coverage table only; approval rules, `/implement` and epic 0006's ticket classes still apply; these are code tickets |
| 3-4, 4-7 | T1's comment and T3 name build and preview, and say not to export the variable |
| 3-6, 4-10 | T3 uses `--detach HEAD` after committing and removes the copy; M10 and M18 stay in the working checkout, behind no install path (GET only, and M18 changes only the shell) |
| 3-9 | T5 is placed by ADR number |
| 3-10 | T4 gains Rejected and Consequences |
| 3-11 | T4 attributes the harness to the spec |
| 3-12, 3-13 | T1, T3 and the spec say "any file", "without the review either delivery track requires"; the spec notes the editors that predate 2.2.0 |
| 3-14 | Spec drops "publishing safety"; the reason is unreviewed change |
| 3-15 | Spec records that stages 1–3 ran while epics 0002 and 0006 had open tickets |
| 3-17 | Spec drops "PDF" from the release fixes; M30 stays as a regression check for the Google Sites route |
| 3-18 | Update switch definition cites the desktop app's source; T3 says the app runs its own copy |
| 3-19 | T3 and T4 name the skill sync and the restart |
| 3-20 | (a) T3's restart rule applies when `package.json` or the config changes, which the new-deck skill's "already running" check does not cover; recorded. (b) `grill.md` gains a correction note. (c) T4's Consequences states the reading of Charter rules 3 and 5 |
| 4-1 | Switch gate |
| 4-3 | Restart defined; T3's restart rule |
| 4-16 | T4 states the exemption is not a precedent |

Recorded without a change (P2): 1-4 (letterbox colour is upstream's own fix and not part of the
switches; M23 runs present mode), 1-5 (other error paths), 1-13 (visual comparison with B0), 1-14
(`new:deck` options), 1-15 (covered by M27's positive control), 1-16 (T1 and T3 say not to export
the variable), 1-18 (type checking), 2-19 (swatch count beyond one), 4-6 (a standing verifier check
for T1 and T2 would change the verifier, which is code outside this epic), 4-9 (a control for the
agent check), 4-13 (fresh profiles carry no last-seen version, so What's new does not open; upstream
`app/lib/use-update.ts:184-190`).
