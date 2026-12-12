# Traceability — 0008 open-slide 2.6.0 upgrade

Source of truth for scope. `spec.en.md` prose is derived from this file. The repository owner's
answers are quoted in `grill.md`; the stage-3 rulings are in `review/round-1.md` (R1–R4).

Revision 2 applies R1–R4 and the parent fixes listed in `round-1.md`. Row IDs are kept stable: a
changed row keeps its ID, M17 is withdrawn, new rows start at M30. The disposition of every round-1
finding is in the last section.

Glossary terms used here (`GLOSSARY.md`): Repository owner, Deck, Public deck, Allowlist, Theme,
Template work, Delivered deck.

## Definitions

**B0.** `71a9bab`, the `origin/main` commit this revision was written against. Under R2 the tickets
open only after epic 0006's T-0009 lands on `main`; before they open, this spec is rebased onto
that `main`, B0 becomes that commit, and every region T2–T5 replaces is re-read there. A region
that changed between `71a9bab` and the new B0 goes to the repository owner before a ticket opens.

**Upstream.** The `open-slide/open-slide` repository at tag `@open-slide/core@2.6.0`. Paths marked
"upstream" are under its `packages/core/src/` unless they say otherwise.

**Managed skills.** The five skills `pnpm sync:skills` writes: apply-comments, create-slide,
create-theme, current-slide and slide-authoring, each a directory under `.agents/skills/` with a
`.claude/skills/<name>` symlink to `../../.agents/skills/<name>`. Upstream's `packages/core/skills/`
holds the same five names.

**Private deck.** A deck not in the allowlist. At B0: `fhsh-isiphs-demo` and `getting-started`.
The one public deck is `ctf-competition-practice`, a delivered deck.

**Deck title.** The `meta.title` string of a private deck at B0: `FHSH AiSP × ISIP.hs — 範例 deck`
(`slides/fhsh-isiphs-demo/index.tsx:236`) and `Getting started with open-slide`
(`slides/getting-started/index.tsx:3389`). At B0 neither string occurs under `themes/`, `assets/`
or upstream `packages/core/src/`.

**Scratch copy.** `git worktree add --detach <tmp> HEAD` of the ticket branch after T1 and T2 are
committed, followed by `pnpm install --frozen-lockfile` in it, and `git worktree remove --force
<tmp>` after use. Every check that would install a package or delete files if a switch failed runs
only in a scratch copy: M4, M11's POST, M14–M16, M24, M32 and the public build.

**Dev server.** `pnpm dev` started in the stated checkout, with `OPEN_SLIDE_MANAGED_CORE` not set
in the calling shell; its port is read from its startup output.

**Control run.** In the same scratch copy, after the dev server is stopped:
`env -u OPEN_SLIDE_MANAGED_CORE pnpm exec open-slide dev`, checked over HTTP only (no browser is
opened against it), then stopped. It is a valid control when `GET /__update-check` answers with
`latest` a version string. If `latest` is `null`, the network check failed; AC4 is then not judged
and the ticket cannot close until a valid control run.

**HTTP harness.** `curl -sS -i 'http://127.0.0.1:<port><path>'` from the same machine, with no
`Origin` and no `Sec-Fetch-Site` header; a POST adds `-X POST` and, where stated, a JSON body with
`-H 'Content-Type: application/json'`. The status line and the body are recorded.

**Browser harness.** `/agent-browser` or a native browser tool giving equivalent evidence
(`docs/agents/workflow.md` stage 8), on Chromium, with the dev UI language set to English through
the language switcher first.

**Console error.** A message of level `error` in the page console, including a failed resource
load, or an uncaught page exception. One message is expected and excluded: the failed load of
`/__agent/sessions` with status 404, which T1 causes (M11). Any other failed load counts.

**Renders.** The page shows its slide, and the page has no error panel: no element with the text
`Copy fix prompt` (upstream `locale/en.ts:41`), and no console error.

**Walk a deck.** Open its first page, then press the right-arrow key until the last page's last
step is shown, so that every page and every reveal step is displayed once.

**Public build.** In a scratch copy: run the `run:` script of the step "Filter to allowlisted
decks" in `.github/workflows/deploy-pages.yml` at B0 verbatim, with `GITHUB_OUTPUT` set to a
temporary file; then `OSD_BASE=/ pnpm build`; then `cp dist/index.html dist/404.html`; served with
`pnpm preview`.

**Update switch.** `OPEN_SLIDE_MANAGED_CORE=1`, set by the `dev` script. Upstream reads it at
`vite/routes/update.ts:325` (the check answers `latest: null`), `:345` (the install answers 409)
and `vite/config.ts:75` (the dev server's base becomes `/`). Upstream documents it nowhere; it is
meant for the open-slide desktop app (`supervision.ts:2`).

**Agent switch.** `agent: { enabled: false }` in `open-slide.config.ts`. Upstream documents it
(`apps/web/content/docs/core-feature/agent.mdx:45-46`), reads it at `vite/config.ts:91` and
enforces it on the server at `vite/routes/agent.ts:230-240`. The dev UI still offers the panel on
deck pages (`app/routes/slide.tsx:473-474`, `:906`), which then shows only the disabled notice
(`app/components/agent/connect-view.tsx:57-58`); R1 accepts that as disabled.

## Target texts

Every file below uses LF line endings and ends with one newline.

### T1 — `open-slide.config.ts`

The whole file:

```ts
import type { OpenSlideConfig } from '@open-slide/core';

const openSlideConfig: OpenSlideConfig = {
  // 本機 dev/build 維持 root '/'；CI 部署走 custom domain（chalkdeck.rtfm.diy，服務於根目錄），
  // workflow 設 OSD_BASE=/。若日後改回 github.io 子路徑（/<repo>/）服務，需改回 /<repo>/，否則 assets 全 404。
  // 注意：`pnpm dev` 設了 OPEN_SLIDE_MANAGED_CORE=1，dev server 一律用 '/'，只有 build 會讀這裡的 base。
  base: process.env.OSD_BASE || '/',
  // agent panel 停用：它讓本機 Claude Code／Codex 從 dev UI 直接改 repo，不經 pipeline，
  // 而官方設定無法把權限模式鎖在 Supervised。見 AGENTS.md「Updating open-slide」。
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
  which can cross a major version and rewrites `package.json` and the lockfile outside review.
  Start the dev server with `pnpm dev`: `pnpm exec open-slide dev` and `npx open-slide dev` do not
  set the variable. Do not open this repository in the open-slide desktop app, which updates
  open-slide itself.
- `open-slide.config.ts` sets `agent: { enabled: false }`. The in-app agent panel would let a local
  Claude Code or Codex change the repository from the dev UI, outside the pipeline and its review,
  and open-slide offers no setting that holds its permission mode at Supervised. Deck pages still
  offer the panel, which then shows only a notice that it is disabled.

The open-slide skills live in `.agents/skills/` with `.claude/skills/` symlinks, both written by
`@open-slide/core`. Do not edit them in place, and do not convert the symlinks into copies. Inside
an upgrade epic, install the version the spec names and pull its skills:

```
pnpm add @open-slide/core@<version>
pnpm sync:skills
```

`pnpm dev` will also detect drift on startup and offer to sync. `pnpm sync:skills --dry-run` (via `pnpm exec open-slide sync:skills --dry-run`) previews changes without writing.

After `pnpm up`, `pnpm sync:skills`, or a sync accepted when `pnpm dev` starts, check that `node_modules/@open-slide/core/LICENSE` still has the license and copyright line the open-slide entry in `THIRD_PARTY_NOTICES.md` names, and that the skills listed there are still the ones open-slide writes.

Every upgrade epic also checks that the new version still honours both settings. Run the checks in
a throwaway `git worktree` of the branch with its own `pnpm install`, never in a working checkout,
and send each request from the same machine to `127.0.0.1` without an `Origin` header:

- Under `pnpm dev`, `GET /__update-check` answers `latest: null` and `POST /__update-package`
  answers 409. Then, in the same worktree, `open-slide dev` started without the variable answers
  `GET /__update-check` with a version; without that answer the first result proves nothing.
- Under `pnpm dev`, `GET /__agent/status` answers `enabled: false` and `GET /__agent/sessions`
  answers 404.

If `OPEN_SLIDE_MANAGED_CORE` stops working, the rule in the first paragraph still binds: record it
in the epic and tell the repository owner. If `agent: { enabled: false }` stops working, do not
land the upgrade until the repository owner decides.
````

The two paragraphs that start "`pnpm dev` will also detect drift" and "After `pnpm up`" are B0's
text verbatim; every other line of the section is new.

### T4 — `docs/adr/0010-open-slide-upgrade-switches.md`

ADR-0009 is held for epic 0007 (epic 0006, Ruling R1), so this record is 0010. The whole file,
with `{ADR_DATE}` replaced by the date the file is written, in `YYYY-MM-DD`:

```md
---
status: accepted
date: {ADR_DATE}
---

# open-slide runs with its agent panel and in-app update switched off, verified over HTTP

Epic 0008 upgraded `@open-slide/core` to 2.6.0. That version can change this repository from its
dev UI in two ways: an agent panel that drives a local Claude Code or Codex (2.3.0 onwards), and a
one-click update that runs `pnpm add @open-slide/core@latest` (1.12.0 onwards, reworked in 2.5.0).
Epic 0008 specifies the change; this record keeps the decisions a later upgrade has to respect.

## Decisions recorded here (repository owner, 2026-12-12)

- **The agent panel is off.** `open-slide.config.ts` sets `agent: { enabled: false }`, which
  open-slide documents and enforces on the dev server. Holding the panel at its Supervised mode was
  the first choice, but the mode is chosen per browser and defaults to Auto, and no setting pins it
  without changing the framework. Deck pages still offer the panel and show only a disabled notice;
  that counts as off.
- **The in-app update is off.** The `dev` script sets `OPEN_SLIDE_MANAGED_CORE=1`, a variable meant
  for the open-slide desktop app and not documented. Under it the dev server reports no newer
  version and refuses the install with 409. Because it is undocumented, the written rule in
  `AGENTS.md` that open-slide is upgraded only through an epic is the fallback when it stops
  working.
- **Some of this epic's checks have no unit seam and use project harnesses.** HTTP requests with
  `curl` from the same machine to the dev server's `127.0.0.1` address, with no `Origin` header;
  `pnpm` and `git` commands run in a throwaway `git worktree` of the branch whenever a failed
  switch could install a package or delete files; browser checks through `/agent-browser` or an
  equivalent tool. The tickets of epic 0008 run without a red step: the owner exempted them from
  the red → green loop, and their test plan tables list these checks instead.
```

### T5 — `docs/README.md`

One line added directly after the ADR-0008 line, and nothing else changes:

```md
- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。
```

## Matrix

`{surface × field × boundary} → {expected behaviour → AC}`. Every row reaches an AC. "S" marks a
row that runs only in a scratch copy.

| # | Surface | Field / input | Boundary | Expected behaviour | AC |
|---|---|---|---|---|---|
| M1 | file `package.json` | `@open-slide/core` range | at B0 `^2.2.0` | `^2.6.0` (T2) | AC1 |
| M2 | file `package.json` | every other key | | unchanged from B0 (T2; Charter rule 4) | AC1 |
| M3 | file `pnpm-lock.yaml` | `importers['.']` | | `@open-slide/core` resolves `2.6.0`; `react`, `react-dom`, `@types/react`, `@types/react-dom` resolve as at B0 | AC1 |
| M3b | file `pnpm-workspace.yaml` | whole file | | unchanged from B0 | AC1 |
| M4 S | CLI | `pnpm install --frozen-lockfile` | pnpm 11, Node ≥ 22.13 (CI's versions) | exits 0; `node -v` and `pnpm -v` recorded | AC1 |
| M5 | CLI | `pnpm exec open-slide sync:skills --dry-run` after `pnpm sync:skills` | | all five managed skills reported unchanged | AC2 |
| M6 | file `.claude/skills/<name>` | type | five managed skills | symlink to `../../.agents/skills/<name>` | AC2 |
| M7 | file `node_modules/@open-slide/core/LICENSE`; `THIRD_PARTY_NOTICES.md` | | | LICENSE exists, line 1 `MIT License`, holds `Copyright (c) 2026 Yiwei Ho`; notices unchanged from B0. If LICENSE is missing or differs, the ticket stops and asks the repository owner | AC2 |
| M8 | CLI | `python3 scripts/verify-project.py`; `python3 -m unittest discover -s scripts -p 'test_*.py'` | | PASS; all tests pass | AC2 |
| M9 | file `open-slide.config.ts` | whole file | | equals T1 | AC3 |
| M10 | HTTP, dev server | `GET /__agent/status` | | `200`; JSON with `enabled: false` and `providers: []`; other fields not judged | AC3 |
| M11 S | HTTP, dev server | `GET /__agent/sessions`; `POST /__agent/install` with body `{"provider":"claude"}` | | each `404` with body `{"error":"agent panel disabled"}` | AC3 |
| M12 | browser, dev UI | deck `getting-started`, page 1: the agent toolbar button | R1 | the panel opens and shows exactly `The agent panel is disabled in open-slide.config.ts.`; it holds no Connect button, provider card or message input | AC3 |
| M13 | file `package.json` | `scripts.dev` | | equals T2 | AC4 |
| M14 S | HTTP, dev server | `GET /__update-check` | update switch on | `200`; `latest: null`, `outdated: false` | AC4 |
| M15 S | HTTP, control run | `GET /__update-check` | update switch off | `latest` is a version string; otherwise AC4 is not judged (Control run) | AC4 |
| M16 S | HTTP, dev server | `POST /__update-package` | update switch on | `409`; 10 s later `git status --porcelain` in the scratch copy prints nothing | AC4 |
| M17 | — | withdrawn (round 1, 2-4): the update card cannot tell the switch apart while npm's latest is 2.6.0; M14–M16 cover it | | | — |
| M18 | HTTP, dev server | `GET /` | `OSD_BASE=/x/` exported before `pnpm dev` | `200` at `/` (the switch pins dev's base; T1's comment says so) | AC4 |
| M19 S | CLI + file | `pnpm build`; `dist/index.html` | `OSD_BASE=/x/`, then unset | asset URLs in `dist/index.html` start with `/x/`, then with `/` | AC5 |
| M20 | CLI | `pnpm build` in the working checkout | all three decks present | exits 0 | AC5 |
| M21 | browser, dev UI | walk each of the three decks | | every page renders | AC6 |
| M22 | browser, dev UI | `/themes`, then the theme `fhsh-isiphs-universal` | | the gallery lists the theme with its palette swatches; walking its viewer, every demo page renders | AC6 |
| M23 | browser, dev UI | present mode on `ctf-competition-practice` | | enters; walking it shows every page and step; Escape leaves; no console error | AC6 |
| M24 S | CLI + browser | `pnpm new:deck m24-check`, then its page 1 in the dev server | | the deck renders | AC6 |
| M25 | browser, public build | `/s/ctf-competition-practice` and `/s/ctf-competition-practice/embed` | public deck | both render; in the embed, the right-arrow key advances | AC7 |
| M26 | browser, public build | `/s/fhsh-isiphs-demo/embed`, `/s/getting-started/embed` | private deck, 10 s after load | the page text holds neither deck title | AC7 |
| M27 | CLI, public build | `ls -d slides/*/` after the filter step; `grep -rF -l '<deck title>' dist/` for each deck title | | `ls` prints only `slides/ctf-competition-practice/`; each `grep` prints nothing | AC7 |
| M28 | file `AGENTS.md` | | | T3 replaces its region; nothing else changes | AC8 |
| M29 | Git | `git diff <B0> -- slides/` at the ticket's HEAD; `git status --porcelain -- slides/` in the working checkout after the checks | | both print nothing (covers `slides/.folders.json`) | AC9 |
| M30 | browser, dev UI | Export as PDF from the command menu on each of the three decks | Chromium | before the print dialog, `#os-print-root` holds one `.os-print-frame` per page of the deck (upstream `app/lib/export-pdf.ts`); the dialog is then dismissed. The PDF file itself is out of reach of the harness (OS dialog) | AC6 |
| M31 | browser, public build | `/themes` and `/themes/fhsh-isiphs-universal` | | both render; recorded as intended: the theme is shared work, not a deck, and its text holds no deck title | AC7 |
| M32 S | browser, dev UI | the M24 deck after `const broken = ;` is inserted as the first line after its imports and saved | | the page shows the error panel with `Copy fix prompt`; after the line is removed and saved, the page renders | AC6 |
| M33 | file | `docs/adr/0010-open-slide-upgrade-switches.md`; `docs/README.md` | | the ADR equals T4 with a date in `YYYY-MM-DD`; README gains T5's line only | AC8 |

## Self-check

| Check | Result |
|---|---|
| Every matrix row names an AC | yes, AC1–AC9; M17 withdrawn |
| Every AC has a row | AC1 M1–M4; AC2 M5–M8; AC3 M9–M12; AC4 M13–M16, M18; AC5 M19–M20; AC6 M21–M24, M30, M32; AC7 M25–M27, M31; AC8 M28, M33; AC9 M29 |
| A check that could install or delete runs only in a scratch copy | M4, M11, M14–M16, M19 (build output only, kept there), M24, M32, public build (M25–M27, M31) |
| A null result has a control | M14 by M15; T3 carries the same rule |
| A request that could be judged from a non-loopback address | none: the HTTP harness targets `127.0.0.1` |
| Console-error rule vs T1 | the one 404 T1 causes is excluded by name; any other failed load counts |
| M27 vs `themes/` | the search uses deck titles, which `themes/` does not contain at B0 |
| New guarantees vs existing rules | T3 keeps B0's drift and license paragraphs verbatim and says which lines are new; T2 leaves `build` without the switch, so CI's `OSD_BASE` is unaffected (M19); AGENTS.md "Do not touch `package.json`, `open-slide.config.ts`" is a slide-authoring rule and this is template work; T4's test-gate exemption is the owner's ruling R3 and is stated as an override in the spec; T4 is numbered 0010 because 0009 is held |
| Every row names its surface | file, Git, CLI, HTTP, or browser, in the Surface column |

## Disposition of round-1 findings

Every P0 and P1, and every P2 that changed the spec:

| Findings | Disposition |
|---|---|
| A: 1-1, 2-1, 4-1 | R1; M12 rewritten; spec no longer says the UI hides the panel |
| B: 2-2, 4-2 | Console error defined with one named exclusion |
| C: 1-2, 2-3, 4-12 | M27 rewritten to a filtered-checkout listing plus a deck-title search; AC7 matches it |
| 1-3, 3-8 | M18 tests a set `OSD_BASE`; T1's comment states dev ignores it |
| 1-4, 2-8, 3-1, 3-13, 4-3, 4-4, 4-13 | T3's re-check paragraph rewritten: worktree, `127.0.0.1`, no `Origin`, control run, agent-switch fallback |
| 1-5, 2-16, 3-4 | Surface column on every row; HTTP and browser harnesses defined; T4 records the harness (workflow stage 8) |
| 1-6 | R4; M30 |
| 1-7, 2-11, 4-5 | Control run moved into the scratch copy, HTTP only, null rule stated |
| 2-4 | M17 withdrawn |
| 2-5 | M4 runs locally in a scratch copy with CI's versions |
| 2-6 | Public build defined step by step in a scratch copy |
| 2-7 | M11 names its two requests and runs in a scratch copy |
| 2-9 | M19 uses `/x/` |
| 2-10, 3-9 | T2 pins with `pnpm add @open-slide/core@2.6.0`; T3 says "can cross" |
| 3-2 | R2; B0 definition |
| 3-3 | R3; spec states the override; T4 records it |
| 3-5, 3-6, 3-7, 3-14 | Spec and T3 corrected; T3 names its verbatim paragraphs |
| 1-9, 2-13 | "Walk a deck" defined; M23 names the deck |
| 1-10, 2-17 | M29 uses Git on `slides/` |
| 1-11, 4-11 | M22 checks palette swatches; R4 adds M31 |
| 1-12, 4-10 | M3 covers the direct dependencies; M3b freezes `pnpm-workspace.yaml` |
| 1-13, 2-20 | M7 states the missing-LICENSE branch |
| 1-19 | R4; M32 |
| 2-12 | M16 states when and how "unchanged" is judged; scratch copy requires T1–T2 committed |
| 2-14 | M5 uses `--dry-run` |
| 2-15 | T3 and the spec agree; file endings stated |
| 2-18 | M26 judges page text after 10 s |
| 2-19 | M10 judges two fields only |
| 3-10 | T3 and T1 reworded; spec notes the cost to authoring speed |
| 3-11 | Spec states Charter rules 3 and 5 are about files; runtime presentation may change (M21, M23 check it still works) |
| 3-15 | Hard rule 1 applies: ticket branches start from `main` at B0 (R2) |
| 3-16 | Browser harness allows equivalents |
| 3-17 | T1's comment names no version |
| 3-18 | "Private deck" defined; spec says repository owner |
| 4-6, 4-14 | T3 names `pnpm dev` and warns off the desktop app |
| 4-7 | Spec orders the work: T1 and T2 before the first `pnpm dev` on 2.6.0; restart any running dev server |

Recorded without a spec change (P2): 1-8 and 4-8 (`/__release-notes` and `/__restart-server` stay
reachable; low impact, and the restart route predates this epic's switches), 1-14 (home's agent
New deck entry and comment mode's agent action disappear with R1's ruling; `pnpm new:deck` and the
`apply-comments` skill remain), 1-15 and 4-9 (`--host` exposure is pre-existing dev-server
behaviour, out of scope; the agent switch closes the agent's share of it), 1-16 and 3-19 (POSIX
only: the repository owner works on macOS; Windows is out of scope), 1-17 (Pages' 404 fallback is
unchanged by this epic), 1-18 (other docs describe export and config fields; not changed), 3-12
(the managed skills are vendored as shipped; OQ-1 blocks behaviour-changing edits made here), 3-20
(the spec argues the update switch is configuration of the shipped package, not a change to it).
