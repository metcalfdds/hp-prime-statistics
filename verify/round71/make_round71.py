#!/usr/bin/env python3
"""Round 71 (8 December 2026, night): Lessons Learned v7zzzj.

No program changes.  Run once, after
    git mv docs/lessons-learned_v7zzzi.md docs/lessons-learned_v7zzzj.md
Every replacement below must match exactly as often as it says, or the
script stops before writing anything.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
LL = ROOT / "docs" / "lessons-learned_v7zzzj.md"

OLD_HEAD = ("*Roger Metcalf & Claude \u00b7 v7zzzi \u00b7 8 December 2026, round 69: "
            "probabilities in the frequency column of Statistics 1Var, run on our "
            "Virtual Calculator (v7zzzh \u00b7")
NEW_HEAD = ("*Roger Metcalf & Claude \u00b7 v7zzzj \u00b7 8 December 2026, night, round 71: "
            "what our Virtual Calculator said about the programs printed in a new book "
            "on the Prime (v7zzzi \u00b7 8 December 2026, round 69: probabilities in the "
            "frequency column of Statistics 1Var, run on our Virtual Calculator (v7zzzh \u00b7")

WHAT_CHANGED = """**What changed in v7zzzj** (8 Dec 2026, night; round 71, `verify/round71/README.md`). Roger put three new books into `D:\\HP-Prime` and asked what in them would help us and what errors they hold (19:50). One of them, Richard Murdoch Montgomery's *The HP Prime Mathematical Laboratory* (2026), prints about 70 short programs in HP PPL. Nine of them were Checked and run on our Virtual Calculator 2.4.2 (build 2026-09-09), with two small programs of our own for the length of a LOCAL statement. No program of ours changed. The three reviews are in the claude.ai Project and beside each book on Roger's computer, not in this repository.

- **A LOCAL statement takes at most 8 names** (\u00a72; our rule of 6 stands). `verify/round71/MMLL8_beta_ver01.txt` (8 names in one LOCAL) passed Check, and `MMLL9_beta_ver01.txt` (9 names) was "Syntax Error"; the book's RK4 program, with 10 names in one LOCAL, was refused too. The documented figure of 8 is right. Our rule of 6 keeps a margin, and the gate holds it.
- **A parameter named after a built-in command is "Syntax Error" at Check** (\u00a714 rule 137): the book's `SQRTNEWTON(A,TOL,MAX)` and `SAFEPIX35(X,Y,DEBUG)`. `ppl_check` already scans parameter names against the built-ins, ignoring case, so the gate catches this.
- **`EXPORT G;` is "Syntax Error"** (\u00a714 rule 137), because G is already one of Home's variables A to Z. A program's `LOCAL G` hides Home's G without it.
- **A LOCAL named STEP passed Check and ran**, in the book's Euler program; `LOCAL ANS` and parameters named BETA and GAMMA passed Check too, and `RANDINT()` with no arguments ran. Our rule against the name STEP stays (\u00a75): it costs nothing, and a reader takes the name for the keyword of `FOR ... STEP`.
- **A number typed with more than 12 digits is rounded to 12, not cut off** (\u00a711): 1.99999999999999 shows as 2. Schroeder's arithmetic guide (2022), pages 2 and 46, says "truncated."
- **A program printed in a book is Checked and run before anything is taken from it** (\u00a714 rule 138). Four of the book's programs failed Check, and two more gave wrong answers on the calculator: a one-pass standard deviation gave 0.264575131106 for {1000000.1, 1000000.2, 1000000.3}, whose standard deviation is 0.1 (the reason that \u00a711 takes a standard deviation from the deviations in a second pass), and a "stable" quadratic formula divided by zero for b = -100,000,000.

"""

OLD_CEIL = "  - The true ceiling has never been established.\n"
NEW_CEIL = ("  - The ceiling is 8 (v7zzzj; Virtual Calculator 2.4.2, `verify/round71/`): "
            "8 names in one LOCAL passed Check, and 9 were \"Syntax Error\".\n")

OLD_STEP = ("- **Scan every new name** against PPL keywords: `STEP` (use `stp`), `TO`, `FROM`, "
            "`DO`, `OR`, `AND`, `MOD`, `e`, `Re`. The syntax error lands at the usage line.")
NEW_STEP = OLD_STEP + (" (v7zzzj: on firmware 2.4.2 the Virtual Calculator took a LOCAL named "
                       "`STEP` and ran it, in a book's Euler program; the rule stands, because "
                       "a reader takes the name for the keyword.)")

OLD_NUM = "## 11 \u00b7 Numerical methods\n\n"
NEW_NUM = OLD_NUM + ("- **A number typed with more than 12 digits is rounded to 12, not cut off** "
                     "(v7zzzj; Virtual Calculator 2.4.2). 1.99999999999999 (a 1 and fourteen "
                     "9s) shows as 2, where cutting it off would give 1.99999999999. Some books "
                     "say \"truncated\" (Schroeder's arithmetic guide, 2022, pages 2 and 46); "
                     "tell a student \"rounded.\"\n")

OLD_RULE = "136. **A tolerance may keep a point on a line; it may never make a point that misses a limit into an answer**"
NEW_RULES = (
    "137. **No parameter is named after a built-in command, and no variable is EXPORTed under "
    "one of Home's letters A to Z** (v7zzzj). The Virtual Calculator refused "
    "`SQRTNEWTON(A,TOL,MAX)`, `SAFEPIX35(X,Y,DEBUG)` and `EXPORT G;` at Check with \"Syntax "
    "Error\". Our prefixes keep us clear of both.\n"
    "138. **A program printed in a book is Checked and run on the Virtual Calculator before "
    "anything is taken from it, and its answers are worked out again** (v7zzzj). Four of the "
    "70 or so programs of Montgomery's *The HP Prime Mathematical Laboratory* (2026) failed "
    "Check and two gave wrong answers, and the book's own front matter says that its "
    "program names are provisional until tested. Rule 131 holds for its words.\n")


def sub(text, old, new, count, what):
    n = text.count(old)
    if n != count:
        sys.exit(f"STOP: {what}: found {n}, expected {count}")
    return text.replace(old, new)


def main():
    t = LL.read_text(encoding="utf-8")
    t = sub(t, OLD_HEAD, NEW_HEAD, 1, "header")
    # The header line ends with the closing parentheses of the nested
    # versions; one more version needs one more.
    lines = t.split("\n")
    if not lines[1].endswith("))))))*"):
        sys.exit("STOP: header line does not end as expected")
    lines[1] = lines[1][:-1] + ")*"
    t = "\n".join(lines)
    t = sub(t, "**What changed in v7zzzi**", WHAT_CHANGED + "**What changed in v7zzzi**", 1, "what changed")
    t = sub(t, OLD_CEIL, NEW_CEIL, 1, "LOCAL ceiling")
    t = sub(t, OLD_STEP, NEW_STEP, 1, "STEP")
    t = sub(t, OLD_NUM, NEW_NUM, 1, "section 11")
    # the new rules go after rule 136, at the end of section 14
    i = t.index(OLD_RULE)
    j = t.index("\n", i) + 1
    t = t[:j] + NEW_RULES + t[j:]
    LL.write_text(t, encoding="utf-8")

    # links to the newest letter
    for rel, count in (("README.md", 3), ("START_HERE.md", 2), ("docs/README.md", 1)):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        s = sub(s, "lessons-learned_v7zzzi.md", "lessons-learned_v7zzzj.md", count, rel)
        p.write_text(s, encoding="utf-8")
    print("round 71: Lessons Learned v7zzzj written; links in README.md, START_HERE.md, docs/README.md")


if __name__ == "__main__":
    main()
