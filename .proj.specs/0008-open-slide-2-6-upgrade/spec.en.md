---
epic: 0008-open-slide-2-6-upgrade
status: draft
revision: 1
---

# Spec 0008 — Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off

`traceability.md` holds what this spec does not repeat: the definitions (B0, upstream, managed
skills, dev server, update switch, agent switch, control run, scratch copy, public build), the
target texts T1–T3, the matrix M1–M29 and the self-check. The owner's answers are quoted in
`grill.md`.

## Problem Statement

The repository runs `@open-slide/core` 2.2.0; upstream has shipped 2.6.0. The author wants the
fixes and editor improvements in between: compile and render errors shown in place of a blank page,
PPTX export fixes, black letterbox bars in present mode, the redesigned Themes gallery with no page
limit on theme demos.

The same releases add two features that would let the repository change outside the pipeline. The
agent panel (2.3.0) runs a local Claude Code or Codex that edits files, with a permission mode the
browser chooses and that defaults to Auto (2.4.0). The one-click update (2.5.0) runs
`pnpm add @open-slide/core@latest`, which can cross a major version and rewrites `package.json` and
the lockfile. As shipped, neither the agent's mode nor the update can be pinned in project
configuration, except through the two switches this epic uses.

## Solution

Move to `^2.6.0` and pull the matching managed skills. Turn the agent panel off with open-slide's
own `agent.enabled` option. Stop the in-app update with the `OPEN_SLIDE_MANAGED_CORE` switch on the
`dev` script only. Write both settings and the rule behind them, that upgrades happen only through
an epic, into `AGENTS.md`, together with a check every later upgrade runs. Then verify the build,
every deck, the theme, both switches, and that the new embed player shows only public decks in the
public build.

## User Stories

1. As the author, I want the decks to run on open-slide 2.6.0, so that I get its error display,
   export fixes and theme gallery.
2. As the author, I want the managed skills to match 2.6.0, so that agents author against the
   framework that actually runs.
3. As the repository owner, I want the in-app agent panel unavailable, so that no agent edits the
   repository outside the pipeline.
4. As the repository owner, I want the dev UI unable to upgrade open-slide, so that every upgrade
   passes review.
5. As the repository owner, I want the reason for both settings written where agents read it, so
   that a later epic does not undo them by accident.
6. As an agent running a later upgrade epic, I want a stated check that both settings still work,
   so that a silent upstream change is caught.
7. As the repository owner, I want the embed player to show only public decks, so that the
   allowlist stays the only way a deck becomes reachable.

## Implementation Decisions

- **Dependency.** `@open-slide/core` moves from `^2.2.0` to `^2.6.0`; the lockfile resolves 2.6.0.
  No other dependency is added, removed or changed (Charter rule 4). Upstream requires Node
  `^20.19.0 || >=22.12.0`; CI uses Node 22.
- **Managed skills.** `pnpm sync:skills` rewrites the five managed skills. They are taken as
  upstream ships them, not edited. The set of names does not change, so the open-slide entry in
  `THIRD_PARTY_NOTICES.md` stays as it is, subject to the license check `AGENTS.md` already
  requires.
- **Agent panel.** `open-slide.config.ts` gains `agent: { enabled: false }` (T1). This is a
  field of open-slide's exported `OpenSlideConfig` type (upstream `config.ts:9-11`; the README does
  not mention it); it is enforced on the dev server, not only hidden in the UI. Rejected: per-browser Supervised (not enforceable), blocking bypass mode in project Claude
  settings (still allows Auto and Accept edits, and constrains the owner's own Claude Code
  sessions), patching the framework (Charter rule 4).
- **In-app update.** The `dev` script becomes `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev` (T2). The
  switch is meant for the open-slide desktop app and is undocumented, so it may change; the
  documented rule is the fallback. Its one other effect, pinning the dev server's base to `/`,
  matches what `dev` uses at B0. `build`, `preview`, `sync:skills` and `new:deck` stay as they are,
  so CI's `OSD_BASE` handling does not change.
- **Documentation.** `AGENTS.md`'s `### Updating open-slide skills` section becomes
  `### Updating open-slide` (T3): the upgrade-through-an-epic rule, why each setting exists, the
  B0 skill and license guidance kept verbatim, and the re-check every later upgrade epic runs. No
  ADR: both settings are one-line reversals, and the reason lives next to the rule.
- **Embed player.** Nothing changes for it. It is a client route that shows only decks in the
  build, and the public build already removes non-allowlisted decks before `pnpm build`.

## Testing Decisions

- There is no unit seam: the behaviour is a dependency's, configured by two files. Each AC is
  checked on the surface that runs it, and the report names that surface: files, HTTP against the
  dev server, or the browser (through `/agent-browser`).
- The update check returning `latest: null` is only meaningful next to a control run without the
  switch that returns a version (M15).
- A request that would install a package if a switch failed (M16), and the `new:deck` scaffold
  (M24), run only in a scratch copy, which is deleted afterwards.
- Regression: `python3 scripts/verify-project.py` and
  `python3 -m unittest discover -s scripts -p 'test_*.py'` pass, as before.
- Prior art: epic 0005 and 0006 tickets record verifier output and manual checks in the ticket's
  Comments; this epic records its HTTP responses and browser checks the same way.

## Acceptance Criteria

- **AC1.** `package.json` matches T2 for `@open-slide/core` and nothing else in its dependencies
  changes; the lockfile resolves `@open-slide/core` 2.6.0; `pnpm install --frozen-lockfile`
  succeeds on Node 22 (M1–M4).
- **AC2.** The managed skills equal what `pnpm sync:skills` writes from 2.6.0 and remain symlinked;
  the license and skill-set check in `AGENTS.md` passes with `THIRD_PARTY_NOTICES.md` unchanged;
  the verifier and the `scripts/` unit tests pass (M5–M8).
- **AC3.** `open-slide.config.ts` matches T1; the dev server answers `/__agent/status` with
  `enabled: false` and other `/__agent` requests with 404; the dev UI shows no agent panel (M9–M12).
- **AC4.** `scripts.dev` matches T2; under it the dev server answers `/__update-check` with
  `latest: null` while a control run returns a version; `POST /__update-package` in a scratch copy
  answers 409 and leaves its `package.json` and lockfile unchanged; the dev UI shows no update card;
  the dev base is `/` (M13–M18).
- **AC5.** `pnpm build` succeeds and uses `OSD_BASE` as at B0 (M19–M20).
- **AC6.** Every page of the three decks and every demo page of `fhsh-isiphs-universal` render in
  the dev server without an error panel or console error; present mode works on one deck; a deck
  scaffolded by `pnpm new:deck` in a scratch copy renders (M21–M24).
- **AC7.** In the public build served by `pnpm preview`, the public deck and its embed render, the
  embed URLs of the two non-public decks show none of their pages, and `dist/` holds no text from
  them as M27 states (M25–M27).
- **AC8.** `AGENTS.md` matches T3 for the replaced section, and nothing else in it changes (M28).
- **AC9.** No file under `slides/` changes (M29).

## Out of Scope

- Changing `@open-slide/core` source, or patching it (Charter rule 4).
- Any change to an existing deck (Charter rule 3), the allowlist, or the deploy workflow.
- Using the embed player, the PPTX export, or other new features in decks.
- `@open-slide/cli` (the scaffolder), which this repository does not depend on.
- The open-slide desktop app.
- The local `main` branch being behind `origin/main`, and the uncommitted changes on
  `chore/adopt-harness-agile` in the main checkout: housekeeping outside this epic.

## Further Notes

- Re-enabling the agent panel later is its own epic, which would also have to settle how its
  permission mode is held.
- Neither switch is in upstream's README. If a later open-slide version documents a supported way to turn off the update check, a later
  upgrade epic should replace the update switch with it.
