---
epic: 0008-open-slide-2-6-upgrade
status: draft
revision: 6
---

# Spec 0008 — Upgrade open-slide to 2.6.0 with the agent panel and in-app update switched off

`traceability.md` holds what this spec does not repeat: the definitions (B0, upstream, managed
skills, private deck, deck title, scratch copy and its groups, dev server and restart, control run,
the HTTP and browser harnesses, console error, renders, walk a deck, switch gate, public build, the
two switches, allowed paths), the target texts T1–T5, the matrix M1–M37 and the self-check. The
owner's answers are quoted in `grill.md`; the stage-3 rulings are in `review/round-1.md` (R1–R4)
and `review/round-2.md` (S1–S4).

Revision 3 applies S1–S3 and the parent fixes for round 2. Under S4 it is self-checked and not
reviewed again; `traceability.md` ends with the disposition of every round-1 and round-2 finding.

Revision 4 applies the stage-4 ruling of 2026-12-12: the epic lands in two tickets, and the
ticket that carries only T3, T4 and T5 is documentation-only. Like revision 3 it is self-checked
and not reviewed again; `traceability.md` records the ruling under "Stage-4 ruling".

Revisions 5 and 6 change no AC in this file. In `traceability.md` they record three rulings made
during T-0010 (2026-12-13): the console-error rule gains one exclusion for a React development
warning, at most once per fresh navigation, which bears on AC6 and AC7 through Renders; M8 and
M34 run last on a committed HEAD; and the ticket's amended checks are approved as committed text.

## Problem Statement

The repository runs `@open-slide/core` 2.2.0; upstream has shipped 2.6.0. The repository owner
wants the fixes and editor improvements in between: compile and render errors shown in place of a
blank page, PPTX export fixes, black letterbox bars in present mode, and the redesigned Themes
gallery with no page limit on theme demos.

Two features let the repository change from the dev UI with no other tool and no review. The agent
panel (2.3.0) runs a local Claude Code or Codex that can edit any file, with a permission mode the
browser chooses and that defaults to Auto (2.4.0). The one-click update, present since 1.12.0 and
reworked in 2.5.0, runs `pnpm add @open-slide/core@latest`, which can cross a major version, then
syncs the managed skills and restarts the dev server. In 2.2.0 nothing turns either off; 2.6.0 has
a documented setting for the panel and an undocumented variable for the update. The dev UI's visual
editor and asset manager also write files; they predate 2.2.0, act only on what the person in front
of them chooses, and are outside this epic.

## Solution

Move to `^2.6.0`, pinned to 2.6.0 in the lockfile, and pull the matching managed skills. Turn the
agent panel off with open-slide's documented `agent.enabled` option. Stop the in-app update with
the `OPEN_SLIDE_MANAGED_CORE` variable on the `dev` script only. Write both settings, the rule that
open-slide is upgraded only through an epic, the restart rule and the check every later upgrade
runs into `AGENTS.md`, and record the decisions, their consequences and the verification harness in
ADR-0010. Then verify the install, the build, every deck, the home page, the theme, PDF export, the
error panel, both switches, and that the public build serves only the public deck.

## User Stories

1. As the repository owner, I want the decks to run on open-slide 2.6.0, so that I get its error
   display, export fixes and theme gallery.
2. As the repository owner, I want the managed skills to match 2.6.0, so that agents author
   against the framework that actually runs.
3. As the repository owner, I want the in-app agent panel unable to act, so that no agent changes
   the repository from the dev UI without the review either delivery track requires.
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
  `^20.19.0 || >=22.12.0`; CI runs pnpm 11 on Node 22. An install that warns about ignored build
  scripts stops the ticket for the repository owner (M4).
- **Managed skills.** `pnpm sync:skills` rewrites the five managed skills as upstream ships them.
  The set of names does not change, so the open-slide entry in `THIRD_PARTY_NOTICES.md` stays,
  subject to the license check `AGENTS.md` already requires. These are vendored files, not edits
  made here, so OQ-1 does not apply.
- **Agent panel.** `open-slide.config.ts` gains `agent: { enabled: false }` (T1), a setting
  upstream documents and enforces on the dev server: `/__agent/status` reports disabled and every
  other `/__agent` route answers 404. Deck pages still offer the panel; opened, it shows its fixed
  heading and description and a disabled notice, with no provider card, Connect button or message
  input. The repository owner accepts that as off (R1, S1). Intended side effects: the home page's
  agent "New deck" entry and comment mode's agent action disappear; `pnpm new:deck` and the
  `apply-comments` skill remain. The cost is authoring speed, which the Charter ranks first; the
  owner chose to keep unreviewed change out of the repository (`grill.md`, Q2). Rejected: per-browser
  Supervised (not enforceable), blocking bypass mode in project Claude settings (still allows Auto
  and Accept edits, and constrains the owner's own sessions), patching the framework (Charter
  rule 4).
- **In-app update.** The `dev` script becomes `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev` (T2).
  Setting an environment variable the shipped package reads is configuration, not a change to the
  package, so Charter rule 4 holds. The variable is set by the open-slide desktop app and
  undocumented, so the written rule is the fallback. It also pins the base to `/` for any command
  that runs with it; only `dev` does, so `build` and `preview` keep reading `OSD_BASE`, and T1's
  comment and T3 say not to export the variable. The `dev` script needs a POSIX shell; the
  repository owner works on macOS.
- **Order of work.** T1, T2 and the lockfile change land in one commit (M35), before the first
  `pnpm dev` on 2.6.0, and any dev server already running is restarted, because open-slide reads
  `package.json` scripts and its config only when the process starts. T3 carries the same restart
  rule for every checkout.
- **Documentation.** `AGENTS.md`'s `### Updating open-slide skills` section becomes
  `### Updating open-slide` (T3): the upgrade-through-an-epic rule, why each setting exists, how to
  start and restart the dev server, the desktop-app warning, the install commands, B0's drift
  paragraph verbatim and its license paragraph with `pnpm up` replaced by `pnpm add`, and the
  re-check every later upgrade epic runs, with its fallbacks. ADR-0010 (T4, indexed by T5) records
  the two decisions, the rejected options, the consequences and the harness; 0009 is held for epic
  0007.
- **Embed player and Themes on the public site.** Nothing changes for them. The embed route shows
  only decks in the build, and the public build removes private decks before `pnpm build`. The
  public site also serves `/themes`, as it did at B0; the theme page shows the path
  `slides/fhsh-isiphs-demo/index.tsx` and no deck content, which the repository owner accepts
  (S3, M31).
- **Charter rules 3 and 5** are read as rules about a deck's files. The upgrade changes how decks
  are presented at runtime (present-mode fade, letterbox); M21 and M23 check the delivered deck
  still works, no file under `slides/` changes, and T4 records this reading.

## Testing Decisions

- **The red step and the coverage report table are overridden for this epic (owner ruling R3).**
  The behaviour belongs to a dependency and is configured by two files, so there is no unit seam
  and no red step. The ticket that carries T1 and T2 is a code ticket. The ticket that carries only
  T3, T4 and T5 is documentation-only (`docs_only: true`, `verbatim: true`) and follows its
  approved acceptance checklist, so this override does not apply to it (stage-4 ruling).
  Everything else in hard rule 2, workflow stage 5 and `/implement` still applies to the code
  ticket, including whatever epic 0006 lands: the test plan table is
  approved by the repository owner, with the approval recorded as those rules require, before the
  first check runs; it lists matrix rows with their surface, harness and expected result. In place
  of the red → green loop the ticket runs the listed checks, and in place of the coverage report
  table it records a table of measured results, one line per row. The override applies to this
  epic's code ticket only and is not a precedent (T4).
- Each check runs on the surface the matrix names: a file, Git, a CLI, HTTP against the dev
  server, or the browser. The harnesses are defined in `traceability.md` and recorded in T4.
- `latest: null` counts only between two valid control runs, and the private-title search counts
  only beside a successful public-title search. Every check that could install a package or delete
  files if a switch failed runs in its own scratch copy, with a cwd guard; browser checks in the
  working checkout wait for the switch gate.
- Regression: `python3 scripts/verify-project.py` and the `scripts/` unit tests pass on the final
  HEAD (M8).
- Prior art: epics 0004 and 0005 recorded verifier output and manual checks in ticket Comments;
  this epic records its measured results the same way.

## Acceptance Criteria

- **AC1.** `package.json` matches T2 and nothing else in it changes; the lockfile resolves
  `@open-slide/core` 2.6.0 and the other direct dependencies as at B0; `pnpm-workspace.yaml` is
  unchanged; in a scratch copy `pnpm install --frozen-lockfile` succeeds without an ignored-builds
  warning on pnpm 11 and Node 22.13 or a later 22.x; T1, T2 and the lockfile change share one
  commit (M1–M4, M35).
- **AC2.** On the committed HEAD, `pnpm exec open-slide sync:skills --dry-run` reports the five
  managed skills unchanged; they remain symlinked; the LICENSE check of M7 passes with
  `THIRD_PARTY_NOTICES.md` unchanged; the verifier and the `scripts/` unit tests pass on the final
  HEAD (M5–M8).
- **AC3.** `open-slide.config.ts` equals T1; the dev server answers `/__agent/status` with
  `enabled: false` and `providers: []`, and the two requests of M11 with 404; on page 1 of
  `getting-started` the agent panel contains the disabled notice and no Connect button, provider
  card or text input (M9–M12).
- **AC4.** `scripts.dev` matches T2; in the switch copy, under `pnpm dev`, `/__update-check` answers
  `latest: null` between two valid control runs, and `POST /__update-package` answers 409 with the
  copy unchanged; with `OSD_BASE=/x/` set, the dev server still serves at `/` (M13–M16, M18).
- **AC5.** `pnpm build` succeeds; the root-relative `src` and `href` attributes of
  `dist/index.html` start with `OSD_BASE` when it is `/x/` and do not when it is unset (M19–M20).
- **AC6.** Behind the switch gate, in the dev server: the home page lists the three decks; walking
  each deck, every page renders; the theme gallery and every page of `fhsh-isiphs-universal`'s
  viewer render; present mode on `ctf-competition-practice` reaches its last step and leaves;
  Export as PDF builds one print frame per page on each deck. In the scaffold copy, a deck from
  `pnpm new:deck` renders, shows the error panel when broken, and renders again when fixed and
  reloaded (M21–M24, M30, M32, M36).
- **AC7.** In the public build, `slides/` holds only `ctf-competition-practice` after the filter;
  the home page, that deck and its embed render; the embeds of the two private decks show neither
  private deck title; `dist/` holds the public deck title and neither private one; `/themes`
  renders as M31 records (M25–M27, M31).
- **AC8.** `AGENTS.md` matches T3 for the replaced section and nothing else in it changes;
  `docs/adr/0010-open-slide-upgrade-switches.md` equals T4 dated by its commit; `docs/README.md`
  gains T5's line only (M28, M33).
- **AC9.** `git diff <B0> HEAD -- slides/` and `git status --porcelain -- slides/` after the checks
  print nothing; every path in `git diff --name-only <B0> HEAD` is an allowed path; no scratch copy
  remains (M29, M34, M37).

## Out of Scope

- Changing `@open-slide/core` source, or patching it (Charter rule 4).
- Any change to an existing deck (Charter rule 3), the allowlist, the deploy workflow, themes or
  global assets; AC9 enforces this through the allowed paths.
- Using the embed player, PPTX export, or other new features in decks; checking PPTX or HTML
  export, and the PDF file that the OS print dialog writes.
- `@open-slide/cli` (the scaffolder), which this repository does not depend on; the open-slide
  desktop app.
- `/__release-notes`, `/__restart-server`, the visual editor and asset manager, and dev-server
  exposure under `--host`, which the switches do not govern.
- A standing verifier check that T1 and T2 stay in place (round 2, 4-6): it would change the
  verifier, which is code outside this epic.
- Windows: the `dev` script needs a POSIX shell.
- The stale local `main` and the uncommitted changes on `chore/adopt-harness-agile` in the main
  checkout.

## Further Notes

- Stages 1–3 of this epic ran while epics 0002 (T-0004, T-0005) and 0006 (T-0009) still had open
  tickets, against AGENTS.md's "Finish an epic, then return to stage 1". Under R2 the repository
  owner deferred this epic's tickets until T-0009 lands; epic 0002's open tickets have no ruling.
- Re-enabling the agent panel later is its own epic, which would also have to settle how its
  permission mode is held.
- If a later open-slide version documents a supported way to turn off the update check, a later
  upgrade epic should replace the variable with it and amend ADR-0010.
