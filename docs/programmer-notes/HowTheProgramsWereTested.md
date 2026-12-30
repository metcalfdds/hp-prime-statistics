# How the programs were tested: notes for programmers

The story of the check of every program, from 21 to 24 December 2026: what was asked of each one, where each check ran, which kind of check found which kind of fault, and what nobody has tried. [The testing tools](TestingTools.md) describes the tools themselves, and [The faults that taught the most](FaultsThatTaughtTheMost.md) tells the faults one by one.

Every number here comes from a saved record: `verify/standard/RESULTS.md`, the README of a round, or a comment on a pull request. Where a check ran stands beside each number, because three places are easy to mix up. **The runner** is a simulation on a PC. **The Virtual Calculator** is HP's own calculator program for a PC; here it ran on Roger's PC. **A real HP Prime** is a G1 or a G2 in the hand.

## What was checked, and against what

- **Before 21 December,** each version of a program had its own script. Those scripts had mostly checked that the program runs, that its screens fit, and that ordinary examples agree with R.
- **On 21 December** a reading of every program by hand found faults that those rounds had missed. Roger asked for one written standard, and said "Yes, use that standard". It is `verify/standard/README.md`.
- **The standard has four points,** and a program passes when it passes all four, in one version, on one date:

| Point | What must be true |
|---|---|
| 1. Unusual entries | 0, a negative number, a decimal, an empty list, all values equal, one step past each limit, Cancel at every form: each gives the right answer, or a sentence that says which numbers are allowed |
| 2. The screen matches the math | A student who does the arithmetic with the numbers shown gets the answer shown; no old number stays; each sentence is true for every result that brings it up |
| 3. Choices are explained | Each limit, default, and rule of thumb that can change an answer is named on the screen or on the help page one key away |
| 4. Saved tests | Every fault that was found has a test, run with the entries that showed it, and one command runs all of them |

- **The programs are 92:** 65 in the main set, the six showcase programs, CipherLab's five parts, Claude's twelve Math Labs, the three casino games, and Sudoku. (It was 91 until PhotoGramLab went into the main set on 23 December.)

## How the work went

| Round | What it did | Saved tests afterwards, all passed in the runner |
|---|---|---|
| 104 | An improvement loop on the five Labs that scored lowest. A reviewer who had not seen the program scored the old and the new version side by side, in random order | |
| 105 | The other 96 programs read by hand. 26 of them had a wrong number or a false statement | 26 tests, 585 checks |
| 107 | The four points for the first 31 programs | 57 tests, 4,250 checks |
| 109 to 122 | The four points for all the others, in small batches | 65 tests, 5,081 checks (after round 109) |
| 123 | Eleven choices that were Roger's to make. He said "Make all 11", and with them all 91 programs passed in the runner | 120 tests, 9,763 checks |
| 124 to 126 | The Virtual Calculator, and what it showed | 121 tests, 9,981 checks |
| 127 | The small faults that were left, in 38 programs | 122 tests, 10,079 checks |
| 129 | 64 examples that HP had printed with its own programs, 149 numbers, all right. Twelve programs show many of them now | |
| 133, 135 | The opening screens and Help in ChatGPT's words, and every screen of Volumes I to III read for four questions: what it does, what to enter, what comes out, how to read it | 124 tests, 11,457 checks |
| 138, 139 | Faults of the test tools mended; PhotoGramLab into the main set | 125 tests, 11,490 checks |

The rounds of programs under test are in `verify/round104/` to `verify/round139/`, each with a README.

## On the Virtual Calculator

All 91 programs were played on it on 22 December 2026, and all pass Check ("No errors in the program"). These parts have a count of steps:

| Which | Steps that gave what the list says | Where it is written |
|---|---|---|
| The first 26 programs | 126 of 134 | a comment on pull request 125 |
| Eleven programs, FDAES, DNAMixLR, and GlassLab among them | 58 of 67 | a comment on pull request 131 |
| Seven of those, after mending | 26 of 28 | a comment on pull request 131 |
| The next 16 programs | 60 of 63 | a comment on pull request 131 |

A step that did not come out as listed was not always a fault. Some asked for something that the program does not have, and one went by too fast to be seen.

Eleven programs had a fault there that stops the program, gives a wrong number, or shows something that a reader would take wrongly (`verify/round126b/README.md`). They were mended the same day. Every version that is current now has passed Check, and the pages that changed were looked at. **That is less than playing the whole program again.** The column "Virtual Calculator" in `verify/standard/RESULTS.md` says exactly what was looked at in each version.

## Which check finds what

| Check | What it found that the others had not |
|---|---|
| Reading the program's text and every sentence | Statements that are true for the example and false for another result; formulas credited to the wrong paper; one word used for two things |
| Unusual entries in the runner | Numbers changed without a word; 0 divided by 0; rounding taken for scatter; codes such as 999 on the screen |
| The numbers of a page worked out again from the page itself | Lines of arithmetic that do not come out as printed; small numbers written as 0.000 |
| Random use, with thousands of keys and taps | Stops, texts on top of each other, lines past the edge |
| A reader who edits the prose | Sentences that say too much, such as a t curve that "is" the normal curve, and a volume number copied wrongly |
| The Virtual Calculator | Whatever the runner had wrong too: a key's number, a command that refuses a number, how many boxes a form shows, how wide a letter is, random numbers that start at the same place |

No row makes another one unnecessary. The runner tries thousands of entries that nobody would type by hand, and it believes what its author believed. The Virtual Calculator is right about the calculator, and a person or a script can only try a few steps there.

## Decisions, and why

- **A score never stands in for a run.** "Not checked" stands wherever nothing was run, and a new version starts again at "not checked".
- **A fault found in one program is looked for in all.** One test uses every program at random (`verify/standard/tests/test_AllPrograms.py`), and one looks in every program for the faults that only the Virtual Calculator had shown (`verify/standard/tests/test_VCCheck.py`).
- **When the runner was wrong, it was mended first.** It now stops where the calculator stops. With that alone, the old versions of ResampLab, FinanceLab, TDist3D, and StatDist fail their tests.
- **Before a mend, the program's own notes were read.** Three of the first five faults on the list were decisions with a reason, such as the limit of 0.999 in BayesTree. Their arithmetic stayed, and the screen now says why.
- **Choices go to Roger.** A test can show that a limit is not explained. It cannot say what the limit should be.
- **A version that is live never changes under the same number.** Rounds 107 and 126 gave new numbers for that reason alone.

## What it cost to run

- The 125 saved tests took about 5 minutes on a PC, eight at a time (`verify/round138/README.md`).
- Nobody recorded the hours of the reading or of the mending. The repository keeps the times of commits, and those are not hours of work.

## Limits, and what is not done

- **No version in the table has been checked on a real HP Prime.** Its column reads "not checked in this version" for every program. Earlier versions of many programs did run on a G1 and a G2; the pages of the single programs say which.
- **Nothing here was tried on an iPhone or an iPad.**
- **"92 of 92 have passed all four points" is a statement about the runner.** The runner has no CAS and no MicroPython, its text is a little different in width, and its times are counts of steps.
- **How fast a G1 is, a finger on the glass, a key held down, and two fingers** cannot be settled on a PC.
- **The reading and the testing were done by an AI assistant.** A person has not checked the results line by line.
- **Passing is not proof.** After all four points had passed in the runner, the Virtual Calculator still showed eleven programs with a fault that mattered. The table says what was checked, and no more.
