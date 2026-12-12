# Traceability — 0008 open-slide 2.6.0 upgrade

Source of truth for scope. `spec.en.md` prose is derived from this file. The repository owner's
answers are quoted in `grill.md`.

Glossary terms used here (`GLOSSARY.md`): Repository owner, Deck, Public deck, Allowlist, Theme,
Template work.

## Definitions

**B0.** `71a9bab`, the `origin/main` commit this spec was written against. Line numbers marked "at
B0" were read there.

**Upstream.** The `open-slide/open-slide` repository at tag `@open-slide/core@2.6.0`. Paths marked
"upstream" are under its `packages/core/src/`.

**Managed skills.** The five skills `pnpm sync:skills` writes: apply-comments, create-slide,
create-theme, current-slide and slide-authoring, each a directory under `.agents/skills/` with a
`.claude/skills/<name>` symlink to `../../.agents/skills/<name>`. Upstream's `packages/core/skills/`
holds the same five names, so the set does not change in this epic.

**Dev server.** The process `pnpm dev` starts, reached at `http://localhost:<port>/` from the same
machine.

**Update switch.** The environment variable `OPEN_SLIDE_MANAGED_CORE=1` set by the `dev` script.
Upstream reads it at `vite/routes/update.ts:325` (the check answers `latest: null`) and `:345` (the
install answers 409), and at `vite/config.ts:75` (the dev server's base becomes `/`).

**Agent switch.** `agent: { enabled: false }` in `open-slide.config.ts`. Upstream reads it at
`vite/config.ts:91` and enforces it at `vite/routes/agent.ts:230-240`.

**Control run.** The dev server started without the update switch (`pnpm exec open-slide dev`),
used only to show that the network check works, so that `latest: null` under the switch is caused
by the switch and not by a failed fetch.

**Scratch copy.** A throwaway `git worktree` of the ticket branch, with its own `pnpm install`,
deleted after use. Any request that would install a package if a switch failed runs only there.

**Public build.** What CI produces at B0: `deploy/public-decks.txt` filters `slides/` in a
throwaway checkout, then `pnpm build`. At B0 the allowlist holds one deck, `ctf-competition-practice`;
`slides/` also holds `fhsh-isiphs-demo` and `getting-started`.

## Target texts

### T1 — `open-slide.config.ts`

The config object gains exactly one property after `base`, with this comment above it:

```ts
  // agent panel 停用：它會讓本機 Claude Code／Codex 在 pipeline 之外改 repo，
  // 而且 2.6.0 無法把權限模式鎖在 Supervised。見 AGENTS.md「Updating open-slide」。
  agent: { enabled: false },
```

Nothing else in the file changes.

### T2 — `package.json`

- `scripts.dev` becomes `OPEN_SLIDE_MANAGED_CORE=1 open-slide dev`.
- `dependencies["@open-slide/core"]` becomes `^2.6.0`.
- Nothing else in the file changes: no entry is added or removed, and the `build`, `preview`,
  `sync:skills` and `new:deck` scripts stay as at B0.

### T3 — `AGENTS.md`

Replaces the whole `### Updating open-slide skills` section (from its heading to the end of the
file at B0) with:

````md
### Updating open-slide

`@open-slide/core` is upgraded only as template work: an epic through the pipeline, never from the
dev UI. Two settings keep it that way, and both stay until an epic removes them:

- The `dev` script sets `OPEN_SLIDE_MANAGED_CORE=1`. The dev UI then neither checks npm for a newer
  version nor installs one. Its one-click update would run `pnpm add @open-slide/core@latest`,
  which crosses major versions and rewrites `package.json` and the lockfile outside review.
- `open-slide.config.ts` sets `agent: { enabled: false }`. The in-app agent panel would let a local
  Claude Code or Codex edit this repository outside the pipeline, and as shipped its permission mode
  cannot be held at Supervised.

The open-slide skills live in `.agents/skills/` with `.claude/skills/` symlinks, both written by
`@open-slide/core`. Do not edit them in place, and do not convert the symlinks into copies. Inside
an upgrade epic, pull the new version and its skills with:

```
pnpm up @open-slide/core
pnpm sync:skills
```

`pnpm dev` will also detect drift on startup and offer to sync. `pnpm sync:skills --dry-run` (via `pnpm exec open-slide sync:skills --dry-run`) previews changes without writing.

After `pnpm up`, `pnpm sync:skills`, or a sync accepted when `pnpm dev` starts, check that `node_modules/@open-slide/core/LICENSE` still has the license and copyright line the open-slide entry in `THIRD_PARTY_NOTICES.md` names, and that the skills listed there are still the ones open-slide writes.

Every upgrade epic also checks that the new version still honours both settings: the dev server
answers `/__update-check` with `latest: null` and `POST /__update-package` with 409, and
`/__agent/status` with `enabled: false`. If `OPEN_SLIDE_MANAGED_CORE` stops working, the rule in
the first paragraph still binds; record it in the epic and tell the repository owner.
````

## Matrix

`{surface × field × boundary} → {expected behaviour → AC}`. Every row reaches an AC.

| # | Surface | Field / input | Boundary | Expected behaviour | AC |
|---|---|---|---|---|---|
| M1 | `package.json` | `@open-slide/core` range | at B0 `^2.2.0` | equals T2: `^2.6.0` | AC1 |
| M2 | `package.json` | every other key | any change | none: T2 holds (Charter rule 4) | AC1 |
| M3 | `pnpm-lock.yaml` | resolved `@open-slide/core` | | `2.6.0` | AC1 |
| M4 | CI install | `pnpm install --frozen-lockfile` on Node 22 | upstream engines `^20.19.0 \|\| >=22.12.0` | succeeds | AC1 |
| M5 | managed skills | five directories | content | equal to upstream `packages/core/skills/<name>` as `pnpm sync:skills` writes them | AC2 |
| M6 | managed skills | `.claude/skills/<name>` | type | still a symlink to `../../.agents/skills/<name>` | AC2 |
| M7 | `THIRD_PARTY_NOTICES.md` | open-slide entry | skill set, copyright line | unchanged: same five skills; `node_modules/@open-slide/core/LICENSE` still MIT, "Copyright (c) 2026 Yiwei Ho" | AC2 |
| M8 | `scripts/verify-project.py`, unit tests under `scripts/` | | after the change | PASS; all tests pass | AC2 |
| M9 | `open-slide.config.ts` | `agent` | | equals T1 | AC3 |
| M10 | dev server | `GET /__agent/status` | from localhost | `200`, body `enabled: false`, `providers: []` | AC3 |
| M11 | dev server | any other `/__agent/...` request, e.g. `GET /__agent/sessions` | from localhost | `404`, `agent panel disabled` | AC3 |
| M12 | dev UI (browser) | agent panel | home and a deck page | not shown; no control opens it | AC3 |
| M13 | `package.json` | `scripts.dev` | | equals T2 | AC4 |
| M14 | dev server | `GET /__update-check` | under the update switch | `latest: null`, `outdated: false` | AC4 |
| M15 | dev server | `GET /__update-check` | control run, network up | `latest` is a version string | AC4 |
| M16 | dev server | `POST /__update-package`, no `Origin` header | under the update switch, in a scratch copy | `409`; the scratch copy's `package.json` and lockfile unchanged | AC4 |
| M17 | dev UI (browser) | sidebar update card | under the update switch | not shown | AC4 |
| M18 | dev server | base | under the update switch, `OSD_BASE` unset | `/`, as at B0 | AC4 |
| M19 | `pnpm build` | base | `OSD_BASE` set or unset | as at B0: `OSD_BASE` or `/`; the update switch is not on `build` | AC5 |
| M20 | `pnpm build` | all three decks | local | succeeds | AC5 |
| M21 | dev server (browser) | every page of `ctf-competition-practice`, `fhsh-isiphs-demo`, `getting-started` | | renders; no compile or render error panel; console has no error | AC6 |
| M22 | dev server (browser) | theme `fhsh-isiphs-universal` in the Themes gallery and viewer | | opens; every demo page renders | AC6 |
| M23 | dev server (browser) | present mode on one deck | first and last page | enters, steps, leaves | AC6 |
| M24 | `pnpm new:deck <id>` in a scratch copy | scaffolded deck | | renders its first page in the dev server; the scratch copy is deleted | AC6 |
| M25 | public build (browser, `pnpm preview`) | `/s/ctf-competition-practice` and its `/embed` | public deck | both render | AC7 |
| M26 | public build (browser, `pnpm preview`) | `/s/fhsh-isiphs-demo/embed`, `/s/getting-started/embed` | non-public deck | no page of the deck; upstream `app/routes/embed.tsx:129-149` shows a load error or a loader instead | AC7 |
| M27 | public build | `dist/` | text search for `fhsh-isiphs-demo` and `getting-started` | no match, or each match recorded and shown to come from a dependency rather than from `slides/` | AC7 |
| M28 | `AGENTS.md` | `### Updating open-slide` section | | equals T3; nothing else in the file changes | AC8 |
| M29 | `slides/` | every existing deck | | no file changes (Charter rule 3) | AC9 |

## Self-check

| Check | Result |
|---|---|
| Every matrix row names an AC | yes, AC1–AC9 |
| Every AC has a row | AC1 M1–M4; AC2 M5–M8; AC3 M9–M12; AC4 M13–M18; AC5 M19–M20; AC6 M21–M24; AC7 M25–M27; AC8 M28; AC9 M29 |
| A row whose check could install a package runs in a scratch copy | M16, M24 |
| A null result has a control | M14 by M15 |
| New guarantee vs existing rule | T3 keeps the B0 license check paragraph verbatim; T2 leaves `build` without the switch, so M19 keeps CI's `OSD_BASE` behaviour; AGENTS.md "Do not touch `package.json`, `open-slide.config.ts`" is a slide-authoring rule and this is template work |
| Every surface states which it is | browser rows say so; M10–M11, M14–M16 are HTTP against the dev server; M1–M8, M13, M28–M29 are files |
