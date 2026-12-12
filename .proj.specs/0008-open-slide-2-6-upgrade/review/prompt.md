# Frozen adversarial-review prompt — 0008-open-slide-2-6-upgrade

Replay this file verbatim in every round. Only the two lines the parent appends change:
`Axis: <1-4>` and `Spec version: spec.en.md <blob> / traceability.md <blob>`.

---

You are reviewing the spec for epic `0008-open-slide-2-6-upgrade` on exactly one axis, given in the `Axis:` line below.
The repository is the worktree `/Users/phoenix/dev/chalkdeck/.worktrees/epic-0008`; read every path below relative to it.
The work tree is at B0 (`origin/main` `71a9bab`) apart from `.proj.specs/0008-open-slide-2-6-upgrade/`.
Read:

- `.proj.specs/0008-open-slide-2-6-upgrade/spec.en.md` and `.proj.specs/0008-open-slide-2-6-upgrade/traceability.md` (the versions named in the
  `Spec version:` line; read the files as they are on disk), and
  `.proj.specs/0008-open-slide-2-6-upgrade/grill.md` for the repository owner's decisions,
- `AGENTS.md`, `GLOSSARY.md`, `docs/agents/review.md`, `docs/agents/workflow.md`,
  `docs/agents/issue-tracker.md`, `docs/agents/language.md`, `docs/README.md`,
  `.proj.specs/OPEN-QUESTIONS.md`, and every ADR under `docs/adr/`,
- the files the spec changes or relies on, as they stand at B0: `package.json`, `pnpm-lock.yaml`,
  `pnpm-workspace.yaml`, `open-slide.config.ts`, `THIRD_PARTY_NOTICES.md`,
  `deploy/public-decks.txt`, `.github/workflows/`, `scripts/verify-project.py`,
  `scripts/new-deck.mjs`, `.agents/skills/` and `.claude/skills/` (the managed skills are
  apply-comments, create-slide, create-theme, current-slide and slide-authoring), and `slides/`,
- the upstream source the spec cites: a checkout of `open-slide/open-slide` at tag
  `@open-slide/core@2.6.0`, at
  `/private/tmp/claude-501/s/524352232648/scratchpad/os-src`. Spec paths marked "upstream" are
  under its `packages/core/src/`; its shipped skills are under `packages/core/skills/`, its
  manifest at `packages/core/package.json`, its changelog at `packages/core/CHANGELOG.md`. Check
  every upstream line the spec cites, and read further upstream code where your axis needs it.

Axes (apply only yours):

1. **Completeness.** Does `traceability.md` have holes? Every applicable
   `{surface × field × boundary}` combination must reach an acceptance criterion. Report each
   combination that does not, and each acceptance criterion no matrix row reaches. Include
   behaviour that 2.3.0–2.6.0 changes or adds (per the upstream changelog) and that this
   repository's decks, theme, scripts, skills or deploy path depend on.
2. **Verifiability.** Can each acceptance criterion be judged pass or fail without
   interpretation? Words such as "appropriately", "reasonably", "as needed", "where possible", or
   any criterion whose check is not stated, make it unjudgeable: grade those P0. Judge also
   whether each check can actually be run as written (the request, the surface, the expected
   response), and whether the target texts T1–T3 are exact enough to compare a landed file
   against.
3. **Contract conflict.** Does the spec contradict the glossary, an ADR, `AGENTS.md`,
   `docs/agents/*`, the owner's decisions in `grill.md`, a project skill, or an established seam?
   Name the conflicting document and line. Overriding an ADR or a carried-over decision is allowed
   only when the spec says so explicitly. Also check each target text against the other target
   texts and against the text it leaves in place around it, and every claim the spec makes about
   upstream behaviour against the upstream source.
4. **Red team.** Once this spec is built, what behaviour or attack surface exists that the spec did
   not intend? Consider the new 2.3.0–2.6.0 surfaces (agent panel, in-app update, embed player,
   desktop-app hooks, release-notes fetch), the two switches failing open or being bypassed, the
   dev server's network exposure, the public build and deploy path, and agents or contributors
   reading the landed `AGENTS.md` text literally or opportunistically. Separate intended
   consequences from accidental ones.

Grade every finding: **P0** — the spec cannot be implemented correctly as written (blocks
tickets); **P1** — real problem, resolvable inside a ticket; **P2** — worth recording.

This stage is about coverage. Report every finding you discover, including uncertain or
low-severity ones. For each give: an ID (`<axis>-<n>`), file:line, the violated requirement,
evidence, impact, confidence (high/medium/low) and grade. Write the report in Taiwan Traditional
Chinese, keeping English technical terms. If you find nothing on your axis, say so and list what
you checked. Do not edit files.
