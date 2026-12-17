# Round 90 (16 December 2026): our testing steps written for any AI assistant, and the short rules brought up to date

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

No program changed in this round.

On the evening of 16 December 2026 Roger wrote: "Well, i dont want others to sell what we did….information about the test programs need to go in the programming volume and on the website" (20:49), and then "And instructions in our Lessons Learned to deliver to another AI" (20:54). A few minutes later he asked: "Do our lessons learned have enough detailed info about PPL programming that another AI could use its right away to write programs that work?" (20:56).

The honest answer was "not yet", for three reasons. The Lessons Learned (v7zzzv) was 116,285 words, and more than half of it (62,888 words) was the record of what changed in each version, which comes before the rules. The short version written for other AIs, `docs/ppl-rules-for-any-assistant.md`, was version 4 of 17 November 2026, so a month of findings was missing from it, and it still advised writing a program as an app, which round 88 showed students cannot load simply. And neither file had ever been tried with an AI other than Claude.

So this round made:

- **Lessons Learned v7zzzw**, with **section 17**, the steps by which we test a program, written to be handed to any AI assistant: the setup, ten steps in order with the command for each, what a pass looks like, what each step cannot show, and a checklist; **rules 171 and 172**; and **a paragraph at the top** for an AI that opens the document at its first line, which points past the record of changes to the rules, to section 17 and to the short version.
- **`docs/ppl-rules-for-any-assistant.md` version 5**: the findings of v7zy to v7zzzw about writing PPL, the app advice corrected, a section 12 that follows our testing steps, and an example program, TBL2X2 version 3, that keeps every rule of the file. Version 4's example lacked the first line, the four Home settings and the commas that the file asked for, and its result page waited for a key only, which the monkey test reported as a page a student cannot leave with a tap.
- **The smallest verify script**, in `example/`: MeanDemo, a program of one routine, and the script that checks that routine against Python's own mean through the harness. Lessons Learned section 17 and the book's Volume IV point to it.
- **A check that runs every command of section 17, and of the short rules' section 12, exactly as printed**: `check_steps.py`, 34 checks, 0 failures.

The book's chapter on testing for Volume IV and the website's page on testing were written the same evening from the same facts. They are the author's drafts, kept with the book's files and not in this repository.

## The files

| File | What it is |
|---|---|
| `section17.md` | section 17 of Lessons Learned v7zzzw, as the build puts it in |
| `make_ll_v7zzzw.py` | builds `docs/lessons-learned_v7zzzw.md` from v7zzzv (git 97a2683) by exact replacements, each of which must match once: the version line, the paragraph at the top, the What-changed block, rules 171 and 172, and section 17. It reads the count of checks from `check_steps_output.txt` |
| `make_rules_v5.py` | builds version 5 of `docs/ppl-rules-for-any-assistant.md` from version 4 (git 97a2683) by exact replacements |
| `example13_v3.md`, `TBL2X2_v3.txt` | section 13 of the short rules, version 5, and its example program alone |
| `example/MeanDemo.txt`, `example/verify_MeanDemo.py`, `example/verify_MeanDemo_output.txt` | the smallest verify script, its program and its output (6 checks, 0 failures) |
| `check_steps.py`, `check_steps_output.txt` | every command of section 17 and of the short rules' section 12, run as printed on a fresh copy of `tools/` with hp-prime-kit zipped beside it, on a program of the main set (TestChooser beta ver02), on MeanDemo and on TBL2X2 version 3 read out of the rules file itself: the gate, the case scan, the fleet check, the screen-text check, the harness's smoke test and its script form, TBL2X2 in eight states with every number on its screen worked out again in Python (with the Prime's 12 digits for the fixed format), the example verify script, the widest lines measured with the glyph widths measured on the Virtual Calculator, the returned line and the refusals set as the calculator's boxes set them, and the monkey test (1,000 runs each on TBL2X2 and MeanDemo, 200 on TestChooser). 34 checks, 0 failures |

## What the checks found on the way

- **Codex's review of this round's pull request (#101) found that check H3 did less than it said.** Its line said that every number on TBL2X2's screen was Python's, but it compared only the counts, the chi-square with its p-value and the odds ratio. H3 now compares the Yates statistic with its p-value, both ends of the interval (in the Prime's scientific form above 10^12, which the table 100,000, 0, 0, 100,000 reaches) and the note shown when a cell is 0, and it shows that one digit changed in a copy of the screen is reported (Lessons Learned rule 48). The count of checks is still 34.
- **The example of the short rules' version 4 (TBL2X2 version 2) did not keep its own file's rules.** Version 3 has the first line, the four Home settings, commas in its big numbers, refusals that name the one rule broken and read alone, a line returned to the Program Catalog, helpers defined above the routine that calls them, and a result page held by the fleet's wait for a key or a tap. The first build of version 3 still held its result page with `GETKEY` only, and the monkey test found it: a tap on that page did nothing, so a run whose next event was a tap stalled.
- **On the Prime, `STRING(x, 2, 3)` of a number of 11 whole digits shows one decimal**, because fixed output keeps 12 significant digits (the harness models it): the odds ratio of the table 100,000, 0, 0, 100,000 shows as 40,000,400,001.0, and the upper end of its interval, above 10^12, in scientific form. The check models that; its first version expected three decimals and was wrong.
- **Thirteen older programs of the main set carry two names that differ only in case**, which `tools/case_scan_v3.py --strict` reports (TestChooser's file-level variable `tcHATCH` beside its routine `tcHatch`, for one). They were written before rule 58 (30 November 2026); such a pair passes Check and runs on the calculator, where only an exact match is refused (ChiTable's `csGRID` beside `csGrid` has run on a G1 and a G2). Section 17 says so, so that another AI reads the case scan's report on an older program rather than changing a program that works. A new program has no such pair.
- **`tools/text_overlap_v1.py`'s generic walk of TestChooser reports firm collisions and overruns on its help pages.** Its widths count font 1 about 40% wider than the calculator draws it (Lessons Learned §14 rules 21 and 163), and TestChooser's verify script measured those pages at the measured widths and found none. Section 17 says to measure a firm finding on a help page again at the measured widths before changing anything.

## Not yet tried

- **The real test**: give `docs/ppl-rules-for-any-assistant.md` and section 17 to another AI (ChatGPT, Codex, or a model in LM Studio), ask it for a small program, and run what comes back through the gate, the case scan, the harness, the monkey test and the Virtual Calculator. Until that is done, neither file has been tried with any assistant but Claude.
- **TBL2X2 version 3 on HP's Virtual Calculator, and on a G1 or a G2.** It passes every check on a PC; it has not been Checked or run on the calculator's firmware. Its device checklist, from the least risky step to the most: paste it into a new program in the Connectivity Kit; Check it ("No errors in the program"); run it from the Program Catalog with the highlight and Run; OK on the default table (χ² = 8.036, p = 0.0046, odds ratio 0.250); a tap on the result page, which should quit; run it again and Cancel the form; type 100001 into a and see the refusal; type 2.5 and see the other refusal; a row of zeros; the table 100,000, 0, 0, 100,000 and the look of its long numbers; Esc at each step.
- **MeanDemo on the calculator**, for the same reason: it is a demonstration of a verify script, and it has run only in the harness.
