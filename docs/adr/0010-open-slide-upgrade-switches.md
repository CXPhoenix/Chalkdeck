---
status: accepted
date: 2026-12-13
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
