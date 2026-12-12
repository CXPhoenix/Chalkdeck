---
id: T-0009
title: Write the documentation-only ticket process and the stricter code-ticket loop into the workflow
epic: 0006-docs-only-ticket-process
status: done
blocked_by: []
docs_only: true
verbatim: true
---

## Context

The workflow assumes every ticket is code (stage 5 says only "Run `/implement`, which uses
`/tdd`"), gives two times for the coverage report table, and keeps the owner's ruling D1 only in a
ticket and agent memory. Epic 0005 also showed gaps in the code-ticket loop: batch-written tests,
mutations outside the approved table, and red evidence in loose blobs. Spec
`.proj.specs/0006-docs-only-ticket-process/spec.en.md` (revision 3) and its `traceability.md`
define the fix; this ticket lands all of it.

This is a documentation-only ticket: every region it lands is prose in `docs/`, `AGENTS.md`,
`GLOSSARY.md` and `.proj.specs/OPEN-QUESTIONS.md`. By Ruling R6 (Z1) it runs under T1's checklist,
T2's verbatim review and T8's keys before those texts are on `main`.

## Deliverable

Lands every target text of the spec, each in the region `traceability.md` names. All eight are
verbatim regions:

- `docs/agents/workflow.md`: T15 (stage 4 gate), T1 (stage 5), T2 (stage 6).
- `AGENTS.md`: T14 (pipeline row 5), T6 (hard rule 2).
- `docs/agents/issue-tracker.md`: T8 (the two frontmatter keys).
- `GLOSSARY.md`: T9 (Documentation-only ticket).
- `.proj.specs/OPEN-QUESTIONS.md`: T13 (OQ-9, OQ-10).

No other file changes outside this ticket file and the epic's review and report files.

## Acceptance criteria

Traced to `traceability.md`; judged against this ticket's latest recorded B.

- **AC1.** `docs/agents/workflow.md`: T1, T2, T15 match (rows K1–K15, A1–A8, L1–L9, V1–V3,
  C1–C3, Q1–Q9, S1–S6, T-rows); nothing else changes.
- **AC2.** `AGENTS.md`: T6, T14 match; nothing else changes.
- **AC3.** `docs/agents/issue-tracker.md`: T8 matches; `GLOSSARY.md`: T9 matches; nothing else
  changes in either.
- **AC4.** `.proj.specs/OPEN-QUESTIONS.md` ends with T13, numbered as the Drift definition says;
  nothing else changes.
- **AC5.** E1, on the GitHub file view of the pushed branch, recorded in Comments.
- **AC6.** X1–X5 against this ticket's B; X6, as the only ticket of the epic.
- **AC7.** The owner's approval of Z1 is recorded in Comments (below).

The acceptance checklist (T1's form) is written into this file at stage 5 and approved before any
other file changes.

## 給使用者（zh-TW）

這張票把 epic 0006 的 8 段目標文字，一次逐字落地到 workflow、`AGENTS.md`、tracker 設定、glossary 和 open questions。

做完之後：
- agent 從票的 frontmatter 就能判斷是純文件票還是 code ticket；
- 純文件票照一份你核准的檢查清單執行；
- code ticket 照「一列一個測試、每一輪 commit、事先寫好 mutation、紀錄附上 diff」的循環執行；
- 逐字段落在 stage 6 改用記錄下來的比對 script 檢查。

這張票本身就是第一張照這些規則執行的純文件票。正文以英文為準。

## Comments

### 2026-11-09 — Stage 4 breakdown approval (Z1)

Question put to the repository owner: "核准這份拆票嗎？", covering the one-ticket breakdown above,
the kind `docs_only: true` and `verbatim: true` with the eight regions listed under Deliverable, and
the self-application of Ruling R6 (Z1): this ticket runs under T1's checklist, T2's verbatim review
and T8's keys before those texts land. The proposal was shown in the conversation; this file did
not exist yet.

The owner answered: "核准，一張票".

### 2026-12-12 — Base B, drift check and checks at B

B: `71a9bab85f2fafbf67c019395a299c5225903302`

B is `origin/main` after PR #15 (`specs/0006-docs-only-ticket-process`) merged, fetched on
2026-12-12. Branch `tickets/T-0009/docs-only-ticket-process` was created from it, with no upstream
set. B0 (`traceability.md`) is `32a51620afcdffce920459ab662d7f42173b7217`.

**Drift (X5).** Output of `drift.sh` (source in the checklist Comment), run at B:

```text
B 71a9bab85f2fafbf67c019395a299c5225903302; B0 32a51620afcdffce920459ab662d7f42173b7217
  docs/agents/workflow.md  B 6a45617dd02976f26751379e3890ef4b977184c3  B0 6a45617dd02976f26751379e3890ef4b977184c3  equal
  AGENTS.md  B c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  B0 c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  equal
  docs/agents/issue-tracker.md  B 5e2c709675d1bad8a374602b2fa0f15ed0b05363  B0 5e2c709675d1bad8a374602b2fa0f15ed0b05363  equal
  GLOSSARY.md  B 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  B0 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  equal
  .proj.specs/OPEN-QUESTIONS.md  B 2d34a63c100aece7617544bb9c6e28c2cf02c177  B0 2d34a63c100aece7617544bb9c6e28c2cf02c177  equal
RESULT: no drift
```

Every target file is the same blob at B and B0, so no region drifted. The highest OQ number at B is
8, so T13's OQ-9 and OQ-10 need no renumbering.

**The three checks at B (Q8).** Output of `checks.sh` at B, before any change:

```text
HEAD 71a9bab85f2fafbf67c019395a299c5225903302; Python 3.13.11
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
Ran 346 tests in 10.191s

OK
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 0; check_style_skills 0
git status --short: []
RESULT: PASS
```

The interpreter is pinned to Python 3.13.11
(`~/.uv.python.global/.venv/bin/python3.13`), the one `python3` runs in the owner's
interactive shell. Under Homebrew's Python 3.14.3, which a plain `sh` finds first on `PATH`, two
tests already fail at B: `test_i1_deep_nesting` (`test_verify_project.py`) and
`test_deeply_nested_baseline_is_a_baseline_line` (`test_check_style_skills.py`). Both expect
100,000-deep JSON nesting to fail to parse, and Python 3.14's `json` parses it. This ticket does
not change those tests; the finding is reported to the owner with the checklist.

### 2026-12-12 — Acceptance checklist (drafted for approval; approved, see "Checklist approval")

The form is T1's. `<B>` is `71a9bab85f2fafbf67c019395a299c5225903302`; `$S` is the folder holding
the scripts below, kept outside the repository. Every item runs from the repository root on a
committed tree. Items 1–4 compare exactly, character for character, which implies the spec's Match
rule; because each file must equal its B version with only its regions applied, they also check X2
(every changed line belongs to a region) and "nothing else changes".

| # | Acceptance criterion | How it is checked | Expected | Result |
|---|---|---|---|---|
| 1 | AC1 (T15, T1, T2; K, A, L, V, C, Q, S rows; T-rows; X2) | `python3 -I $S/compare.py <B> docs/agents/workflow.md` | exit 0; each of T2, T1, T15 occurs once at HEAD; the file equals B with them applied; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 2 | AC2 (T6, T14; K15; X2) | `python3 -I $S/compare.py <B> AGENTS.md` | exit 0; T6 and T14 occur once; file equals B with them applied; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 3 | AC3 (T8, T9; X2) | `python3 -I $S/compare.py <B> docs/agents/issue-tracker.md GLOSSARY.md` | exit 0; T8 and T9 occur once; each file equals B with its text applied; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 4 | AC4 (T13; X2) | `python3 -I $S/compare.py <B> .proj.specs/OPEN-QUESTIONS.md` | exit 0; next unused numbers at B are `[9, 10]`, equal to T13's; file equals B with T13 appended; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 5 | AC6 (X5) | `sh $S/drift.sh <B>` | exit 0; all five files `equal`; `RESULT: no drift` | `b961748`: exit 0, `RESULT: no drift`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: no drift`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: no drift` (Comment "Final checklist run") |
| 6 | AC6 (X3) | `sh $S/base.sh <B>` | exit 0; the first commit changes only the ticket file; its first added Comment is the Base B record naming `<B>`; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 7 | AC6 (X1, Q5) | `sh $S/scope.sh <B>` | exit 0; every file `allowed`; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 8 | AC6 (X6), AC7 (Z1) | `sh $S/ticket.sh` | exit 0; T-0009 is the epic's only ticket; both keys `true`; each of the eight texts listed once under Deliverable; the Z1 Comment with "核准，一張票" present; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748"); `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 9 | AC6 (X4; Q7) | `sh $S/checks.sh` (revision 2: `python3` as `sh` finds it; no skill files change, so no skill tests) | `verify-project.py` and `check_style_skills.py` exit 0; unittest prints exactly the failure lines it printed at B, `FAIL: test_deeply_nested_baseline_is_a_baseline_line (test_check_style_skills.Round2Test.test_deeply_nested_baseline_is_a_baseline_line)`, `FAIL: test_i1_deep_nesting (test_verify_project.ProvenanceInputTest.test_i1_deep_nesting)` and `FAILED (failures=2)`, and any further failure line fails the item; `git status --short` prints nothing; `RESULT: PASS` | `b961748`, revision 1 (old Expected, kept in "Row 9 change approval"): exit 0, `RESULT: PASS`; `315d61d`: exit 0, `RESULT: PASS`; outcome equals Expected (Comment "Checklist run at 315d61d"); `3968e8a`: exit 0, `RESULT: PASS` (Comment "Final checklist run") |
| 10 | AC5 (E1) `(stage 8)` | built-in browser pane (an accepted native browser tool, stage 8): `navigate` to `https://github.com/CXPhoenix/Chalkdeck/blob/tickets/T-0009/docs-only-ticket-process/<file>` for each of the five files, then `read_page` (accessibility tree) and `get_page_text`; for each relative link a landed text adds, `navigate` to its target | each page shows rendered Markdown, not raw text or an error; T1's three tables and the Pipeline table are tables with their header cells in the accessibility tree; T8's YAML is a code block; the links `issue-tracker.md` (T1, T15), `OPEN-QUESTIONS.md` (T1), ADR-0006 (T1) and `workflow.md` (T8) open file pages; each landed region's page text recorded || `8aa56ca` (pushed branch head), 2026-12-12: all five pages render Markdown; the four tables have their header cells; the YAML block is a code block; the four link targets open file pages; region page text recorded; outcome equals Expected (Comment "Stage 8 end-to-end") |

Item 5 already ran at B (Comment above); it reruns with the others. Item 9's interpreter: see the
Python 3.14 note in the Comment above.

**Script sources.**

`compare.py`:

```python
"""T-0009 region comparison (AC1-AC4, T-rows, X2).

Usage: python3 -I compare.py <B> <file>...   (run from the repository root)

Reads the target texts from traceability.md as it stands at B (the spec on
`main` at the ticket's B, S6), builds each file's expected content from the
file at B by replacing or inserting exactly the regions the texts name, and
compares it with the file at HEAD. Equality is exact, character for
character, which implies the spec's Match rule; it also proves that nothing
outside the regions changed (X2). Reads committed trees only.
"""
import re
import subprocess
import sys

SPEC = ".proj.specs/0006-docs-only-ticket-process/traceability.md"


def show(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], check=True,
                          capture_output=True, text=True).stdout


def texts(spec):
    out = {}
    for m in re.finditer(r"^\*\*(T\d+), [^\n]*\n(?:[^\n]*\n)*?\n````markdown\n(.*?)\n````\n",
                         spec, re.M | re.S):
        out[m.group(1)] = m.group(2)
    return out


def para_span(lines, start):
    """Index range [start, end) of the paragraph beginning at line `start`."""
    end = start
    while end < len(lines) and lines[end].strip():
        end += 1
    return start, end


def find_one(lines, pred, what, lo=0, hi=None):
    hi = len(lines) if hi is None else hi
    hits = [i for i in range(lo, hi) if pred(lines[i])]
    if len(hits) != 1:
        raise SystemExit(f"anchor {what!r}: {len(hits)} hits at B, expected 1")
    return hits[0]


def replace(lines, a, b, text):
    return lines[:a] + text.split("\n") + lines[b:]


def insert_after(lines, end, text):
    # end: index just past the anchor paragraph; one blank line before the block,
    # and one after it, before the existing blank line + next content.
    return lines[:end] + [""] + text.split("\n") + lines[end:]


def build(path, base, T):
    assert base.endswith("\n") and not base.endswith("\n\n"), "B file must end in one newline"
    L = base[:-1].split("\n")
    applied = []
    if path == "docs/agents/workflow.md":
        s4 = find_one(L, lambda x: x == "## Stage 4 — Break into tickets", "stage 4 heading")
        s5 = find_one(L, lambda x: x == "## Stage 5 — Implement", "stage 5 heading")
        s6 = find_one(L, lambda x: x == "## Stage 6 — Review the change", "stage 6 heading")
        s7 = find_one(L, lambda x: x == "## Stage 7 — Security review", "stage 7 heading")
        # Work bottom-up so earlier indices stay valid.
        r = find_one(L, lambda x: x.startswith("Run `/code-review`."), "Run /code-review", s6, s7)
        L = insert_after(L, para_span(L, r)[1], T["T2"]); applied.append("T2")
        g5 = find_one(L, lambda x: x.startswith("**Gate:**"), "stage 5 gate", s5, s6)
        L = replace(L, s5, para_span(L, g5)[1], T["T1"]); applied.append("T1")
        g4 = find_one(L, lambda x: x.startswith("**Gate:**"), "stage 4 gate", s4, s5)
        L = replace(L, g4, para_span(L, g4)[1], T["T15"]); applied.append("T15")
    elif path == "AGENTS.md":
        h = find_one(L, lambda x: x == "## Hard rules", "Hard rules heading")
        i2 = find_one(L, lambda x: x.startswith("2. **Two tables gate"), "hard rule 2", h)
        i3 = find_one(L, lambda x: x.startswith("3. "), "hard rule 3", i2)
        L = replace(L, i2, i3, T["T6"]); applied.append("T6")
        p = find_one(L, lambda x: x.startswith("| 5 | Implement |"), "pipeline row 5")
        L = replace(L, p, p + 1, T["T14"]); applied.append("T14")
    elif path == "docs/agents/issue-tracker.md":
        a = find_one(L, lambda x: x.startswith("Tickets are single-file and English-primary"), "tickets para")
        L = insert_after(L, para_span(L, a)[1], T["T8"]); applied.append("T8")
    elif path == "GLOSSARY.md":
        w = find_one(L, lambda x: x == "## Work", "Work heading")
        a = find_one(L, lambda x: x.startswith("**Template work**"), "Template work entry", w)
        end = para_span(L, a)[1]
        if end != len(L):
            L = insert_after(L, end, T["T9"])
        else:  # inserted block ends the file
            L = L + [""] + T["T9"].split("\n")
        applied.append("T9")
    elif path == ".proj.specs/OPEN-QUESTIONS.md":
        nums = [int(n) for n in re.findall(r"^## OQ-(\d+) ", base, re.M)]
        want = [max(nums) + 1, max(nums) + 2]
        got = [int(n) for n in re.findall(r"^## OQ-(\d+) ", T["T13"], re.M)]
        print(f"  OQ numbers at B: max {max(nums)}; T13 numbers {got}; next unused {want}")
        if got != want:
            raise SystemExit("T13 must be renumbered under the Drift definition")
        L = L + [""] + T["T13"].split("\n"); applied.append("T13")
    else:
        raise SystemExit(f"no regions for {path}")
    return "\n".join(L) + "\n", applied


def main():
    b, files = sys.argv[1], sys.argv[2:]
    T = texts(show(b, SPEC))
    print(f"B {b}; HEAD {subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True).stdout.strip()}")
    print(f"target texts read from {SPEC} at B: {sorted(T, key=lambda k: int(k[1:]))}")
    ok = True
    for f in files:
        exp, applied = build(f, show(b, f), T)
        head = show("HEAD", f)
        for t in applied:
            n = head.count(T[t])
            print(f"  {f} {t}: occurs {n} time(s) at HEAD")
            ok &= n == 1
        same = head == exp
        print(f"  {f}: HEAD equals B with {'+'.join(applied)} applied: {same}")
        if not same:
            import difflib
            sys.stdout.writelines(difflib.unified_diff(exp.splitlines(True), head.splitlines(True),
                                                       "expected", "HEAD"))
        ok &= same
    print("RESULT:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


main()
```

`drift.sh`:

```sh
#!/bin/sh
# T-0009 drift check (X5). Usage: sh drift.sh <B>   (from the repository root)
# No drift when each landed file's blob is equal at B and B0; then every region,
# and every paragraph an inserted region follows, is equal too.
B0=32a51620afcdffce920459ab662d7f42173b7217
B=$1; rc=0
echo "B $(git rev-parse "$B"); B0 $B0"
for f in docs/agents/workflow.md AGENTS.md docs/agents/issue-tracker.md GLOSSARY.md .proj.specs/OPEN-QUESTIONS.md; do
  x=$(git rev-parse "$B:$f"); y=$(git rev-parse "$B0:$f")
  if [ "$x" = "$y" ]; then r=equal; else r=DIFFERENT; rc=1; fi
  echo "  $f  B $x  B0 $y  $r"
done
[ $rc = 0 ] && echo "RESULT: no drift" || echo "RESULT: blob differs; check the region by hand and stop"
exit $rc
```

`base.sh`:

```sh
#!/bin/sh
# T-0009 base (X3). Usage: sh base.sh <B>
# The branch's first commit changes only the ticket file, and the first Comment
# it adds is the B record naming <B>.
B=$1; T=.proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
first=$(git rev-list --reverse "$B"..HEAD | head -1)
echo "B $B; merge-base with HEAD $(git merge-base "$B" HEAD); first commit $first"
files=$(git diff-tree --no-commit-id --name-only -r "$first"); echo "  first commit files: $files"
h=$(git diff "$B" "$first" -- "$T" | grep '^+### ' | head -1); echo "  first Comment added: $h"
git diff "$B" "$first" -- "$T" | grep -q "^+B: \`$B\`" && bl=yes || bl=no; echo "  B line names $B: $bl"
[ "$(git merge-base "$B" HEAD)" = "$B" ] && [ "$files" = "$T" ] && echo "$h" | grep -q 'Base B' && [ $bl = yes ] \
  && { echo "RESULT: PASS"; exit 0; }; echo "RESULT: FAIL"; exit 1
```

`scope.sh`:

```sh
#!/bin/sh
# T-0009 scope (X1, Q5). Usage: sh scope.sh <B>
B=$1; rc=0
echo "git diff $B...HEAD --name-only (HEAD $(git rev-parse HEAD)):"
for f in $(git diff "$B"...HEAD --name-only); do
  case "$f" in
    docs/agents/workflow.md|AGENTS.md|docs/agents/issue-tracker.md|GLOSSARY.md|.proj.specs/OPEN-QUESTIONS.md|\
    .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md|\
    .proj.specs/0006-docs-only-ticket-process/review/*|.proj.specs/0006-docs-only-ticket-process/reports/*) echo "  $f  allowed";;
    *) echo "  $f  OUT OF SCOPE"; rc=1;;
  esac
done
[ $rc = 0 ] && echo "RESULT: PASS" || echo "RESULT: FAIL"; exit $rc
```

`ticket.sh`:

```sh
#!/bin/sh
# T-0009 ticket checks (X6, AC7). Usage: sh ticket.sh   (from the repository root)
T=.proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md; rc=0
echo "HEAD $(git rev-parse HEAD)"
l=$(git ls-tree --name-only HEAD .proj.tickets/0006-docs-only-ticket-process/); echo "  epic tickets: $l"
[ "$l" = "$T" ] || rc=1
git show HEAD:$T | grep -qx 'docs_only: true' && git show HEAD:$T | grep -qx 'verbatim: true' && echo "  keys: docs_only: true, verbatim: true" || { echo "  keys: MISSING"; rc=1; }
d=$(git show HEAD:$T | awk '/^## Deliverable/{f=1;next} /^## /{f=0} f')
for t in T1 T2 T6 T8 T9 T13 T14 T15; do
  n=$(printf '%s\n' "$d" | grep -o "\b$t\b" | wc -l | tr -d ' '); echo "  Deliverable lists $t: $n"; [ "$n" = 1 ] || rc=1
done
git show HEAD:$T | grep -q '^### 2026-11-09 — Stage 4 breakdown approval (Z1)$' && git show HEAD:$T | grep -q '^The owner answered: "核准，一張票"\.$' \
  && echo "  Z1 approval Comment with the owner's words: present" || { echo "  Z1 approval: MISSING"; rc=1; }
[ $rc = 0 ] && echo "RESULT: PASS" || echo "RESULT: FAIL"; exit $rc
```

`checks.sh`:

```sh
#!/bin/sh
# T-0009 final checks (X4, Q7). Usage: sh checks.sh   (from the repository root)
PY=${PY:-~/.uv.python.global/.venv/bin/python3.13}
echo "HEAD $(git rev-parse HEAD); $($PY --version)"
$PY scripts/verify-project.py; a=$?
u=$($PY -m unittest discover -s scripts -p 'test_*.py' 2>&1); b=$?; printf '%s\n' "$u" | tail -3
$PY scripts/check_style_skills.py; c=$?
s=$(git status --short)
echo "exit: verify-project $a; unittest $b; check_style_skills $c"
echo "git status --short: [${s}]"
[ $a = 0 ] && [ $b = 0 ] && [ $c = 0 ] && [ -z "$s" ] && echo "RESULT: PASS" && exit 0
echo "RESULT: FAIL"; exit 1
```

### 2026-12-12 — Checklist approval

The checklist above, as committed in `4cf4d8122c706c332d1fd0d9ed0b1f3ff22e8932`, was put to the
repository owner in this session with this question, quoted in full:

> T-0009 的驗收檢查清單（10 項，已 commit 在 4cf4d81 的票檔中）：第 1–4 項用 compare.py
> 逐字元比對 8 段目標文字且區段外無變更；5 drift；6 base B；7 範圍；8 唯一票＋Z1 核准；9 三項既有檢查
> （固定用 Python 3.13.11；Homebrew 的 Python 3.14 下有兩個深層 JSON 測試在 B 就失敗，不在本票範圍）；
> 10 (stage 8) GitHub 檔案頁面渲染。核准這份檢查清單嗎？

The options offered were 「核准」 and 「要修改」.

The owner answered: "核准".

### 2026-12-12 — Checklist run at `b961748`

Items 1–9 ran in order at `b9617489188666ea5ae204323b8141b274fb7be6`, the commit that lands the
eight texts, with `git status --short` empty. An earlier attempt at the same commit called items 3
and 5–7 with their arguments joined into one word (a zsh quoting error in the wrapper loop), so
those four commands did not run as written; items 1, 2, 4, 8 and 9 did. Its full output is kept
below, after this run's output (stage-6 findings D1/F3). Every outcome below equals its Expected, all on
one commit, so the checklist is the ticket's coverage report (C3). Item 10 is `(stage 8)`.

```text
### 1
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/workflow.md T2: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T1: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T15: occurs 1 time(s) at HEAD
  docs/agents/workflow.md: HEAD equals B with T2+T1+T15 applied: True
RESULT: PASS
exit=0
### 2
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  AGENTS.md T6: occurs 1 time(s) at HEAD
  AGENTS.md T14: occurs 1 time(s) at HEAD
  AGENTS.md: HEAD equals B with T6+T14 applied: True
RESULT: PASS
exit=0
### 3
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/issue-tracker.md T8: occurs 1 time(s) at HEAD
  docs/agents/issue-tracker.md: HEAD equals B with T8 applied: True
  GLOSSARY.md T9: occurs 1 time(s) at HEAD
  GLOSSARY.md: HEAD equals B with T9 applied: True
RESULT: PASS
exit=0
### 4
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  OQ numbers at B: max 8; T13 numbers [9, 10]; next unused [9, 10]
  .proj.specs/OPEN-QUESTIONS.md T13: occurs 1 time(s) at HEAD
  .proj.specs/OPEN-QUESTIONS.md: HEAD equals B with T13 applied: True
RESULT: PASS
exit=0
### 5
B 71a9bab85f2fafbf67c019395a299c5225903302; B0 32a51620afcdffce920459ab662d7f42173b7217
  docs/agents/workflow.md  B 6a45617dd02976f26751379e3890ef4b977184c3  B0 6a45617dd02976f26751379e3890ef4b977184c3  equal
  AGENTS.md  B c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  B0 c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  equal
  docs/agents/issue-tracker.md  B 5e2c709675d1bad8a374602b2fa0f15ed0b05363  B0 5e2c709675d1bad8a374602b2fa0f15ed0b05363  equal
  GLOSSARY.md  B 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  B0 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  equal
  .proj.specs/OPEN-QUESTIONS.md  B 2d34a63c100aece7617544bb9c6e28c2cf02c177  B0 2d34a63c100aece7617544bb9c6e28c2cf02c177  equal
RESULT: no drift
exit=0
### 6
B 71a9bab85f2fafbf67c019395a299c5225903302; merge-base with HEAD 71a9bab85f2fafbf67c019395a299c5225903302; first commit bd8db607bbdb32e85d13bd1918b224ecd1081f8f
  first commit files: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  first Comment added: +### 2026-12-12 — Base B, drift check and checks at B
  B line names 71a9bab85f2fafbf67c019395a299c5225903302: yes
RESULT: PASS
exit=0
### 7
git diff 71a9bab85f2fafbf67c019395a299c5225903302...HEAD --name-only (HEAD b9617489188666ea5ae204323b8141b274fb7be6):
  .proj.specs/OPEN-QUESTIONS.md  allowed
  .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md  allowed
  AGENTS.md  allowed
  GLOSSARY.md  allowed
  docs/agents/issue-tracker.md  allowed
  docs/agents/workflow.md  allowed
RESULT: PASS
exit=0
### 8
HEAD b9617489188666ea5ae204323b8141b274fb7be6
  epic tickets: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  keys: docs_only: true, verbatim: true
  Deliverable lists T1: 1
  Deliverable lists T2: 1
  Deliverable lists T6: 1
  Deliverable lists T8: 1
  Deliverable lists T9: 1
  Deliverable lists T13: 1
  Deliverable lists T14: 1
  Deliverable lists T15: 1
  Z1 approval Comment with the owner's words: present
RESULT: PASS
exit=0
### 9
HEAD b9617489188666ea5ae204323b8141b274fb7be6; Python 3.13.11
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
Ran 346 tests in 10.245s

OK
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 0; check_style_skills 0
git status --short: []
RESULT: PASS
exit=0
```

Output of the earlier attempt at the same commit, in full:

```text
### compare docs/agents/workflow.md
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/workflow.md T2: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T1: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T15: occurs 1 time(s) at HEAD
  docs/agents/workflow.md: HEAD equals B with T2+T1+T15 applied: True
RESULT: PASS
exit=0
### compare AGENTS.md
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  AGENTS.md T6: occurs 1 time(s) at HEAD
  AGENTS.md T14: occurs 1 time(s) at HEAD
  AGENTS.md: HEAD equals B with T6+T14 applied: True
RESULT: PASS
exit=0
### compare docs/agents/issue-tracker.md GLOSSARY.md
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
Traceback (most recent call last):
  File "/private/tmp/claude-501/s/344079104867/scratchpad/t0009/compare.py", line 130, in <module>
    main()
    ~~~~^^
  File "/private/tmp/claude-501/s/344079104867/scratchpad/t0009/compare.py", line 113, in main
    exp, applied = build(f, show(b, f), T)
                            ~~~~^^^^^^
  File "/private/tmp/claude-501/s/344079104867/scratchpad/t0009/compare.py", line 20, in show
    return subprocess.run(["git", "show", f"{rev}:{path}"], check=True,
           ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
                          capture_output=True, text=True).stdout
                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "~/.local/share/uv/python/cpython-3.13.11-macos-aarch64-none/lib/python3.13/subprocess.py", line 577, in run
    raise CalledProcessError(retcode, process.args,
                             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', 'show', '71a9bab85f2fafbf67c019395a299c5225903302:docs/agents/issue-tracker.md GLOSSARY.md']' returned non-zero exit status 128.
exit=1
### compare .proj.specs/OPEN-QUESTIONS.md
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD b9617489188666ea5ae204323b8141b274fb7be6
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  OQ numbers at B: max 8; T13 numbers [9, 10]; next unused [9, 10]
  .proj.specs/OPEN-QUESTIONS.md T13: occurs 1 time(s) at HEAD
  .proj.specs/OPEN-QUESTIONS.md: HEAD equals B with T13 applied: True
RESULT: PASS
exit=0
### drift.sh 71a9bab85f2fafbf67c019395a299c5225903302
sh: /private/tmp/claude-501/s/344079104867/scratchpad/t0009/drift.sh 71a9bab85f2fafbf67c019395a299c5225903302: No such file or directory
exit=127
### base.sh 71a9bab85f2fafbf67c019395a299c5225903302
sh: /private/tmp/claude-501/s/344079104867/scratchpad/t0009/base.sh 71a9bab85f2fafbf67c019395a299c5225903302: No such file or directory
exit=127
### scope.sh 71a9bab85f2fafbf67c019395a299c5225903302
sh: /private/tmp/claude-501/s/344079104867/scratchpad/t0009/scope.sh 71a9bab85f2fafbf67c019395a299c5225903302: No such file or directory
exit=127
### ticket.sh
HEAD b9617489188666ea5ae204323b8141b274fb7be6
  epic tickets: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  keys: docs_only: true, verbatim: true
  Deliverable lists T1: 1
  Deliverable lists T2: 1
  Deliverable lists T6: 1
  Deliverable lists T8: 1
  Deliverable lists T9: 1
  Deliverable lists T13: 1
  Deliverable lists T14: 1
  Deliverable lists T15: 1
  Z1 approval Comment with the owner's words: present
RESULT: PASS
exit=0
### checks.sh
HEAD b9617489188666ea5ae204323b8141b274fb7be6; Python 3.13.11
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
Ran 346 tests in 9.965s

OK
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 0; check_style_skills 0
git status --short: []
RESULT: PASS
exit=0
```

### 2026-12-12 — Stage 6 code review

`/code-review` ran on the committed range `71a9bab..427315d` (base B, merge-base B, no pending or
untracked files), with two read-only `harness-reviewer` passes on the same captured packet: Standards
(D1–D13, ten smells) and Spec (F1–F15). The surface is the Git history and file contents; neither
reviewer could run Git, so the parent ran the checks they asked for.

**Verbatim regions (T2).** The Spec axis read `compare.py` and `traceability.md` and confirmed that
it extracts all eight texts correctly (including T8's inner `yaml` fence and T9's three-line
heading), anchors and splices each region where the Region definition puts it, keeps the blank-line
rules, and reads the texts from `main` at B (S6); whole-file equality is stricter than Match and
also proves nothing outside the regions changed. The eight regions were therefore not reviewed
again for wording.

**Fixed in the ticket record** (Result and record fixes only; no approved row changed):

- F1: rows 1–9 had `||` before the Result cell, so GitHub dropped the Result column; now `|`.
- D1, F3: the earlier malformed attempt's full output is now kept under "Checklist run at b961748".
- D4, F4: the approval question is now quoted in full, with the options offered.
- D5, F6: the checklist heading no longer says it awaits approval.

**Checked by the parent, no change needed:** `bd8db60`, `4cf4d81` and `54ec85f` change only the
ticket file, and `b961748` only the five target files (F7 a, d); `bd8db60` sets `status:
processing` before any other change (D11, F7 c); after approval only the Result cells of rows 1–9
changed (F7 b); all five commit bodies carry the skill's `## 📋 變更細節分析` section (D13).

**Waiting on the repository owner:** D2 and F2 (the Python 3.14 failures at B were handled by
pinning the interpreter, not by one of Q8's two outcomes), D3 and F5 (a home-directory path is
committed in this file), F13 (those two failures are tracked nowhere).

**Noted, low, not changed:** D6 and F14 (item 10's command is a sequence of browser-tool calls);
D7 (the Result cells point to the run Comment, which holds the full SHA and output); D8
(`checks.sh` keeps only unittest's last three lines, which matters only if a failure must be
quoted); D9 (items 1–9 check the committed Git tree through the CLI; item 10 checks the GitHub
file view); D10 and F12 (item 9 reruns at the last commit before the PR, to meet X4 literally);
D12 (「落地」 in commit titles and the ticket's zh-TW section); the ten script smells and F8–F11,
F15. Changing an approved script would change its row, so these stay as approved.

### 2026-12-12 — Row 9 change approval (Q8, outcome 2)

Stage 6 (D2, F2) found that item 9 had been pinned to Python 3.13.11 instead of taking one of Q8's
two outcomes for the two tests that already fail at B under Python 3.14.3, and (D3, F5) that this
file held a home-directory path. The repository owner was asked, with three options (Q8 outcome 2;
keep 3.13 and drop the path; Q8 outcome 1, fix in another ticket first) and the note that options 1
and 2 change approved row 9. The owner answered 「按照你的建議」. No option had been marked as
recommended, so the owner was asked again, with this question quoted in full:

> 確認一下：我的建議是第 1 個選項，也就是照 Q8 的第二種處理。內容如下：(1) 第 9 項改用 sh 找到的 python3
> （Homebrew 3.14.3）執行；(2) Expected 逐字引用 B 上的兩行「FAIL: test_deeply_nested_baseline_is_a_baseline_line (...)」
> 「FAIL: test_i1_deep_nesting (...)」以及「FAILED (failures=2)」，只要多出任何失敗行就判失敗；(3) checks.sh
> 拿掉家目錄路徑，改成印出完整的 FAIL 行；(4) 票檔其他地方的 /Users/phoenix 路徑一併移除；(5) 3.14
> 的相容性問題另開後續處理。核准這樣修改第 9 列嗎？

The owner answered: 「核准第 1 個選項」.

Applied in the commit that adds this Comment: row 9 now reads as in the checklist above; the home
directory in three places of this file (the B Comment, `checks.sh` revision 1 and the earlier
attempt's traceback) is written `~`. The 3.14 compatibility of the two tests is left to a later
ticket or open question, outside this ticket's scope.

Row 9 before the change, with its old Expected:

```text
| 9 | AC6 (X4; Q7) | `sh $S/checks.sh` (Python 3.13.11 pinned; no skill files change, so no skill tests) | exit 0 from all three checks; `git status --short` prints nothing; `RESULT: PASS` | `b961748`: exit 0, `RESULT: PASS`; outcome equals Expected (output: Comment "Checklist run at b961748") |
```

`checks.sh` revision 2 (revision 1 stays in the script sources above):

```sh
#!/bin/sh
# T-0009 final checks (X4, Q7), revision 2 (Q8 outcome 2, approved 2026-12-12).
# Usage: sh checks.sh   (from the repository root; python3 is whatever sh finds on PATH)
# unittest must fail exactly with the two lines that already fail at B under Python 3.14.
echo "HEAD $(git rev-parse HEAD); $(command -v python3); $(python3 --version)"
python3 scripts/verify-project.py; a=$?
u=$(python3 -m unittest discover -s scripts -p 'test_*.py' 2>&1); b=$?
f=$(printf '%s\n' "$u" | grep -E '^(FAIL|ERROR):|^(OK|FAILED)( |$)|^Ran ')
printf '%s\n' "$f"
want='FAIL: test_deeply_nested_baseline_is_a_baseline_line (test_check_style_skills.Round2Test.test_deeply_nested_baseline_is_a_baseline_line)
FAIL: test_i1_deep_nesting (test_verify_project.ProvenanceInputTest.test_i1_deep_nesting)
FAILED (failures=2)'
got=$(printf '%s\n' "$f" | grep -v '^Ran ')
[ "$got" = "$want" ] && ut=as-at-B || ut=DIFFERENT
python3 scripts/check_style_skills.py; c=$?
s=$(git status --short)
echo "exit: verify-project $a; unittest $b (failure lines $ut); check_style_skills $c"
echo "git status --short: [${s}]"
[ $a = 0 ] && [ $ut = as-at-B ] && [ $c = 0 ] && [ -z "$s" ] && echo "RESULT: PASS" && exit 0
echo "RESULT: FAIL"; exit 1
```

Revision 2 run on a detached worktree at B, giving the failure lines the Expected quotes:

```text
HEAD 71a9bab85f2fafbf67c019395a299c5225903302; /opt/homebrew/bin/python3; Python 3.14.3
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
FAIL: test_deeply_nested_baseline_is_a_baseline_line (test_check_style_skills.Round2Test.test_deeply_nested_baseline_is_a_baseline_line)
FAIL: test_i1_deep_nesting (test_verify_project.ProvenanceInputTest.test_i1_deep_nesting)
Ran 346 tests in 13.847s
FAILED (failures=2)
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 1 (failure lines as-at-B); check_style_skills 0
git status --short: []
RESULT: PASS
exit=0
```

### 2026-12-12 — Checklist run at `315d61d`

Items 1–9 ran in order at `315d61d63e13abdac6b052b0b6b5426ccf37c855`, after the approved change to
row 9, with `git status --short` empty. The surface is the committed Git tree, through the CLI.
Every outcome equals its Expected, all on one commit, so the checklist is the ticket's coverage
report (C3); later commits that change only this file count as the same commit. Item 10 is
`(stage 8)`.

```text
### 1
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/workflow.md T2: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T1: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T15: occurs 1 time(s) at HEAD
  docs/agents/workflow.md: HEAD equals B with T2+T1+T15 applied: True
RESULT: PASS
exit=0
### 2
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  AGENTS.md T6: occurs 1 time(s) at HEAD
  AGENTS.md T14: occurs 1 time(s) at HEAD
  AGENTS.md: HEAD equals B with T6+T14 applied: True
RESULT: PASS
exit=0
### 3
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/issue-tracker.md T8: occurs 1 time(s) at HEAD
  docs/agents/issue-tracker.md: HEAD equals B with T8 applied: True
  GLOSSARY.md T9: occurs 1 time(s) at HEAD
  GLOSSARY.md: HEAD equals B with T9 applied: True
RESULT: PASS
exit=0
### 4
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  OQ numbers at B: max 8; T13 numbers [9, 10]; next unused [9, 10]
  .proj.specs/OPEN-QUESTIONS.md T13: occurs 1 time(s) at HEAD
  .proj.specs/OPEN-QUESTIONS.md: HEAD equals B with T13 applied: True
RESULT: PASS
exit=0
### 5
B 71a9bab85f2fafbf67c019395a299c5225903302; B0 32a51620afcdffce920459ab662d7f42173b7217
  docs/agents/workflow.md  B 6a45617dd02976f26751379e3890ef4b977184c3  B0 6a45617dd02976f26751379e3890ef4b977184c3  equal
  AGENTS.md  B c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  B0 c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  equal
  docs/agents/issue-tracker.md  B 5e2c709675d1bad8a374602b2fa0f15ed0b05363  B0 5e2c709675d1bad8a374602b2fa0f15ed0b05363  equal
  GLOSSARY.md  B 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  B0 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  equal
  .proj.specs/OPEN-QUESTIONS.md  B 2d34a63c100aece7617544bb9c6e28c2cf02c177  B0 2d34a63c100aece7617544bb9c6e28c2cf02c177  equal
RESULT: no drift
exit=0
### 6
B 71a9bab85f2fafbf67c019395a299c5225903302; merge-base with HEAD 71a9bab85f2fafbf67c019395a299c5225903302; first commit bd8db607bbdb32e85d13bd1918b224ecd1081f8f
  first commit files: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  first Comment added: +### 2026-12-12 — Base B, drift check and checks at B
  B line names 71a9bab85f2fafbf67c019395a299c5225903302: yes
RESULT: PASS
exit=0
### 7
git diff 71a9bab85f2fafbf67c019395a299c5225903302...HEAD --name-only (HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855):
  .proj.specs/OPEN-QUESTIONS.md  allowed
  .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md  allowed
  AGENTS.md  allowed
  GLOSSARY.md  allowed
  docs/agents/issue-tracker.md  allowed
  docs/agents/workflow.md  allowed
RESULT: PASS
exit=0
### 8
HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855
  epic tickets: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  keys: docs_only: true, verbatim: true
  Deliverable lists T1: 1
  Deliverable lists T2: 1
  Deliverable lists T6: 1
  Deliverable lists T8: 1
  Deliverable lists T9: 1
  Deliverable lists T13: 1
  Deliverable lists T14: 1
  Deliverable lists T15: 1
  Z1 approval Comment with the owner's words: present
RESULT: PASS
exit=0
### 9
HEAD 315d61d63e13abdac6b052b0b6b5426ccf37c855; /opt/homebrew/bin/python3; Python 3.14.3
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
FAIL: test_deeply_nested_baseline_is_a_baseline_line (test_check_style_skills.Round2Test.test_deeply_nested_baseline_is_a_baseline_line)
FAIL: test_i1_deep_nesting (test_verify_project.ProvenanceInputTest.test_i1_deep_nesting)
Ran 346 tests in 15.156s
FAILED (failures=2)
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 1 (failure lines as-at-B); check_style_skills 0
git status --short: []
RESULT: PASS
exit=0
```

### 2026-12-12 — Stage 7 security review

The project `security-review` skill ran on `git diff 71a9bab...b2cbc9f`: one `harness-reviewer`
proposed 15 candidates and an independent `harness-reviewer` filtered them. No candidate is a
confirmed security defect; none crosses a trust boundary. Report:
[`review/security-T-0009.md`](../../.proj.specs/0006-docs-only-ticket-process/review/security-T-0009.md).

Items left for the repository owner (process or correctness, not security):

- SEC-01, SEC-02: the home-directory path stays once, inside the verbatim quote of the approved
  row-9 question, and in the history of `bd8db60`, `4cf4d81`, `ace158b` and `315d61d`; `main`
  already holds the same path. The merge method is the owner's choice at stage 9.
- SEC-08: Python 3.14 compatibility of the two deep-nesting tests needs a ticket or open question
  of its own.
- SEC-04, SEC-05, SEC-07, SEC-09, SEC-10, SEC-15: rule hardening for a later epic.

### 2026-12-12 — Stage 8 end-to-end: GitHub file view (AC5, E1, item 10)

**Surface:** the GitHub file view of the pushed branch `tickets/T-0009/docs-only-ticket-process`
at `8aa56ca`, on github.com, before the merge. **Tool:** the Claude desktop app's built-in browser
pane, a native browser tool that stage 8 accepts as equivalent to `/agent-browser`: `navigate`,
`read_page` (accessibility tree), `find`, `get_page_text`, and `javascript_tool` for reading the
DOM. No screenshots.

| File (`blob/tickets/T-0009/docs-only-ticket-process/…`) | Rendered Markdown | Checks |
|---|---|---|
| `docs/agents/workflow.md` | yes (`article.markdown-body`) | T1's three tables are `table` nodes in the accessibility tree; their header cells are `<th>` in `<thead>`: "Seam, Test intent, Scope, Acceptance criterion, Boundary conditions, Mutation if the first run passes"; "Seam, Tests, Measured coverage, Acceptance criterion, Uncovered, and why"; "#, Acceptance criterion, How it is checked, Expected, Result" (the tree lists the cells as named nodes and omits the bare `#`; the DOM has it as `<th>`) |
| `AGENTS.md` | yes | the Pipeline table's header cells are `<th>`: "#, Stage, Skill, Gate before moving on"; row 5 shows T14; T6 is item 2 of the Hard rules list |
| `docs/agents/issue-tracker.md` | yes | T8's YAML is a `<pre>` code block with class `highlight-source-yaml`, text `docs_only: true` / `verbatim: true` |
| `GLOSSARY.md` | yes | T9 is the last entry; like the other entries it renders as one paragraph |
| `.proj.specs/OPEN-QUESTIONS.md` | yes | the file ends with the headings "OQ-9 — …" and "OQ-10 — …" |

**Links that the landed texts add** (each `href` as rendered, each target opened as a file page,
not a 404):

- `issue-tracker.md` (T15, and twice in T1) → `…/docs/agents/issue-tracker.md`: file page.
- `OQ-1` (T1) → `…/.proj.specs/OPEN-QUESTIONS.md`: file page.
- `ADR-0006` (T1) → `…/docs/adr/0006-characterization-tests-for-equivalence-rewrites.md`: file
  page, heading "Equivalence rewrites meet the red step with characterization plus mutation".
- `workflow.md` (T8) → `…/docs/agents/workflow.md`: file page.

`get_page_text` was read on all five pages, and each region's text appears in it. The page text of
each landed region is below, taken from the rendered DOM (`innerText` of the region's elements, in
order, joined by a blank line). Each block was checked against a SHA-256 computed in the page.

**T15** (`workflow.md`, 267 characters, SHA-256 `d3c712fe2644fb291a023c36535ad884cba6970dde0443a2a0f366ea4a2d2f75`):

```text
Gate: the repository owner approves the breakdown — granularity, blocking edges, what each ticket delivers, and each ticket's kind: docs_only, and verbatim with its listed regions (issue-tracker.md). Each ticket's Comments record that approval with the owner's words.
```

**T1** (`workflow.md`, 8242 characters, SHA-256 `7a66bbc46b2b2bebdfbd385ada03b4c2c04eab9fcfe0d3a1e39a27bfd513d37c`):

```text
Stage 5 — Implement

Branch first: tickets/<ticket-id>/<ticket-slug>, from main. B is the commit on main that the branch starts from; record its full SHA as the first Comment written on the branch. While the ticket is open, do not merge or rebase onto main unless the repository owner agrees; the Comment that re-records B quotes that agreement.

Which kind of ticket. A ticket is documentation-only (docs_only: true; term in GLOSSARY.md) when every change it makes, apart from its own ticket file and the epic's files under .proj.specs/<epic>/review/ and .proj.specs/<epic>/reports/, is to prose for people and agents, even where a script checks that prose's form. Examples of such prose: the notices, licenses, GLOSSARY.md, AGENTS.md, README.md, ADRs, specs, tickets, .proj.specs/OPEN-QUESTIONS.md, docs/ prose, and a skill's body text when the change alters none of the skill's instructions (a typo, a link, a path, a license or provenance note). A change to any of these makes it a code ticket:

code or tests;
build or deploy configuration;
the frontmatter of a skill or of an agent role file;
any YAML, JSON or TOML file;
the @AGENTS.md import line in CLAUDE.md;
the part of any file that a script reads as settings or data, such as deploy/public-decks.txt, docs/agents/skill-sources.json, scripts/style-skills-baseline.json, the ## Fixed components section of a theme, the {{PROJECT_NAME}} token, or a reference file whose checksum the provenance file records.

A change to a skill's instructions is never documentation-only: a behaviour-changing skill edit waits for the harness in OQ-1, and a behaviour-preserving rewrite is a code ticket under ADR-0006. A change to a deck is deck content work, not a ticket.

A code ticket runs /implement, which uses /tdd. A documentation-only ticket runs neither: it follows its approved acceptance checklist, described below. If a documentation-only ticket turns out to need a change that would make it a code ticket, stop before making that change and ask the repository owner. If the owner agrees to it, the ticket loses docs_only and verbatim (issue-tracker.md), and a test plan table, approved as below, replaces the checklist before the change is made.

Approval is explicit. The repository owner approves the test plan table, or the checklist, before the first test is written or any file other than the ticket file changes; writing the draft into the ticket file for review is allowed. Any later change to an approved row is approved before the affected test is written or the item runs again: a row added, edited or removed, a mutation added or replaced, or an Expected changed after its item ran, in which case the record keeps the old Expected. Recording a Result or a rerun is not a change to a row. Record each approval in the ticket's Comments with the date, the commit that holds the approved table, the question the owner answered, and the owner's words quoted; an agent that relays an approval quotes the owner, not itself. A standing instruction such as "do it to completion" is not approval. For test plan tables and checklists, this rule outranks wording elsewhere that carries approvals forward, in this repository's documents and skills; it does not change how stage 9 authorizes landing.

Before the first test — the test plan table. One row is one test: one test method, or one subTest or sub-case, each with its own records. This satisfies /tdd's rule that no test is written at an unconfirmed seam. Every row names, before the table is approved, the mutation that gives it a red if its test passes on the first run. A mutation changes the code under test or a fixture, never the test itself.

Seam	Test intent	Scope	Acceptance criterion	Boundary conditions	Mutation if the first run passes

Between the tables — the red → green loop, governed by /tdd. One row per cycle, in this order: write the row's test, run it, record its red, write the minimal implementation, run it and record its green, then commit the cycle. Do not write the next row's test until the current row's cycle is committed. Before each run, git add -N every new file, so that git diff HEAD shows it. Writing every test up front is the horizontal-slicing anti-pattern: bulk tests verify imagined behaviour. Coverage is not a meaningful number here, because the code under test does not exist yet.

A test may pass on its first run only when the behaviour it checks already exists at B or was made green by an earlier row's committed cycle; its red record names B or that row. It then takes its red from the row's mutation: apply the mutation, run the test, record the failure, restore the mutated file, then run the test again and record its green. If the mutation does not make the test fail, stop and ask the repository owner; a replacement mutation is a changed row. Any other first-run pass means the implementation came first: stop and ask the repository owner. A ticket that ADR-0006 governs follows that ADR's order instead of this cycle; its table still names every mutation for approval, and its records take the form below.

Each record goes in the ticket's Comments. A red record holds:

the HEAD commit at the run;
the output of git diff HEAD -- . ':!<ticket file>' at the run, which shows this cycle's test, any implementation written in this cycle and, when one is applied, the mutation;
the failing test's name and the assertion or error message it printed. An error because the code under test does not exist yet counts as a red; an error in the test itself does not.

A green record holds the HEAD commit, the same diff and the passing test's name. The diffs in the ticket are the evidence: never rely on a Git object or a local ref, such as a git hash-object -w blob, to hold it.

Before stage 6 — the coverage report table. Now the numbers are real. A later change that adds or changes a row updates the table before the next review continues. Results from stages 7–9 are added to the ticket's Comments afterwards.

Seam	Tests	Measured coverage	Acceptance criterion	Uncovered, and why

A documentation-only ticket replaces both tables with one acceptance checklist, approved as above:

#	Acceptance criterion	How it is checked	Expected	Result

Every acceptance criterion of the ticket has at least one item.
"How it is checked" is a command. A comparison of a landed region against the spec's text is a script, whose source and full output go in the ticket.
Run items on a committed tree: git status --short lists nothing but the ticket file. Result records the commit, the output and the outcome; "Result equals Expected" compares the outcome.
Run the items in order; there is no red. A failing item keeps its Result, and each rerun after a fix is added to the same item's Result.
One item checks scope: git diff <B>...HEAD --name-only lists only the files the ticket's Deliverable names, the ticket file, and the epic's review and report files.
Items that can only run at stage 8 are marked (stage 8) and filled then; a failing (stage 8) item blocks stage 9.
The last item not marked (stage 8) runs python3 scripts/verify-project.py, python3 -m unittest discover -s scripts -p 'test_*.py', python3 scripts/check_style_skills.py, and the tests of any skill whose files the ticket changes, and expects each to exit 0.
Before the first change, run those checks at B and record the output. If one already fails at B, stop and ask the repository owner, who chooses one of two outcomes: the failure is fixed in another ticket first and B is re-recorded with that agreement; or the ticket proceeds with that item's Expected quoting the exact failure lines at B, and any further failure line fails the item.
After any later change to a file the ticket changes, other than the ticket file, rerun every item not marked (stage 8).

The checklist is the ticket's coverage report once every item not marked (stage 8) has a latest outcome equal to its Expected, all from runs on one commit; a commit that changes only the ticket file counts as the same commit.

Gate: the test plan table or the checklist is approved before the first test is written or any file other than the ticket file changes; the coverage report table, or the checklist meeting the condition above, exists before stage 6.
```

**T2** (`workflow.md`, 1008 characters, SHA-256 `cc4c1e6e277efa106304e01c8e47847979d807bd9bad24f340005a1f7dc0c8b6`):

```text
Verbatim regions. A ticket with docs_only: true and verbatim: true lists the regions whose complete text its spec gives. For each listed region the ticket records a comparison script, its source and its full output. The script compares the landed text, at its place in the file, with the spec's text as it stands on main at the ticket's B, by the comparison the spec defines (character for character when it defines none). The stage-6 Spec axis reads the script and the spec text and confirms that the script compares the right regions at the right places. A region whose recorded comparison matches is not reviewed again for its wording; for those regions only, this replaces the full-diff review that the code-review skill and runtime.md would otherwise require. A region that does not match, a region changed after its comparison ran, and the rest of the change, including the ticket's Comments, the evidence behind each acceptance criterion and any change outside the ticket's scope, get the full review.
```

**T14** (`AGENTS.md`, 189 characters, SHA-256 `eeec8ef467da873604d86835fc7aad34cf01cd409aade63021ffa018e5ed8f42`):

```text
5	Implement	/implement + /tdd; a checklist for a documentation-only ticket	test plan table approved, then red → green; or the checklist approved, then every item not marked (stage 8) passes
```

**T6** (`AGENTS.md`, 412 characters, SHA-256 `60033ffde6178f430a6283ea4393d623e1d278a655ce63f8f63e76567f56f9b7`):

```text
Two tables gate a ticket's tests. A test plan table, which the repository owner approves explicitly before the first test is written or any file other than the ticket file changes; a coverage report table before stage 6. Between them, /tdd governs the loop: one row, one test, one minimal implementation per cycle. A documentation-only ticket uses one approved acceptance checklist instead; see the workflow doc.
```

**T8** (`docs/agents/issue-tracker.md`, 852 characters, SHA-256 `aeddb52550a01b057e290860822ace6be7fee98d97140870c96a202c86988151`):

```text
Two optional frontmatter keys mark a ticket's kind:

docs_only: true
verbatim: true

docs_only: true marks a documentation-only ticket (GLOSSARY.md). verbatim: true, only with docs_only: true, says the spec gives the complete text of the regions listed under the ticket's Deliverable. A ticket without docs_only: true is a code ticket. Both keys are set at stage 4, shown in the breakdown the repository owner approves, and that approval is recorded in each ticket's Comments. Write each key only as key: true. Any other value, or verbatim without docs_only, is an error: fix the breakdown before the ticket's status becomes processing. Later, adding, removing or changing a key needs the owner's approval, recorded in the ticket's Comments; a ticket that loses docs_only loses verbatim with it. Stages 5 and 6 of workflow.md say what each key changes.
```

**T9** (`GLOSSARY.md`, 427 characters, SHA-256 `0773c0eeb6537ff9fa80fa39f9a5e0a2e17e08e5790dbc20fd2b4e37a0b4f2c5`):

```text
Documentation-only ticket (純文件票): A ticket that changes only prose written for people and agents to read, even where a script checks that prose's form: not code, configuration, the part of a file a script reads as settings or data, a skill's instructions, or a deck. It is marked as one when the epic is broken into tickets, and the mark changes later only with the repository owner's approval. Avoid: docs ticket, prose ticket
```

**T13** (`.proj.specs/OPEN-QUESTIONS.md`, 1869 characters, SHA-256 `fbb6695bb014caa887c89205ba58a3ed232253c499a986c153c5a2a83fc1d52f`):

```text
OQ-9 — A record script that enforces one row per cycle

Question: Should a script refuse to record a second red under the same test state, so that "one row per cycle" is enforced rather than only written down?
Why open: Batch-written tests recurred three times in epic 0005 although each was recorded (0005-license-reference-check/retrospective.md, 「下次要改」 item 1). Epic 0006 writes the rule, with one commit per cycle, into docs/agents/workflow.md; a script is code, outside that documentation-only epic (0006-docs-only-ticket-process/grill.md, decision 1).
Blocks: nothing now; the rule relies on the agent and on stage 6.
Settles it: a template-work epic that adds the script with its tests, or a code epic, such as the notices-grammar epic, that runs under the written rule without a recurrence in its committed cycles.

OQ-10 — Project skills that predate the epic 0006 rules

Question: Should the project skills state the epic 0006 rules themselves?
Why open: Epic 0006 left the skills unchanged (0006-docs-only-ticket-process/grill.md, Q11; review/round-1.md, R5 and R6). Only docs/agents/workflow.md and AGENTS.md say that a documentation-only ticket skips /implement and /tdd, that verbatim regions skip the code-review skill's full-diff review, and that explicit approval outranks the carry-forward wording in the implement and tdd skills, docs/agents/runtime.md and docs/agents/codex.md. The tune-skills keep list still names "the two test tables", and /to-tickets does not show a ticket's kind.
Blocks: nothing now; an agent that loads a skill without reading the workflow doc may follow the old rule.
Settles it: a template-work epic that edits implement, tdd, to-tickets, code-review and the tune-skills keep list in both runtimes, records each local adaptation in docs/agents/skill-sources.json, and aligns docs/agents/runtime.md and docs/agents/codex.md.
```

### 2026-12-12 — Final checklist run and acceptance summary

Items 1–9 ran in order at `3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a`, the last commit before the
PR, with `git status --short` empty (X4). The surface is the committed Git tree, through the CLI.
The commit that records this run changes only this file.

```text
### 1
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/workflow.md T2: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T1: occurs 1 time(s) at HEAD
  docs/agents/workflow.md T15: occurs 1 time(s) at HEAD
  docs/agents/workflow.md: HEAD equals B with T2+T1+T15 applied: True
RESULT: PASS
exit=0
### 2
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  AGENTS.md T6: occurs 1 time(s) at HEAD
  AGENTS.md T14: occurs 1 time(s) at HEAD
  AGENTS.md: HEAD equals B with T6+T14 applied: True
RESULT: PASS
exit=0
### 3
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  docs/agents/issue-tracker.md T8: occurs 1 time(s) at HEAD
  docs/agents/issue-tracker.md: HEAD equals B with T8 applied: True
  GLOSSARY.md T9: occurs 1 time(s) at HEAD
  GLOSSARY.md: HEAD equals B with T9 applied: True
RESULT: PASS
exit=0
### 4
B 71a9bab85f2fafbf67c019395a299c5225903302; HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a
target texts read from .proj.specs/0006-docs-only-ticket-process/traceability.md at B: ['T1', 'T2', 'T6', 'T8', 'T9', 'T13', 'T14', 'T15']
  OQ numbers at B: max 8; T13 numbers [9, 10]; next unused [9, 10]
  .proj.specs/OPEN-QUESTIONS.md T13: occurs 1 time(s) at HEAD
  .proj.specs/OPEN-QUESTIONS.md: HEAD equals B with T13 applied: True
RESULT: PASS
exit=0
### 5
B 71a9bab85f2fafbf67c019395a299c5225903302; B0 32a51620afcdffce920459ab662d7f42173b7217
  docs/agents/workflow.md  B 6a45617dd02976f26751379e3890ef4b977184c3  B0 6a45617dd02976f26751379e3890ef4b977184c3  equal
  AGENTS.md  B c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  B0 c04e92edab27ed6e9aeddaa3688ec0567a72ba0b  equal
  docs/agents/issue-tracker.md  B 5e2c709675d1bad8a374602b2fa0f15ed0b05363  B0 5e2c709675d1bad8a374602b2fa0f15ed0b05363  equal
  GLOSSARY.md  B 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  B0 5ac50228b7d10f7c27decf44b7e69953fcb4dd26  equal
  .proj.specs/OPEN-QUESTIONS.md  B 2d34a63c100aece7617544bb9c6e28c2cf02c177  B0 2d34a63c100aece7617544bb9c6e28c2cf02c177  equal
RESULT: no drift
exit=0
### 6
B 71a9bab85f2fafbf67c019395a299c5225903302; merge-base with HEAD 71a9bab85f2fafbf67c019395a299c5225903302; first commit bd8db607bbdb32e85d13bd1918b224ecd1081f8f
  first commit files: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  first Comment added: +### 2026-12-12 — Base B, drift check and checks at B
  B line names 71a9bab85f2fafbf67c019395a299c5225903302: yes
RESULT: PASS
exit=0
### 7
git diff 71a9bab85f2fafbf67c019395a299c5225903302...HEAD --name-only (HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a):
  .proj.specs/0006-docs-only-ticket-process/review/security-T-0009.md  allowed
  .proj.specs/OPEN-QUESTIONS.md  allowed
  .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md  allowed
  AGENTS.md  allowed
  GLOSSARY.md  allowed
  docs/agents/issue-tracker.md  allowed
  docs/agents/workflow.md  allowed
RESULT: PASS
exit=0
### 8
HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a
  epic tickets: .proj.tickets/0006-docs-only-ticket-process/T-0009-docs-only-ticket-process.md
  keys: docs_only: true, verbatim: true
  Deliverable lists T1: 1
  Deliverable lists T2: 1
  Deliverable lists T6: 1
  Deliverable lists T8: 1
  Deliverable lists T9: 1
  Deliverable lists T13: 1
  Deliverable lists T14: 1
  Deliverable lists T15: 1
  Z1 approval Comment with the owner's words: present
RESULT: PASS
exit=0
### 9
HEAD 3968e8a4fa4dae6205d5d7ea5a4056c5b797ba5a; /opt/homebrew/bin/python3; Python 3.14.3
PASS: shared instructions, 45 skills across Claude/Codex trees, invocation policies, helper assets, native role configs, the glossary convention and license references
Static/offline checks only; confirm discovery in fresh Claude Code and Codex sessions.
FAIL: test_deeply_nested_baseline_is_a_baseline_line (test_check_style_skills.Round2Test.test_deeply_nested_baseline_is_a_baseline_line)
FAIL: test_i1_deep_nesting (test_verify_project.ProvenanceInputTest.test_i1_deep_nesting)
Ran 346 tests in 13.771s
FAILED (failures=2)
PASS: 5 style skills match the baseline generated from d1c8857
exit: verify-project 0; unittest 1 (failure lines as-at-B); check_style_skills 0
git status --short: []
RESULT: PASS
exit=0
```

| AC | Met by | Surface |
|---|---|---|
| AC1 | item 1 (T15, T1, T2 match; nothing else in `workflow.md` changes) | committed Git tree, CLI |
| AC2 | item 2 (T6, T14) | committed Git tree, CLI |
| AC3 | item 3 (T8, T9) | committed Git tree, CLI |
| AC4 | item 4 (T13 as OQ-9, OQ-10) | committed Git tree, CLI |
| AC5 | item 10 (E1), Comment "Stage 8 end-to-end" | GitHub file view of the pushed branch, built-in browser pane |
| AC6 | items 5 (X5), 6 (X3), 7 (X1), 8 (X6), 9 (X4); X2 through items 1–4 | committed Git tree, CLI |
| AC7 | item 8, and the Z1 Comment | ticket file at HEAD |

Stages 6 and 7 are recorded above; stage 9 is the PR, which the repository owner merges.

### 2026-12-12 — Landed

PR #16 merged into `main` at 2026-12-12T06:38:18Z as merge commit
`e2a96b378cef3259f60678352f4be674eb5e1865`, head `bea9696`, confirmed with `gh pr view 16`. The
repository owner asked for the merge ("Merge PR #16") without naming a method; the supervisor
session used a merge commit, as for PR #15, which keeps the per-cycle commits this ticket
references. `status` is now `done`. This change is committed on the
epic 0006 close-out branch (`specs/0006-docs-only-ticket-process-closeout`, from `e2a96b3`) and
reaches `main` with the close-out's PR. T-0009 was epic 0006's only ticket, so every ticket of the
epic has landed; the close-out follows `docs/agents/workflow.md` ("Epic close-out").

Still open for the repository owner, not part of this ticket: tracking the two deep-nesting tests
that fail under Python 3.14 (`test_i1_deep_nesting`,
`test_deeply_nested_baseline_is_a_baseline_line`).
