# Grill record — 0008-open-slide-2-6-upgrade

Stage-1 questions put to the repository owner (CXPhoenix) on 2026-12-12, and the answers, quoted.
Base: `origin/main` at `71a9bab`. Epic number 0007 is held for the takedown exception (epic 0006,
Ruling R1), so this epic is 0008.

The request: "針對專案的主架構 https://github.com/open-slide/open-slide 做升級".

## Facts gathered before the questions

| Fact | Source |
|---|---|
| Installed `@open-slide/core` is 2.2.0, range `^2.2.0` | `pnpm ls`; `package.json` at B0 |
| Latest release is 2.6.0 (2026-11-28); 2.3.0–2.6.0 are minor/patch, none marked breaking | `gh release list -R open-slide/open-slide`; release notes 2.3.0–2.6.0 |
| 2.3.0 adds an in-app agent panel driving a local Claude Code or Codex | release notes 2.3.0 (#567) |
| 2.4.0 adds permission modes Supervised / Accept edits / Auto / Full access, Auto by default | release notes 2.4.0 (#648) |
| 2.5.0 adds an embed player at `/s/<slide-id>/embed` and a one-click in-app update | release notes 2.5.0 (#656, #558) |

Correction (stage 3, round 1, finding 3-5): the one-click update is older than 2.5.0. It was added
in 1.12.0 (#230) and 2.2.0 already ships it; 2.5.0 reworked it into a sidebar card with release
notes and a restart. The owner's Q3 decision does not depend on the version that added it.
| 2.6.0 drops the 2–3 page limit on theme demos | release notes 2.6.0 (#668) |

## Round 1

| Q | Question (short) | Recommended | Owner's answer |
|---|---|---|---|
| Q1 | Agent panel: keep the default, limit it to Supervised, or forbid it by rule? | (none; three options offered) | "限制成 Supervised" |

## Finding that reopened Q1

Reading `@open-slide/core@2.6.0` source (tag `@open-slide/core@2.6.0`):

| Fact | Source (path in `packages/core/src/`) |
|---|---|
| The permission mode is stored in the browser's localStorage and defaults to `auto` | `app/lib/agent/use-agent.ts:497-499` |
| The server takes the mode the client sends, `auto` when absent | `agent/runner.ts:234` |
| The only agent config option is `enabled?: boolean` | `config.ts:9-11` |
| With `enabled: false`, `/__agent/status` answers `enabled: false` and every other `/__agent` route 404 | `vite/routes/agent.ts:230-240` |

So Supervised cannot be enforced without changing the framework (Charter rule 4).

## Round 2

| Q | Question (short) | Recommended | Owner's answer |
|---|---|---|---|
| Q2 | Agent panel: (A) document Supervised, each browser picks it; (B) A plus blocking bypass mode in project Claude settings; (C) `agent: { enabled: false }`; (D) patch the framework | C | "直接關掉（C）" |
| Q3 | One-click update: (1) a documented rule only; (2) `OPEN_SLIDE_MANAGED_CORE=1` in the `dev` script, which stops the check and answers the install with 409 | 2 + 1, with a re-check on every upgrade, falling back to 1 if the switch stops working | "2 ＋ 1" |

Facts behind Q3: the in-app update runs `pnpm add @open-slide/core@latest`
(`vite/routes/update.ts:234`); `OPEN_SLIDE_MANAGED_CORE` is the only switch
(`vite/routes/update.ts:325`, `:345`), meant for the open-slide desktop app and undocumented; it
also pins the dev server's base to `/` (`vite/config.ts:75`).

## Convergence

Summary put to the owner: upgrade to `^2.6.0`; run `pnpm sync:skills`; disable the agent panel;
set `OPEN_SLIDE_MANAGED_CORE=1` on `dev`; document both and the upgrade-only-through-an-epic rule;
verify build, every deck and the theme, the two switches, and that embed shows only public decks.
Out: framework changes, existing decks.

Owner's answer: "確認，寫 spec".
