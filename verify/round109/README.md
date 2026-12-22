# Round 109 (22 December 2026): the seven other Math Labs, held to the four-point standard

After the five Labs of rounds 104 and 107, the seven that scored lowest came next: EuclidLab, PvsNPLab, CollatzLab, FirstDigitLab, RiemannLab, PiDigitsLab and LogicLab. Each was read and scored (6 to 9 of 20), mended, and given the tests of the standard (`../standard/README.md`): unusual entries in every form, every number on the screen worked out again without the program, each limit and choice named on a help page.

**Result: all seven pass the four points, in simulation.** `../standard/RESULTS.md` has the table of all programs: 37 of the repo's own 91 pass so far.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. After that check, and before a release, `MathLabs_hpprgm.zip`, the Prime Loader and `program-index/` need the new files.

## What every one of the seven has now

- An opening page: what the Lab is for, and what to do first.
- A Help key on every working screen, with the words, the limits and the reasons for them; a Menu key that goes to the list of screens, and Quit there.
- Forms that take only numbers where a number belongs, say which numbers are allowed, and ask again. Cancel keeps what was on the screen.
- The calculator's own soft keys (`DRAWMENU`), and a wait routine that empties old keys first and ignores keys and taps that mean nothing on that screen.
- Pictures that are drawn once, and long jobs that say so; Esc stops the longest ones.
- The four Home settings that the book uses.

## The faults, and why each happened

| Program | What was wrong | Why it happened |
|---|---|---|
| EuclidLab | The smallest pair of numbers that needs 1 step was given as 2 and 1; it is 1 and 1 | The rule with Fibonacci numbers starts at 2 steps |
| EuclidLab | About said that every quotient of 89 and 55 is 1; the last one is 2 | The rule was shortened |
| EuclidLab | About said that 1,000,000 and 1 make one giant square; they make a million small ones | The picture was not worked out |
| EuclidLab | The table of worst cases stopped at 55 steps; numbers of 12 digits can take 57 | F(57) was taken for the last Fibonacci number with 12 digits; it is F(59) |
| EuclidLab | With 10 pairs the interval for pi could end at 0.000 | A lower limit below 0 was set to 0; at least 30 pairs are drawn now |
| EuclidLab | The letter p stood for the proportion and for the p-value on one page | Both are usual names |
| EuclidLab | The second of the two numbers on the Facts page ran off the screen for long numbers | The line was made for short ones |
| PvsNPLab | Watch the Search said "No answer" at the end of a search that had found answers | The last sentence did not ask how many matches there had been |
| PvsNPLab | After a search without an answer the page still spoke of checking the answer | One text for both outcomes |
| PvsNPLab | The timed searches were said to take several seconds; they took about 52 s on the older calculator | The time had been guessed, not worked out |
| PvsNPLab | The items of a long answer ran off the screen | The line was made for short ones |
| PvsNPLab | A list inside the list of items stopped the program | Nothing asked whether each item is a number |
| CollatzLab | Every range with a mean above its median was called skewed right; 6 to 15 is skewed left | A rule of thumb was written as a rule |
| CollatzLab | When several numbers share the most steps, only the first was marked and nothing said so | The search kept the first one |
| CollatzLab | New and then Cancel lost the results of an 11-second count | Cancel went back to the menu |
| FirstDigitLab | Honest numbers in small sets were called nonconformity: 9 of 10 sets of 110 numbers | Limits meant for large sets were used at any size |
| FirstDigitLab | The test was called valid for powers, Fibonacci numbers and factorials, which are no random sample | Only the expected counts were looked at |
| FirstDigitLab | A list with a word or a list in it stopped the program | Nothing asked whether each item is a number |
| RiemannLab | A wide window high up the line had fewer points than zeros, so the curve did not cross 0 where the zeros are marked | The number of points was fixed |
| RiemannLab | The page said that no zero was missed when a missed pair was still possible | The limit was 1.5; it must be 0.99 |
| RiemannLab | A window from 10 to 11 was refused with a sentence that allows it | The test and the sentence did not agree |
| RiemannLab | About said that energy levels of nuclei look the same as the zeros; their gaps follow a related curve | The sentence was shortened |
| RiemannLab | New and then Cancel lost the zeros found in a long search | Cancel went back to the menu |
| PiDigitsLab | Compare All Six said that the poor generator "fails pairs" under a p-value of 1.000 | A fixed sentence, written for 1,000 digits, was shown for any number |
| PiDigitsLab | Compare All Six showed p-values that rest on too few digits (poker at 1,000 digits, pairs at 100) with no warning | The warning was on the Test view of the single tests only |
| PiDigitsLab | A list typed in a number field stopped the program | The form did not say that only a number is allowed |
| LogicLab | An argument was called valid "only because the premises contradict each other", also when its conclusion follows without that | The sentence looked only at whether the premises can all be true |
| LogicLab | With Import on, the Venn picture did not show the members that make Darapti valid | Import was used in the check and not in the drawing |
| LogicLab | The message for a misplaced operator named signs that cannot stand before it | The list of signs that may come next was used for the sign before |

Faults that were smaller, and the changes to screens, are in the notes file of each Lab ("New in version").

## A worked example by hand

PiDigitsLab, Digit Frequency, 1,000 decimals of pi. The digits 0 to 9 come up 93, 116, 103, 102, 93, 97, 94, 95, 101 and 106 times, and 100 of each are expected. The squares of the differences are 49, 256, 9, 4, 49, 9, 36, 25, 1 and 36; they add up to 474, and 474 / 100 = 4.74. With 10 - 1 = 9 degrees of freedom the probability of 4.74 or more is 0.8564 (R: `pchisq(4.74, 9, lower.tail = FALSE)`). The screen says chi-square 4.74, df 9, p = 0.8564.

LogicLab, Venn: Syllogisms. Of the 256 syllogisms the program finds 15 valid with Import off and 24 with it on, and they are the 15 and 24 of the textbooks, form by form.

## Where a web page says something else

The web pages were not changed in this round.

| Page | What it says | What the program says now |
|---|---|---|
| `LogicLab_Claude_web.html` (the argument checker) | "valid only because they contradict each other", also when the conclusion follows anyway | Any conclusion follows from premises that contradict each other |
| `FirstDigitLab_Claude_web.html` (the results panel) | Nigrini's words for the MAD at any number of values; the test is called valid for powers, Fibonacci numbers and factorials | The words stand only beside 1,000 numbers or more; numbers made by a rule are no random sample |
| `RiemannLab_Claude_web.html` (Background) | Physicists see the same pattern in the energy levels of heavy nuclei | Energy levels also keep apart; their gaps follow a related curve |

## The files

- `fix_NAME.py`: the changes to one Lab, as exact, counted replacements on its file at `e6c783d`; `fixkit.py` holds what they share. `python3 verify/round109/fix_LogicLab.py` writes `math-theory-claude/LogicLab_Claude.txt` again.
- `calculator_check.md`: the steps for the Virtual Calculator.
- `run_all_output.txt`: the output of `python3 verify/standard/run_all.py` for every program tested so far: 64 tests, 5072 checks passed, 0 failed.
- In `../round105/test/ppl.py` and `ppl2.py` (the runner) a text field of a form now takes text; it refused everything but numbers.

## What else was run

- A student who tries keys, taps, menu items and typed values at random (`python3 verify/round105/test/ppl2.py FILE 5 40`, 700 to 2,400 events a Lab): every routine was reached and nothing stopped, but for the list D1 of the Statistics app, which the runner does not have.
- R: the chi-square tests of the digits, the pairs and the poker hands of 1,000 decimals of pi give the p-values on the screens.

## What was not done

- No reviewer who had not seen the changes scored these seven; the person who mended them read them again.
- The three tools that need the PC (`harness.py`, `ppl_gate_v1e.py`, `monkey.py`) were not run.
- Times are worked out from the number of statements at 0.17 ms each, and text widths from a table of letter widths. Both are estimates.
- `tools/fleet_names_v2.py`: no routine or exported name shared between two files, none that matches a built-in one. `case_scan_v3.py`, `lint_ppl.py`, `ppl_check_v5.py`, `screen_text_v1.py` and `msgbox_fit_v1.py` give no new complaint that is real.
