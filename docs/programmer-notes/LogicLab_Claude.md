# LogicLab_Claude: notes for programmers

`math-theory-claude/LogicLab_Claude.txt`. PPL only, Home side only. The largest of the twelve Math Labs, and the only one that is a working tool and not a look at an unsolved problem. Its notes file, `LogicLab_Claude_notes.txt`, describes every screen and gives check values.

## What it does

Truth tables for a typed or tapped statement of up to 5 letters, with the value of every part; a test of whether two statements are equivalent; a test of whether an argument is valid, with a counterexample row when it is not; Venn diagrams of set expressions on three circles; and Venn diagrams of syllogisms, with or without existential import.

## How it is built

- **A statement is a list of piece codes,** not text: 1 to 5 for the letters, 10 and 11 for 0 and 1, 20 to 26 for the operators, 30 and 31 for the parentheses. The keypad adds a code; the Type box turns words such as IMP, AND, OR, IFF, and NOT into codes.
- **A left-to-right check accepts or refuses each piece as it comes** (`LLState`). So a wrong statement cannot be built on the keypad, and a typed one is refused with a reason.
- **Dijkstra's shunting-yard method** (`LLRPN`) puts the statement into postfix order.
- **A stack evaluates the postfix form for each row** (`LLEval`) and records every operator's value, which is the Parts view. A second stack (`LLParts`) builds each part's text.
- **A syllogism is decided by trying all 256 ways** of making the 8 regions of three circles empty or not (`LLSyCheck`). The argument is valid when no way makes the premises true and the conclusion false. The 256 ways are looked up in lists, and only when the syllogism or Import changes.
- **The Venn shading is drawn one pixel row at a time.** The circles' edges cut each row into pieces, and each piece lies in one region. No trigonometry is used, so the calculator's angle setting cannot matter.

## Decisions, and why

- **Brute force over 256 cases, not the rules of the syllogism.** It is exact, it gives the counterexample for free, and it treats import as one more condition.
- **Import is off at the start:** the modern reading, in which "All" and "No" do not say that anything exists. One tap changes it.
- **At most 5 letters, 3 sets, and 40 pieces.** 32 rows are two pages of a table, and three circles are the most that can be drawn as circles.
- **The column of the whole statement is headed "=".** It was headed S, which is also one of the letters.

## What we learned

- **A tap is two events.** A touch key that led straight to a menu could end the whole program: the tap was read when the finger went down, the menu opened, and the finger lifting outside the menu's box cancelled it. Every tap now waits for the finger to lift. Found on the Virtual Calculator.
- **`INPUT` with the string type takes plain text without quotes.** That made the Type box possible. Tried on the Virtual Calculator before it was relied on.
- **A check and its picture must use the same rule.** With Import on, the verdict on Darapti changed and the picture did not: Import was used in the check and not in the drawing.
- **"Only because" was too strong.** When the premises contradict each other, any conclusion follows. The page said the argument was valid "only because" of that, also when the conclusion follows anyway.
- **A list used the wrong way round.** The message for a misplaced operator named signs that cannot stand before it: the list of signs that may come next was used for the sign before.
- **Work done again after every key.** The syllogism screen took about 16 seconds on a G1 by the simulation's count, and again after each key. It is ready in about 3 now.
- **Back is not Cancel.** Cancel on the keypad went to the menu and lost what was built. Back now goes one step and keeps it.

## Limits, and what is not done

- Version 1.01 was tested on the Virtual Calculator on 19 December 2026, all seven screens against the check values. Not run on a G1 or a G2; the times are estimates from the simulation.

<!-- facts:begin -->
## Its history in the repository

- **First there:** 18 December 2026, 21:18 (commit `3adfda7`, "Add LogicLab_Claude 1.01 to math-theory-claude").
- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.
- **Now:** 1.05, 2,125 lines, 78,589 characters, 56 PPL routines.
- **Changed on 4 days** (18 December, 21 December, 22 December, 23 December), in 19 commits that touch a file of its name.
- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.

## Its tests

- **`verify/standard/tests/test_LogicLab.py`** (203 lines): 194 checks, 0 failed, in the saved run of 23 December 2026. It runs the program's own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.
- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).
- **On the Virtual Calculator:** 1.05: Check, the first page, and the page after it, 23 Dec 2026 (1.04: passes Check, and every change is seen on the screen, 23 Dec 2026).
- **On a real HP Prime:** not checked in this version.
<!-- facts:end -->
