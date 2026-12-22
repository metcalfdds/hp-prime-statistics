# Round 122 (22 December 2026): the four-point standard for CipherLab 1 to 5

The last programs of this repository that had not been held to the standard. **All five parts pass the four points of `../standard/README.md`, in simulation.** With them 90 of the 91 programs pass; DNAMixLR waits for a choice that is Roger's. `../standard/RESULTS.md` has the table of all programs.

**Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `calculator_check.md` has the steps. The simulation has stand-ins for the CAS and for `hpprime`; the MicroPython text inside each program ran in Python on the PC. So what the calculator's own CAS and MicroPython answer is still to be seen there.

| Program | What was wrong | Why it happened |
|---|---|---|
| Part 1 | Length gave 5 for the keyword A, whose length is 1, on the built-in message | The rule took the shortest length near the tallest bar, and one bar of twelve is always the tallest |
| Part 1 | Slide, Break and Enigma judged a message by the 5% line of chi-square, which the program's own page of caution says not to do | The line was drawn before that page was written |
| Part 1 | After Set, the letters lit on the Enigma were still those of the old setting | Set changed the rotors and left the tape |
| Part 2 | A new key that failed half-way left numbers of two keys in the CAS | The old key was not put back |
| Part 2 | A tiny p-value was shown as 0.000 | The number was rounded to three decimals |
| Part 2 | A form that refused e did not say which numbers are allowed | The largest e depends on the two primes, and the form was written once |
| Part 2 | After 400 keys the Runs chart could only be left | No key emptied it |
| Part 3 | A new time limit changed the words of the race already run | The page read the limit in force now, not the one that was used |
| Part 3 | Two lanes both said "p =" with different numbers | Each runner stops at the first prime of n that it meets |
| Part 3 | The Enter that closed a menu could stop the run that came next | Keys that were waiting were not emptied |
| Part 4 | A P-value under 0.05 was said to come up in 1 run of 20, on a page with two tests | The number is right for one test; with two it is about 1 in 11 |
| Part 4 | After two changes to a file, Check named only the last one | Tamper could be pressed again before Undo |
| Part 4 | 80 people were given a probability of 100.0% | The number was rounded to one decimal |
| Part 4 | The first round on a fast calculator says that the slope of the walk is not the theory's | Its notes are the same every time, and at 34 and 36 bits they are among the few that miss; the help says so now |
| Part 5 | A level at which the envelope did not fit was a dead end: five screens showed a message, and the level could not be lowered | The level was changed before the program asked whether the code fits, and only screens that need a code have the key for it |
| Part 5 | A run stopped after 3 amounts was reported as "20 codes at each of 21 amounts" | The number of the first amount stood for all |
| Part 5 | A stopped run and a full one together were reported with one number of codes | The same |
| Part 5 | One step along the path redrew all 2,401 squares or more | The picture was not kept |
| Part 5 | Python's answer about a damaged code ran under the touch keys | The sentence was made for a code that is read |
| Part 5 | "40 patchs" | The plural was made by adding an s |

What every part has now: a Help key on its pages, an opening page that says what to do first, the calculator's own touch keys (`DRAWMENU`), a wait that empties old keys and passes over keys and taps without a job, forms that say why they refuse and come back, long jobs that say so, and pages that are drawn again only when something changes. Each notes file begins with its own list.

## ChatGPT's 8 Labs and the 2 templates: tested and listed, not changed

`../standard/tests/test_ChatGPTLabs.py` (73 checks) works every number of the 8 Labs out again and gives each form its unusual entries; `test_Templates.py` (14 checks) does the same for the 2 templates. No number is wrong but one way of writing: CollatzLab_ChatGPT writes 999,995,001 as "10.000E8". None of the 8 has a help page, so none passes point 3; two refuse a number without naming the range. `../standard/RESULTS.md` lists what is open for each. They are another author's work and were not changed.

## Where a web page says something else

The web pages were not changed in this round.

| Page | What it says | What the program says now |
|---|---|---|
| `CipherLab1_Claude_web.html`, Keyword code | The length picked is the shortest within 0.006 of the tallest bar | The shortest whose bar reaches 0.0655, the value for English; for the keyword A that is 1, not 5 |
| `CipherLab1_Claude_web.html`, Slide | "At or under 37.65, the 5% line for 25 df: it fits English" | The number, and the lowest met so far; no line |

## The files

- `fix_CipherLabN.py` build the new versions from the ones of `2d0b68f` with counted replacements; `ck.py` and `cshare.py` hold what they share.
- `../standard/tests/test_CipherLab1.py` to `test_CipherLab5.py` are the saved tests: 52, 68, 47, 65 and 54 checks. Their numbers are worked out apart from the programs: hashlib, whole numbers of any length in Python, and an encoder and a reader for QR codes written again from the standard. `kit_cipher.py` holds the stand-ins.
- `check.R` works a few numbers out with R's own functions; all of them agree (`Rscript verify/round122/check.R`).
- In `../round105/test/ppl2.py` (the runner), `BLIT_P` of a part of a picture to the same place now copies what lies there.

## What was not done

- No reviewer who had not seen the changes scored these five.
- `harness.py`, `ppl_gate_v1e.py` and `monkey.py` need the PC and were not run. A walker that tries keys, taps, menus and typed values at random ran on all five: no stop and no text past an edge.
- No phone read a code from this version. The history and the sources in the notes were not opened again.
