# The testing story, for Volume IV and Lessons Learned (24 December 2026)

Roger, 24 December 2026, of the check of every program: "And of course we need to put info in the Vol 4 and and lessons learned". This folder has no round number, because other sessions had work open on the same day. **No program, website page, download or book manuscript changed.**

| What | Where |
|---|---|
| How the programs were tested, from the four-point standard to the Virtual Calculator, and what nobody has tried | `docs/programmer-notes/HowTheProgramsWereTested.md` |
| Eighteen faults with a lesson: what a student saw, why, why the tests had missed it, how it was solved | `docs/programmer-notes/FaultsThatTaughtTheMost.md` |
| BloodLab beta ver01, in the shape of the other pages | `docs/programmer-notes/BloodLab.md` |
| Lessons Learned v7zzzza: rules 175 to 193, the four-point standard among the testing steps, new facts about the calculator, and one correction | `docs/lessons-learned_v7zzzza.md`, which `make_ll_v7zzzza.py` builds from v7zzzz |

BetaDistLab's page was there already (round 140).

**The correction.** Lessons Learned and `docs/ppl-rules-for-any-assistant.md` both listed `GETKEY` 42 as the 0 key. It is 47, and 42 is the 1 key (shown on the Virtual Calculator with a small test program, in the comment of 22 December on pull request 125). The programs were mended in round 107; the two documents are mended here.

## Where the numbers come from

From `verify/standard/results.json` and `RESULTS.md`, the READMEs of rounds 100 to 140 and of `verify/bloodlab_ver01/`, the change notes, and the comments on pull requests 125 and 131. A number that stands in none of them is not given. Nobody recorded the hours of the reading, the mending or BloodLab, and the pages say so.

## Checks

- `make_ll_v7zzzza.py --check`: the file is what the script writes; every line of v7zzzz is still there but for five with a correction; the rules run from 175 to 193 with no number used twice; every file that the new text names is in the repository.
- `verify/round137/check_notes.py`: the index and the pages match, and every file, routine and command that a page names is in the repository.
- `verify/standard/run_all.py`, the command that the new step of section 17 gives, run in a fresh workspace. **126 of the 127 saved tests pass there, 11,790 checks, 0 failed.** The first run had stopped in 16, because R, SciPy and hp-prime-kit were not there; with R and SciPy 15 of them were run again. `test_RunnerPOS.py` was not run, because hp-prime-kit was not there. The step now says what it needs.

Their outputs are in `checks_output.txt`. All of it ran on a PC in the cloud. Nothing was run on a calculator, because no program changed.
