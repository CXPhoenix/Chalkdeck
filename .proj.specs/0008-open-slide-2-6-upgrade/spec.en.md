---
epic: 0008-open-slide-2-6-upgrade
status: draft
revision: 2
---

# Spec 0008 — Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off

`traceability.md` holds what this spec does not repeat: the definitions (B0, upstream, managed
skills, private deck, deck title, scratch copy, dev server, control run, the HTTP and browser
harnesses, console error, renders, walk a deck, public build, the two switches), the target texts
T1–T5, the matrix M1–M33 and the self-check. The owner's answers are quoted in `grill.md`; the
stage-3 rulings are in `review/round-1.md` (R1–R4).

Revision 2 applies R1–R4 and the parent fixes listed in `round-1.md`; `traceability.md` ends with
the disposition of every round-1 finding.

## Problem Statement

The repository runs `@open-slide/core` 2.2.0; upstream has shipped 2.6.0. The repository owner
wants the fixes and editor improvements in between: compile and render errors shown in place of a
blank page, PDF and PPTX export fixes, black letterbox bars in present mode, and the redesigned
Themes gallery with no page limit on theme demos.

Two features let the repository change from the dev UI, outside the pipeline. The agent panel
(2.3.0) runs a local Claude Code or Codex that edits files, with a permission mode the browser
chooses and that defaults to Auto (2.4.0). The one-click update, present since 1.12.0 and reworked
in 2.5.0, runs `pnpm add @open-slide/core@latest`, which can cross a major version and rewrites
`package.json` and the lockfile. In 2.2.0 nothing turns either off; 2.6.0 has a documented setting
for the panel and an undocumented variable for the update.

## Solution

Move to `^2.6.0`, pinned to 2.6.0 in the lockfile, and pull the matching managed skills. Turn the
agent panel off with open-slide's documented `agent.enabled` option. Stop the in-app update with
the `OPEN_SLIDE_MANAGED_CORE` variable on the `dev` script only. Write both settings, the rule that
open-slide is upgraded only through an epic, and the check every later upgrade runs into
`AGENTS.md`, and record the decisions and the verification harness in ADR-0010. Then verify the
install, the build, every deck, the theme, PDF export, the error panel, both switches, and that the
public build serves only the public deck.

## User Stories

1. As the repository owner, I want the decks to run on open-slide 2.6.0, so that I get its error
   display, export fixes and theme gallery.
2. As the repository owner, I want the managed skills to match 2.6.0, so that agents author
   against the framework that actually runs.
3. As the repository owner, I want the in-app agent panel unable to act, so that no agent changes
   the repository from the dev UI outside the pipeline.
4. As the repository owner, I want the dev UI unable to upgrade open-slide, so that every upgrade
   passes review.
5. As the repository owner, I want the reason for both settings written where agents read it, so
   that a later epic does not undo them by accident.
6. As an agent running a later upgrade epic, I want a stated check that both settings still work,
   safe to run and with a control, so that a silent upstream change is caught without triggering
   what the settings prevent.
7. As the repository owner, I want the public build to serve only public decks, embed player
   included, so that the allowlist stays the only way a deck becomes reachable.

## Implementation Decisions

- **Dependency.** `@open-slide/core` moves from `^2.2.0` to `^2.6.0` and the lockfile resolves
  2.6.0, produced with `pnpm add @open-slide/core@2.6.0` rather than `pnpm up` (T2). No other
  dependency or workspace setting changes (Charter rule 4). Upstream requires Node
  `^20.19.0 || >=22.12.0`; CI runs pnpm 11 on Node 22.
- **Managed skills.** `pnpm sync:skills` rewrites the five managed skills as upstream ships them.
  The set of names does not change, so the open-slide entry in `THIRD_PARTY_NOTICES.md` stays,
  subject to the license check `AGENTS.md` already requires. These are vendored files, not edits
  made here, so OQ-1 does not apply.
- **Agent panel.** `open-slide.config.ts` gains `agent: { enabled: false }` (T1), a setting
  upstream documents and enforces on the dev server: `/__agent/status` reports disabled and every
  other `/__agent` route answers 404. Deck pages still offer the panel, which then shows only a
  disabled notice; the repository owner accepts that as off (R1). Its side effects are intended:
  the home page's agent "New deck" entry and comment mode's agent action disappear;
  `pnpm new:deck` and the `apply-comments` skill remain. The cost is authoring speed, which the
  Charter ranks first; the owner chose publishing safety here. Rejected: per-browser Supervised
  (not enforceable), blocking bypass mode in project Claude settings (still allows Auto and Accept
  edits, and constrains the owner's own sessions), patching the framework (Charter rule 4).
- **In-app update.** The `dev` script becomes `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev` (T2). Setting
  an environment variable the shipped package reads is configuration, not a change to the package,
  so Charter rule 4 holds. The variable is meant for the open-slide desktop app and undocumented,
  so the written rule is the fallback. Its other effect, pinning the dev server's base to `/`, is
  stated in T1's comment. `build`, `preview`, `sync:skills` and `new:deck` stay as they are, so
  CI's `OSD_BASE` handling does not change. The `dev` script needs a POSIX shell; the repository
  owner works on macOS.
- **Order of work.** T1 and T2 land in the same commit as the dependency change, before the first
  `pnpm dev` on 2.6.0, and any dev server already running is restarted, because open-slide reads
  its config only at startup.
- **Documentation.** `AGENTS.md`'s `### Updating open-slide skills` section becomes
  `### Updating open-slide` (T3): the upgrade-through-an-epic rule, why each setting exists, how to
  start the dev server, the desktop-app warning, the install commands, B0's drift and license
  paragraphs verbatim, and the re-check every later upgrade epic runs, with its fallbacks.
  ADR-0010 (T4, indexed by T5) records the two decisions and the harness; 0009 is held for epic
  0007.
- **Embed player and Themes on the public site.** Nothing changes for them. The embed route shows
  only decks in the build, and the public build removes private decks before `pnpm build`. The
  public site also serves `/themes`, as it did at B0; the theme is shared work, not a deck, so
  that is intended (M31).
- **Charter rules 3 and 5** are about a deck's files. The upgrade changes how decks are presented
  at runtime (present-mode fade, letterbox); M21 and M23 check the delivered deck still works, and
  no file under `slides/` changes.

## Testing Decisions

- **The test gates are overridden for this epic (owner ruling R3).** The behaviour belongs to a
  dependency and is configured by two files, so there is no unit seam and no red step. Each
  ticket still has a test plan table the repository owner approves before the first check, listing
  matrix rows with their surface, harness and expected result; the coverage report table is
  replaced by a table of measured results, one line per row. This overrides AGENTS.md hard rule 2
  and the red → green loop of workflow stage 5, and whichever stage-5 text epic 0006 lands, for
  this epic's tickets only.
- Each check runs on the surface the matrix names: a file, Git, a CLI, HTTP against the dev
  server, or the browser. The harnesses are defined in `traceability.md` and recorded in T4.
- `latest: null` counts only beside a valid control run. Every check that could install a package
  or delete files if a switch failed runs only in a scratch copy, which is removed afterwards.
- Regression: `python3 scripts/verify-project.py` and the `scripts/` unit tests pass (M8).
- Prior art: epics 0004 and 0005 recorded verifier output and manual checks in ticket Comments;
  this epic records its measured results the same way.

## Acceptance Criteria

- **AC1.** `package.json` matches T2 and nothing else in it changes; the lockfile resolves
  `@open-slide/core` 2.6.0 and the other direct dependencies as at B0; `pnpm-workspace.yaml` is
  unchanged; in a scratch copy `pnpm install --frozen-lockfile` succeeds with pnpm 11 on Node
  22.13 or later (M1–M4).
- **AC2.** `pnpm exec open-slide sync:skills --dry-run` reports the five managed skills unchanged;
  they remain symlinked; the LICENSE check of M7 passes with `THIRD_PARTY_NOTICES.md` unchanged;
  the verifier and the `scripts/` unit tests pass (M5–M8).
- **AC3.** `open-slide.config.ts` equals T1; the dev server answers `/__agent/status` with
  `enabled: false` and `providers: []`, and the two requests of M11 with 404; on page 1 of
  `getting-started` the agent panel shows only the disabled notice of M12 (M9–M12).
- **AC4.** `scripts.dev` matches T2; in a scratch copy, under `pnpm dev`, `/__update-check` answers
  `latest: null` while a valid control run answers a version, and `POST /__update-package` answers
  409 with the scratch copy unchanged; with `OSD_BASE=/x/` set, the dev server still serves at `/`
  (M13–M16, M18).
- **AC5.** `pnpm build` succeeds; it writes asset URLs under `OSD_BASE` when set and under `/`
  when not (M19–M20).
- **AC6.** In the dev server, walking each of the three decks, every page renders; the theme
  gallery and every page of `fhsh-isiphs-universal`'s viewer render; present mode works on
  `ctf-competition-practice`; Export as PDF builds one print frame per page on each deck; a deck
  scaffolded by `pnpm new:deck` in a scratch copy renders, shows the error panel when broken, and
  renders again when fixed (M21–M24, M30, M32).
- **AC7.** In the public build, `slides/` holds only `ctf-competition-practice` after the filter,
  that deck and its embed render, the embeds of the two private decks show neither deck title,
  `dist/` holds neither deck title, and `/themes` renders as recorded in M31 (M25–M27, M31).
- **AC8.** `AGENTS.md` matches T3 for the replaced section and nothing else in it changes;
  `docs/adr/0010-open-slide-upgrade-switches.md` equals T4; `docs/README.md` gains T5's line only
  (M28, M33).
- **AC9.** `git diff <B0> -- slides/` at the ticket's HEAD and `git status --porcelain -- slides/`
  after the checks both print nothing (M29).

## Out of Scope

- Changing `@open-slide/core` source, or patching it (Charter rule 4).
- Any change to an existing deck (Charter rule 3), the allowlist, or the deploy workflow.
- Using the embed player, PPTX export, or other new features in decks; checking PPTX or HTML
  export, and the PDF file that the OS print dialog writes.
- `@open-slide/cli` (the scaffolder), which this repository does not depend on; the open-slide
  desktop app.
- `/__release-notes`, `/__restart-server` and dev-server exposure under `--host`, which the switches
  do not govern (round 1: 1-8, 1-15, 4-8, 4-9).
- Windows: the `dev` script needs a POSIX shell.
- The stale local `main` and the uncommitted changes on `chore/adopt-harness-agile` in the main
  checkout.

## Further Notes

- Tickets open only after epic 0006's T-0009 lands on `main` (R2); this spec is then rebased and
  B0 moves to that commit, as `traceability.md` defines.
- Re-enabling the agent panel later is its own epic, which would also have to settle how its
  permission mode is held.
- If a later open-slide version documents a supported way to turn off the update check, a later
  upgrade epic should replace the variable with it and amend ADR-0010.
