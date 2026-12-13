---
id: T-0011
title: Write the open-slide upgrade rules and ADR-0010
epic: 0008-open-slide-2-6-upgrade
status: done
blocked_by: [T-0010]
docs_only: true
verbatim: true
---

## Context

T-0010 lands open-slide 2.6.0 with the agent panel and the in-app update switched off. This ticket
writes down why both settings exist, the rule that open-slide is upgraded only through an epic, the
restart rule, and the re-check every later upgrade epic runs, where agents read them, and records
the decisions in ADR-0010. Spec `.proj.specs/0008-open-slide-2-6-upgrade/spec.en.md` (revision 6)
gives every text in full in `traceability.md` (T3–T5, with T4 as amended by the stage-4 ruling).

This is a documentation-only ticket: every region it lands is prose in `AGENTS.md`, an ADR and
`docs/README.md`. It is blocked by T-0010 so that the text describes settings already on `main`.
It follows its approved acceptance checklist (workflow stage 5); the R3 override does not apply to
it.

## Deliverable

Lands T3, T4 and T5. All three are verbatim regions:

- `AGENTS.md`: from the `### Updating open-slide` heading to the end of the file, replacing B0's
  `### Updating open-slide skills` section (T3).
- `docs/adr/0010-open-slide-upgrade-switches.md`: the whole file, T4 with `{ADR_DATE}` replaced by
  the date of the commit that adds the file (T4).
- `docs/README.md`: the one line T5 adds, directly after the line for the highest-numbered ADR
  below 0010 (T5).

No other file changes outside this ticket file and the epic's review and report files.

## Acceptance criteria

Traced to `traceability.md`; judged against B0 `a43482af0b264121b645748d6fb948f7b171605a` as M28
and M33 state, and against this ticket's latest recorded B for scope.

- **AC8.** `AGENTS.md` matches T3 for the replaced region and nothing else in it changes (M28);
  `docs/adr/0010-open-slide-upgrade-switches.md` equals T4 with `{ADR_DATE}` equal to
  `git log --diff-filter=A --format=%cs -- <file>`, and `docs/README.md` gains T5's line only
  (M33).
- **AC2 (M8).** `python3 scripts/verify-project.py` passes and the `scripts/` unit tests pass on
  this ticket's final HEAD.
- **AC9 (M34).** Every path in `git diff --name-only <B0> HEAD` is an allowed path.

The acceptance checklist is written into this file at stage 5 and approved before any other file
changes. Each verbatim region is compared with its target text by a script whose source and full
output go in this ticket.

## 給使用者（zh-TW）

這張票把 spec 逐字給出的三段文字落地：

- `AGENTS.md` 的「Updating open-slide」段落（T3）：只透過 epic 升級 open-slide、兩個開關存在的理由、dev server 怎麼啟動和重啟、不要用 open-slide 桌面 app，以及之後每次升級都要跑的開關檢查。
- ADR-0010（T4，已套用 stage 4 修改）：記錄兩項決定、被否決的方案、後果和驗證 harness。
- `docs/README.md` 的 ADR-0010 索引行（T5）。

這張票要等 T-0010 落地才開始，讓文件描述的是已經生效的設定。它是純文件票，照你核准的 checklist 執行，逐字段落用 script 比對。正文以英文為準。

## Comments

### 2026-12-12 — Stage 4 breakdown approval

Question put to the repository owner through the question tool: "Epic 0008 要怎麼拆票？", with
option A, one code ticket carrying T1–T5 (recommended), and option B, T-0010 as a code ticket for
T1, T2, the lockfile and the managed skills plus this ticket (`docs_only: true`, `verbatim: true`,
T3–T5, blocked by T-0010), which needs the spec and T4 amended. The owner answered: "B：兩張票".

The parent then showed the spec amendments E1–E4 and the two-ticket table: T-0010; and this ticket,
`docs_only: true` and `verbatim: true` with the three regions listed under Deliverable, blocked by
T-0010, carrying M28 and M33, plus M8 and M34 on its own final HEAD (AC8; AC2's M8 and AC9's M34).
The question was: "E1–E4 的修改文字（含不重新審查），和上面這兩張票的拆法，要照這樣核准嗎？" The
owner answered: "核准".

The ruling and amendments are recorded in `traceability.md`, "Stage-4 ruling (2026-12-12)".

### 2026-12-13 — B

B = `49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc` (`origin/main` after PR #20). The branch
`tickets/T-0011/open-slide-upgrade-docs` starts there. T-0010, this ticket's only blocker, is `done`
on `main` (merged in PR #19 as `3ea241e`). `AGENTS.md`, `docs/README.md` and `docs/adr/` are identical
at B0 `a43482a` and B (`git diff --stat a43482a 49e78fa -- AGENTS.md docs/README.md docs/adr/` prints
nothing), so judging M28 and T5's placement against B0, as the matrix says, gives the same regions.

### 2026-12-13 — Checks at B, before the first change

All three checks exit 0 at B, so no item's Expected has to quote a failure. Script `checks.py`
(recorded under the checklist) run as `python3 -I <script>` from the repository root:

````
HEAD 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc
git status --porcelain: ''
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 9.842s

OK
(exit 0)
$ python3 scripts/check_style_skills.py
PASS: 5 style skills match the baseline generated from d1c8857
(exit 0)
all three exit 0: True
````

### 2026-12-13 — Acceptance checklist

Every item runs on a committed tree (`git status --short` lists nothing but this file), in order; there
is no red. No item is marked `(stage 8)`: the regions are prose, and their landed text is the surface.
The three scripts below run from the repository root as `python3 -I <script>`; their sources are
recorded here and their full output goes into Result. The landing itself writes the regions with
`apply.py` (below) from `traceability.md` at B, with `{ADR_DATE}` set to the date of the landing
commit, then commits; no region is typed by hand.

| # | Acceptance criterion | How it is checked | Expected | Result |
|---|---|---|---|---|
| 1 | AC8 (M28): `AGENTS.md` matches T3 for the replaced region and nothing else changes | `compare.py`, item 1 | text before the region unchanged from B: True; region from `### Updating open-slide` to the end equals T3: True; LF only and one final newline: True | `c7b5907`, `compare.py` exit 0 (output under "Landing and checklist results"): before the region unchanged (13770 chars) True; region equals T3 True; LF and one final newline True — equals Expected; rerun `154e219` (`compare.py` exit 0): True, True, True — equals Expected |
| 2 | AC8 (M33): the ADR equals T4 with `{ADR_DATE}` equal to `git log --diff-filter=A --format=%cs -- <file>` | `compare.py`, item 2 | exactly one adding commit; file equals T4 with that date: True; LF and one final newline: True | `c7b5907`, `compare.py` exit 0: one adding commit, `2026-12-13`; equals T4 with that date True; LF and one final newline True — equals Expected; rerun `154e219`: one adding commit `2026-12-13`; True; True — equals Expected |
| 3 | AC8 (M33): `docs/README.md` gains T5's line only, directly after the highest-numbered ADR line below 0010 as at B | `compare.py`, item 3 | anchor is the `ADR-0008` line (line 43); README equals B's with T5 inserted after it: True; LF and one final newline: True | `c7b5907`, `compare.py` exit 0: anchor line 43 (`ADR-0008`); README equals B's with T5 after it True; LF and one final newline True — equals Expected; rerun `154e219`: anchor line 43; True; True — equals Expected |
| 4 | Scope: `git diff <B>...HEAD --name-only` lists only the Deliverable files, this ticket file, and the epic's review and report files | `paths.py`, item 4 | `AGENTS.md`, `docs/README.md`, `docs/adr/0010-open-slide-upgrade-switches.md`, this ticket file; `PASS` (old Expected, kept). **Revised 2026-12-13, owner-approved:** the three Deliverable files, this ticket file, and this ticket's security review report `review/security-T-0011.md` under the epic; `PASS` | `c7b5907`, `paths.py` exit 0: 4 paths (the three Deliverable files and this ticket file), `PASS` — equals Expected; rerun `154e219` (`paths.py` exit 0): 5 paths, the four above plus `.proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0011.md`; `PASS` — differs from the old Expected, equals the revised Expected |
| 5 | AC9 (M34): every path in `git diff --name-only <B0> HEAD` is an allowed path | `paths.py`, item 5 | every path allowed; `PASS` | `c7b5907`, `paths.py` exit 0: 20 paths, all allowed, `PASS` — equals Expected; rerun `154e219`: 21 paths, all allowed, `PASS` — equals Expected |
| 6 | AC2 (M8), and the last item: `verify-project.py`, the `scripts/` unit tests and `check_style_skills.py` exit 0 (no skill's files change, so no skill tests) | `checks.py` | each `(exit 0)`; `all three exit 0: True` | `c7b5907`, `checks.py` exit 0: each `(exit 0)`, `all three exit 0: True` — equals Expected; rerun `154e219` (`checks.py` exit 0): each `(exit 0)`, `all three exit 0: True` — equals Expected |

`compare.py` was checked three ways before this draft, in a scratch worktree detached at B that was
removed afterwards and never pushed: at B (nothing landed) it printed `False` for every item and
exited 1; after `apply.py` and a commit it printed `True` for every item and exited 0; after changing
one word in the landed `AGENTS.md` region ("that way" to "this way") and committing, item 1 printed
`False (first difference at offset 155)` and it exited 1. The scratch commits used a placeholder
author and were discarded with the worktree.

**`compare.py`**

````python
# T-0011 verbatim comparison (checklist items 1–3). Run from the repository root: python3 -I <this file>
# The target texts are read from traceability.md as it stands at B (on main), never from the working
# tree; the landed files are read from HEAD. Character-for-character comparison (the spec defines no
# other); every file must use LF line endings and end with exactly one newline. Exits 0 only if all match.
import subprocess, sys

B = "49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc"
TRACE = ".proj.specs/0008-open-slide-2-6-upgrade/traceability.md"
ADR = "docs/adr/0010-open-slide-upgrade-switches.md"


def show(rev, path):
    r = subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True)
    return r.stdout.decode("utf-8") if r.returncode == 0 else None


def block(text, heading, fence):
    section = text.split(heading, 1)[1]
    return section.split(fence + "\n", 1)[1].split("\n" + fence.rstrip("abcdefghijklmnopqrstuvwxyz") + "\n", 1)[0] + "\n"


def form(name, s):
    ok = s is not None and "\r" not in s and s.endswith("\n") and not s.endswith("\n\n")
    print(f"  {name}: LF only and exactly one final newline -> {ok}")
    return ok


def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else None


trace = show(B, TRACE)
t3 = block(trace, "### T3 — `AGENTS.md`", "````md")
t4 = block(trace, "### T4 — `docs/adr/0010-open-slide-upgrade-switches.md`", "```md")
t5 = block(trace, "### T5 — `docs/README.md`", "```md")
print(f"B {B}; HEAD {subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()}")
print(f"targets from {TRACE} at B: T3 {len(t3)} chars, T4 {len(t4)} chars, T5 {t5!r}")
ok = True

print("item 1 (M28, T3): AGENTS.md")
old, new = show(B, "AGENTS.md"), show("HEAD", "AGENTS.md")
cut_old = old.find("### Updating open-slide skills\n")
cut_new = new.find("### Updating open-slide\n")
same_prefix = cut_old >= 0 and cut_new >= 0 and old[:cut_old] == new[:cut_new]
region_ok = cut_new >= 0 and new[cut_new:] == t3
print(f"  text before the region unchanged from B ({cut_old} chars): {same_prefix}")
print(f"  region from '### Updating open-slide' to the end equals T3: {region_ok}"
      + ("" if region_ok else f" (first difference at offset {first_diff(new[cut_new:], t3)})"))
ok &= same_prefix and region_ok and form("AGENTS.md", new)

print("item 2 (M33, T4): " + ADR)
date = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cs", "--", ADR],
                      capture_output=True, text=True).stdout.split()
print(f"  commit date of the commit that adds the file: {date}")
adr = show("HEAD", ADR)
want = t4.replace("{ADR_DATE}", date[-1]) if len(date) == 1 else None
adr_ok = want is not None and adr == want and "{ADR_DATE}" not in (adr or "")
print(f"  file equals T4 with {{ADR_DATE}} = that date: {adr_ok}"
      + ("" if adr_ok or adr is None or want is None else f" (first difference at offset {first_diff(adr, want)})"))
ok &= adr_ok and form(ADR, adr)

print("item 3 (M33, T5): docs/README.md")
old, new = show(B, "docs/README.md"), show("HEAD", "docs/README.md")
lines = old.split("\n")
adr_lines = [i for i, l in enumerate(lines) if l.startswith("- [ADR-") and l[7:11].isdigit() and int(l[7:11]) < 10]
anchor = max(adr_lines, key=lambda i: int(lines[i][7:11]))
print(f"  highest-numbered ADR line below 0010 at B: line {anchor + 1}: {lines[anchor]!r}")
want = "\n".join(lines[:anchor + 1] + [t5.rstrip("\n")] + lines[anchor + 1:])
readme_ok = new == want
print(f"  README equals B's with T5's line inserted directly after it, nothing else changed: {readme_ok}")
ok &= readme_ok and form("docs/README.md", new)

print("all verbatim regions match:", ok)
sys.exit(0 if ok else 1)
````

**`paths.py`**

````python
# T-0011 checklist items 4 (scope) and 5 (M34). Run from the repository root: python3 -I <this file>
import subprocess, sys

B0 = "a43482af0b264121b645748d6fb948f7b171605a"
B = "49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc"
SPEC = ".proj.specs/0008-open-slide-2-6-upgrade/"
TICKETS = ".proj.tickets/0008-open-slide-2-6-upgrade/"
SKILLS = ("apply-comments", "create-slide", "create-theme", "current-slide", "slide-authoring")
# item 4: this ticket's Deliverable, its own file, and the epic's review and report files (workflow stage 5)
SCOPE_FILES = {"AGENTS.md", "docs/README.md", "docs/adr/0010-open-slide-upgrade-switches.md",
               TICKETS + "T-0011-open-slide-upgrade-docs.md"}
SCOPE_PREFIXES = (SPEC + "review/", SPEC + "reports/")
# item 5: traceability.md "Allowed paths" (the epic)
EPIC_FILES = {"package.json", "pnpm-lock.yaml", "open-slide.config.ts", "AGENTS.md", "docs/README.md",
              "docs/adr/0010-open-slide-upgrade-switches.md"}
EPIC_PREFIXES = tuple(f".agents/skills/{n}/" for n in SKILLS) + (TICKETS, SPEC)


def names(spec):
    out = subprocess.run(["git", "diff", "--name-only", spec], capture_output=True, text=True, check=True).stdout
    return [p for p in out.split("\n") if p]


def judge(label, paths, files, prefixes):
    bad = [p for p in paths if not (p in files or p.startswith(prefixes))]
    for p in paths:
        print(("  allowed     " if p not in bad else "  NOT ALLOWED ") + p)
    print(f"{label}: {len(paths)} paths, {len(bad)} not allowed -> {'PASS' if not bad else 'FAIL'}")
    return not bad


print("HEAD", subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip())
print(f"$ git diff --name-only {B}...HEAD")
ok = judge("item 4 (scope)", names(f"{B}...HEAD"), SCOPE_FILES, SCOPE_PREFIXES)
print(f"$ git diff --name-only {B0} HEAD")
ok &= judge("item 5 (M34)", names(f"{B0}..HEAD"), EPIC_FILES, EPIC_PREFIXES)
sys.exit(0 if ok else 1)
````

**`checks.py`**

````python
# T-0011: the three repository checks of the documentation-only checklist (workflow stage 5, last item),
# run from the repository root with: python3 -I <this file>. Prints HEAD, status, each command's full
# output and exit code. Exits 0 only if every check exits 0.
import subprocess, sys

head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
status = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
print(f"HEAD {head}\ngit status --porcelain: {status!r}")
ok = True
for cmd in (["python3", "scripts/verify-project.py"],
            ["python3", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_*.py"],
            ["python3", "scripts/check_style_skills.py"]):
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(f"$ {' '.join(cmd)}\n{(r.stdout + r.stderr).rstrip()}\n(exit {r.returncode})")
    ok &= r.returncode == 0
print("all three exit 0:", ok)
sys.exit(0 if ok else 1)
````

**`apply.py`** (writes the regions; not a check)

````python
# T-0011: write T3, T4 and T5 from traceability.md at B into the working tree. Run from the repository
# root: python3 -I <this file> <YYYY-MM-DD>. The date replaces {ADR_DATE}; it must be the date of the
# commit that adds the ADR (checked afterwards by compare.py, item 2).
import subprocess, sys

B = "49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc"
trace = subprocess.run(["git", "show", f"{B}:.proj.specs/0008-open-slide-2-6-upgrade/traceability.md"],
                       capture_output=True, check=True).stdout.decode("utf-8")


def block(heading, fence):
    section = trace.split(heading, 1)[1]
    return section.split(fence + "\n", 1)[1].split("\n" + fence.rstrip("abcdefghijklmnopqrstuvwxyz") + "\n", 1)[0] + "\n"


t3 = block("### T3 — `AGENTS.md`", "````md")
t4 = block("### T4 — `docs/adr/0010-open-slide-upgrade-switches.md`", "```md").replace("{ADR_DATE}", sys.argv[1])
t5 = block("### T5 — `docs/README.md`", "```md")

agents = open("AGENTS.md", encoding="utf-8").read()
cut = agents.index("### Updating open-slide skills\n")
open("AGENTS.md", "w", encoding="utf-8", newline="\n").write(agents[:cut] + t3)
open("docs/adr/0010-open-slide-upgrade-switches.md", "w", encoding="utf-8", newline="\n").write(t4)
lines = open("docs/README.md", encoding="utf-8").read().split("\n")
anchor = max((i for i, l in enumerate(lines) if l.startswith("- [ADR-") and l[7:11].isdigit() and int(l[7:11]) < 10),
             key=lambda i: int(lines[i][7:11]))
lines.insert(anchor + 1, t5.rstrip("\n"))
open("docs/README.md", "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("wrote AGENTS.md (region from line", agents[:cut].count("\n") + 1, "), the ADR, and docs/README.md (after line", anchor + 1, ")")
````

### 2026-12-13 — Acceptance checklist approval

Commit holding the approved checklist: `b251b59e2cdbb0ba6feba0a5df82586bbf8bb343`. Question put to the
repository owner: "要核准 `b251b59` 的 T-0011 acceptance checklist 嗎？" The owner answered: "核准".
No file other than this ticket changed before this approval.

### 2026-12-13 — Landing and checklist results

The regions were written by `apply.py` with `2026-12-13` and committed in `c7b5907` (AGENTS.md,
`docs/README.md`, `docs/adr/0010-open-slide-upgrade-switches.md`; no other file). Every item then ran
on `c7b59076f779a76f869f338fdcd180e9e9692289` with `git status --short` empty, in order, once each.
The commit that adds this Comment changes only this ticket file and so counts as the same commit.

| # | Result (commit `c7b5907`) | Outcome |
|---|---|---|
| 1 | before the region unchanged (13770 chars): True; region equals T3: True; LF and one final newline: True | equals Expected |
| 2 | one adding commit, date `2026-12-13`; file equals T4 with that date: True; LF and one final newline: True | equals Expected |
| 3 | anchor line 43 (`ADR-0008`); README equals B's with T5 after it: True; LF and one final newline: True | equals Expected |
| 4 | 4 paths: `AGENTS.md`, `docs/README.md`, `docs/adr/0010-open-slide-upgrade-switches.md`, this ticket file; `PASS` | equals Expected |
| 5 | 20 paths in `<B0>..HEAD`, all allowed; `PASS` | equals Expected |
| 6 | `verify-project.py` exit 0; unit tests (346) exit 0; `check_style_skills.py` exit 0; `all three exit 0: True` | equals Expected |

Every item has a latest outcome equal to its Expected, all from runs on one commit, so the checklist is
this ticket's coverage report (workflow stage 5). `status` is now `review`; stage 6 is next.

**`compare.py` output (items 1–3, exit 0)**

````
B 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc; HEAD c7b59076f779a76f869f338fdcd180e9e9692289
targets from .proj.specs/0008-open-slide-2-6-upgrade/traceability.md at B: T3 3773 chars, T4 3348 chars, T5 '- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。\n'
item 1 (M28, T3): AGENTS.md
  text before the region unchanged from B (13770 chars): True
  region from '### Updating open-slide' to the end equals T3: True
  AGENTS.md: LF only and exactly one final newline -> True
item 2 (M33, T4): docs/adr/0010-open-slide-upgrade-switches.md
  commit date of the commit that adds the file: ['2026-12-13']
  file equals T4 with {ADR_DATE} = that date: True
  docs/adr/0010-open-slide-upgrade-switches.md: LF only and exactly one final newline -> True
item 3 (M33, T5): docs/README.md
  highest-numbered ADR line below 0010 at B: line 43: '- [ADR-0008](adr/0008-verifier-license-reference-contract.md)：verifier 只做檔案系統檢查，notices 的連結須符合窄文法。'
  README equals B's with T5's line inserted directly after it, nothing else changed: True
  docs/README.md: LF only and exactly one final newline -> True
all verbatim regions match: True
````

**`paths.py` output (items 4–5, exit 0)**

````
HEAD c7b59076f779a76f869f338fdcd180e9e9692289
$ git diff --name-only 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc...HEAD
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     AGENTS.md
  allowed     docs/README.md
  allowed     docs/adr/0010-open-slide-upgrade-switches.md
item 4 (scope): 4 paths, 0 not allowed -> PASS
$ git diff --name-only a43482af0b264121b645748d6fb948f7b171605a HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0010.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     AGENTS.md
  allowed     docs/README.md
  allowed     docs/adr/0010-open-slide-upgrade-switches.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
item 5 (M34): 20 paths, 0 not allowed -> PASS
````

**`checks.py` output (item 6, exit 0)**

````
HEAD c7b59076f779a76f869f338fdcd180e9e9692289
git status --porcelain: ''
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 9.862s

OK
(exit 0)
$ python3 scripts/check_style_skills.py
PASS: 5 style skills match the baseline generated from d1c8857
(exit 0)
all three exit 0: True
````

### 2026-12-13 — Stage 6 and ruling A

Stage 6 ran `/code-review` on B `49e78fa` … HEAD `31626d2` with two independent `harness-reviewer`
passes. The Spec axis confirmed that `compare.py` compares the right regions at the right places
(T3, T4 and T5 located once each in `traceability.md` at B; T3's inner three-backtick fences cannot
close its four-backtick block; any other change to `docs/README.md` is caught; the mutation's offset
155 recomputed by hand). Neither axis found a high-severity issue. The parent verified the two points
the reviewers could not: `b251b59` set `status: processing`, and since `b251b59` the only lines
removed from this file are that status line and the checklist heading's "(draft, …)" — no row changed.

The parent put option A to the repository owner: correct the records, fill the Result column, write
down two obligations, list the remaining low findings as known limitations, and run no further review
round; and asked the owner to rule on the pre-approval scratch check. The question was: "要採用 A，並接
受核准前在 scratch worktree 做腳本對照這件事嗎？" The owner answered: "採用 A 並接受".

**Correction to the approval record.** It says "No file other than this ticket changed before this
approval." On this branch that holds. Before the approval, however, the parent ran `apply.py` and
committed its result in a scratch worktree detached at B (never pushed, removed afterwards) to check
`compare.py` three ways, as the checklist Comment states. Workflow stage 5 asks for approval before
any file other than the ticket file changes and does not limit that to the ticket branch; the owner
accepted this deviation in the answer above. The three runs, as displayed in the session:

1. Negative control, run in this ticket's worktree at B (`49e78fa`, nothing landed), full output:

```
B 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc; HEAD 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc
targets from .proj.specs/0008-open-slide-2-6-upgrade/traceability.md at B: T3 3773 chars, T4 3348 chars, T5 '- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。\n'
item 1 (M28, T3): AGENTS.md
  text before the region unchanged from B (13770 chars): False
  region from '### Updating open-slide' to the end equals T3: False (first difference at offset 0)
item 2 (M33, T4): docs/adr/0010-open-slide-upgrade-switches.md
  commit date of the commit that adds the file: []
  file equals T4 with {ADR_DATE} = that date: False
item 3 (M33, T5): docs/README.md
  highest-numbered ADR line below 0010 at B: line 43: '- [ADR-0008](adr/0008-verifier-license-reference-contract.md)：verifier 只做檔案系統檢查，notices 的連結須符合窄文法。'
  README equals B's with T5's line inserted directly after it, nothing else changed: False
all verbatim regions match: False
(exit 1)
```

2. Positive control, in the scratch worktree after `apply.py 2026-12-13` and a commit; the session
   displayed the last nine lines (`| tail -9`), so item 1's lines were not shown for this run:

```
item 2 (M33, T4): docs/adr/0010-open-slide-upgrade-switches.md
  commit date of the commit that adds the file: ['2026-12-13']
  file equals T4 with {ADR_DATE} = that date: True
  docs/adr/0010-open-slide-upgrade-switches.md: LF only and exactly one final newline -> True
item 3 (M33, T5): docs/README.md
  highest-numbered ADR line below 0010 at B: line 43: '- [ADR-0008](adr/0008-verifier-license-reference-contract.md)：verifier 只做檔案系統檢查，notices 的連結須符合窄文法。'
  README equals B's with T5's line inserted directly after it, nothing else changed: True
  docs/README.md: LF only and exactly one final newline -> True
all verbatim regions match: True
(exit 0)
```

3. Mutation, in a fresh scratch worktree: `apply.py`, a commit, then "Two settings keep it that way" to
   "this way" in `AGENTS.md` and a commit; the session displayed the lines matching `region|all`:

```
  text before the region unchanged from B (13770 chars): True
  region from '### Updating open-slide' to the end equals T3: False (first difference at offset 155)
all verbatim regions match: False
(exit 1)
```

An earlier mutation attempt matched no text (that phrase is split across two lines in T3), so nothing
was committed and that scratch worktree was removed.

**Other corrections.**

- The checklist's Result column is now filled (recording a Result is not a change to a row).
- "How it is checked" names the scripts recorded in this ticket; each ran as `python3 -I <script>` from
  the repository root, from a copy outside the repository whose content is the source shown here.
- `paths.py` prints `git diff --name-only <B0> HEAD` but runs `<B0>..HEAD`; for `git diff` the two are
  the same comparison.
- This ticket's Context now cites spec revision 6; revisions 5 and 6 changed no target text (T3–T5).

**Obligations.**

1. If a stage-7 report or any other file outside this ticket file is committed after `31626d2`, items
   4–6 run again on the new HEAD and are recorded, as T-0010 did for its rows 35–36.
2. Stage 9 lands with a merge commit, so that the commit adding the ADR keeps the date `2026-12-13`
   that item 2 checks; after landing, item 2's command is run once on `main` and recorded.

**Known limitations, accepted by the owner in the answer above.**

| # | Limitation | Source |
|---|---|---|
| L1 | `apply.py` and `compare.py` share the same extraction code, so an extraction bug would agree with itself; the extraction was checked by hand by the Spec reviewer | Standards S1, Spec E-2 |
| L2 | The mutation control covers item 1 only; items 2 and 3 were checked negatively only with nothing landed | Spec MP-2 |
| L3 | No hash ties the script copies that ran to the sources recorded here | Spec E-1 |
| L4 | Only item 6's output shows the clean tree; items 1–5 read committed objects | Standards #4, Spec E-6 |
| L5 | `ok &= a and b and form(...)` skips the newline line when an earlier check fails; a failing run would print an incomplete Result | Standards S2 |
| L6 | `git diff --name-only` reports a rename by its new path only (as M34 defines) | Spec E-5 |
| L7 | B0 = B for the three files is stated from a command's empty output, not recorded output | Spec E-3 |
| L8 | Script style: hard-coded SHAs, slice indexes, tracebacks instead of clean `False` on a missing object | Standards S4, S5 |
| L9 | The zh-TW section's 「落地」 may read as a mainland usage | Standards #7 |


### 2026-12-13 — Stage 7 security review

Report: [`review/security-T-0011.md`](../../.proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0011.md),
on B `49e78fa` … HEAD `5ef3835`, run with the project skill: one candidate `harness-reviewer` (10
candidates) and two independent false-positive reviewers. Result: 0 formal findings. Two candidates
were confirmed as real but low-severity defects in T3's verbatim text, both inherited from
`traceability.md`: SEC-01 (the re-check names `localhost:<port>` without saying the port comes from
the copy's startup output or that each control run is stopped, so a request could reach another
dev server) and SEC-04 ("its in-app restart keeps the old ones" holds for the dev script's
environment, not for `open-slide.config.ts`). Fixing either needs a spec change; they are put to the
repository owner for triage. Items 4–6 run again after the triage is recorded (obligation 1).

### 2026-12-13 — Stage 7 triage

Question put to the repository owner: "要採用 A，讓 T-0011 照現行 spec 落地，並把 SEC-01、SEC-04 轉成
之後的 spec 修訂嗎？", with option A (land as the spec stands, follow up) and option B (amend the spec
and re-land now). The owner answered: "採用 A". T-0011 lands with the spec's text; SEC-01 and SEC-04
do not block it. The proposed later spec amendment, and what goes to epic 0008's close-out chain
analysis, are listed in the report's "Owner 分類". No formal finding exists, so stage 7 has nothing
to fix in this ticket. Items 4–6 run next on the commit that adds this record (obligation 1).

### 2026-12-13 — Items rerun on `154e219`; item 4's Expected revised

Stage 7 committed `review/security-T-0011.md` (`6e769d6`) and its triage (`154e219`), files outside
this ticket file, so every item ran again on `154e21964897fe18da8a7320ffbd0b3e51fd7229` with
`git status --porcelain` empty (obligation 1 named items 4–6; the documentation-only rule asks for
every item, so items 1–3 ran too). Items 1–3, 5 and 6 equal their Expected. Item 4 listed five paths,
the approved four plus the security report: the item's criterion allows the epic's review files, but
its Expected named four files, so the outcome differed from the Expected as written.

Question put to the repository owner: "要核准把第 4 項的 Expected 改成包含 `review/security-T-0011.md`
嗎？", proposing the Expected "the three Deliverable files, this ticket file, and the epic `review/`
report of this ticket's security review; `PASS`". The owner answered: "核准修改". The table keeps
the old Expected beside the revised one (the item had run before the change). Each item's Result
now holds both runs; the latest outcome of every item equals its Expected, all from runs on
`154e219`. The commit that adds this Comment changes only this ticket file and counts as `154e219`.

**`compare.py` output (items 1–3, exit 0)**

````
B 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc; HEAD 154e21964897fe18da8a7320ffbd0b3e51fd7229
targets from .proj.specs/0008-open-slide-2-6-upgrade/traceability.md at B: T3 3773 chars, T4 3348 chars, T5 '- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。\n'
item 1 (M28, T3): AGENTS.md
  text before the region unchanged from B (13770 chars): True
  region from '### Updating open-slide' to the end equals T3: True
  AGENTS.md: LF only and exactly one final newline -> True
item 2 (M33, T4): docs/adr/0010-open-slide-upgrade-switches.md
  commit date of the commit that adds the file: ['2026-12-13']
  file equals T4 with {ADR_DATE} = that date: True
  docs/adr/0010-open-slide-upgrade-switches.md: LF only and exactly one final newline -> True
item 3 (M33, T5): docs/README.md
  highest-numbered ADR line below 0010 at B: line 43: '- [ADR-0008](adr/0008-verifier-license-reference-contract.md)：verifier 只做檔案系統檢查，notices 的連結須符合窄文法。'
  README equals B's with T5's line inserted directly after it, nothing else changed: True
  docs/README.md: LF only and exactly one final newline -> True
all verbatim regions match: True
````

**`paths.py` output (items 4–5, exit 0)**

````
HEAD 154e21964897fe18da8a7320ffbd0b3e51fd7229
$ git diff --name-only 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc...HEAD
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0011.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     AGENTS.md
  allowed     docs/README.md
  allowed     docs/adr/0010-open-slide-upgrade-switches.md
item 4 (scope): 5 paths, 0 not allowed -> PASS
$ git diff --name-only a43482af0b264121b645748d6fb948f7b171605a HEAD
  allowed     .agents/skills/create-theme/SKILL.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/grill.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/driver.py
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/reports/T-0010/run4-stopped.log
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/prompt.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-1.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/round-2.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0010.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/review/security-T-0011.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.en.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/spec.zh-TW.md
  allowed     .proj.specs/0008-open-slide-2-6-upgrade/traceability.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0010-open-slide-2-6-upgrade.md
  allowed     .proj.tickets/0008-open-slide-2-6-upgrade/T-0011-open-slide-upgrade-docs.md
  allowed     AGENTS.md
  allowed     docs/README.md
  allowed     docs/adr/0010-open-slide-upgrade-switches.md
  allowed     open-slide.config.ts
  allowed     package.json
  allowed     pnpm-lock.yaml
item 5 (M34): 21 paths, 0 not allowed -> PASS
````

**`checks.py` output (item 6, exit 0)**

````
HEAD 154e21964897fe18da8a7320ffbd0b3e51fd7229
git status --porcelain: ''
$ python3 scripts/verify-project.py
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
(exit 0)
$ python3 -m unittest discover -s scripts -p test_*.py
..........................................................................................................................................................................................................................................................................................................................................................
----------------------------------------------------------------------
Ran 346 tests in 11.165s

OK
(exit 0)
$ python3 scripts/check_style_skills.py
PASS: 5 style skills match the baseline generated from d1c8857
(exit 0)
all three exit 0: True
````


### 2026-12-13 — Stage 8: end-to-end

Question put to the repository owner: "要補上 stage 8 的說明，然後 push 並開 T-0011 的 PR 嗎？" The
owner answered: "補說明並開 PR". The behaviour this ticket delivers is text that people and agents read:
the `AGENTS.md` section, ADR-0010 and the index line. The surface is those files as committed, and
checklist items 1–3 (run on `154e219`) compared them character for character with T3–T5. The
checklist marks no item `(stage 8)`, so stage 8 re-runs nothing. Not verified, by scope: how a
Markdown renderer (for example GitHub's file view) displays the files, and whether a given agent
follows the section; neither is an acceptance criterion of this ticket.

Still to do at stage 9 (obligation 2): land with a merge commit, then run item 2's command once on
`main` and record that the ADR's adding commit still has the date `2026-12-13`.

### 2026-12-13 — Landed

PR #21 merged into `main` at 2026-12-13T06:05:21Z as merge commit
`57b617f5f2806120cdcb22c849d2be12cac722c4`, head `b98a57c`, confirmed with `gh pr view 21`. The
repository owner asked "合併 PR #21"; the parent used a merge commit, as obligation 2 requires and as
for PRs #15–#20. The tree of `57b617f` equals `b98a57c`'s (`git diff` prints nothing). `status` is
now `done`.

**Obligation 2, item 2 on `main`.** In a scratch worktree detached at `57b617f` (removed afterwards),
`git log --diff-filter=A --format='%h %cs %s' -- docs/adr/0010-open-slide-upgrade-switches.md` printed
`c7b5907 2026-12-13 📝 docs: 寫入 open-slide 升級規則與 ADR-0010`, and `compare.py` (the source recorded
above) printed, exit 0:

````
B 49e78fa5f8a03a65db47db3f3d963ad79b1b5ddc; HEAD 57b617f5f2806120cdcb22c849d2be12cac722c4
targets from .proj.specs/0008-open-slide-2-6-upgrade/traceability.md at B: T3 3773 chars, T4 3348 chars, T5 '- [ADR-0010](adr/0010-open-slide-upgrade-switches.md)：open-slide 停用 agent panel 與 app 內更新，以 HTTP 與 throwaway worktree 驗證。\n'
item 1 (M28, T3): AGENTS.md
  text before the region unchanged from B (13770 chars): True
  region from '### Updating open-slide' to the end equals T3: True
  AGENTS.md: LF only and exactly one final newline -> True
item 2 (M33, T4): docs/adr/0010-open-slide-upgrade-switches.md
  commit date of the commit that adds the file: ['2026-12-13']
  file equals T4 with {ADR_DATE} = that date: True
  docs/adr/0010-open-slide-upgrade-switches.md: LF only and exactly one final newline -> True
item 3 (M33, T5): docs/README.md
  highest-numbered ADR line below 0010 at B: line 43: '- [ADR-0008](adr/0008-verifier-license-reference-contract.md)：verifier 只做檔案系統檢查，notices 的連結須符合窄文法。'
  README equals B's with T5's line inserted directly after it, nothing else changed: True
  docs/README.md: LF only and exactly one final newline -> True
all verbatim regions match: True
````

This change is on its own branch, `specs/0008-open-slide-2-6-upgrade-t0011-landed` (from `57b617f`), at
the owner's request ("開分支標記 done"), as T-0010's was. Both tickets of epic 0008 have landed; the
epic close-out follows `docs/agents/workflow.md` ("Epic close-out"). Open for the repository owner,
not part of this ticket: the later spec amendment for SEC-01 and SEC-04 (`review/security-T-0011.md`,
"Owner 分類") and the SEC-02 follow-ups (`review/security-T-0010.md`).
