# BetaDistLab beta ver02: the same math in ChatGPT's words (25 December 2026)

*From ChatGPT's entry of 24 December 2026 in the shared log, "BetaDistLab — Approved Screen and Help Wording, Volume IV Candidate, Round 140", which says that Roger approved it. Roger, 25 December 2026: "Well, ok we gotta do the BetaDistLab".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the wording was edited by ChatGPT (OpenAI); it was put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/BetaDistLab_beta_ver02.txt`. The zip with its checked file is now `verify/round143/checked/BetaDistLab_beta_ver02_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume IV and Sample 9. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

BetaDistLab is still a candidate for Volume IV (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What the program teaches, its method, its sources and its choices are in [the note of beta ver01](BetaDistLab_beta_ver01_CHANGES.md).

## What changed

- **The words.** The opening page, the pages, the three forms with their hints, the 17 refusals, the notes, the menus, the returned line and all 11 Help pages carry ChatGPT's wording: 258 texts. Four examples:

| Before | After |
|---|---|
| "The normal curve puts 184 of 10,000 people off the scale." | "The normal model puts 184 in 10,000 scores off the scale." |
| "Beta curve: a = 0.520, b = 0.520; it climbs at both ends." | "The beta curve (a = 0.520, b = 0.520) rises at both ends." |
| "Beta-binomial: p differs by student, as Beta(4.243, 2.284)." | "Beta-binomial lets p vary by student as Beta(4.243, 2.284)." |
| "BetaDistLab: at or below 700, normal 0.9493, beta 0.9477; see BD_VALS" | "BetaDistLab at or below 700, normal 0.9493, beta 0.9477. See BD_VALS" |

- **The opening page starts with a question,** "What fraction of GRE verbal scores would be 700 or less?", and tells the student which column to read.
- **The project's warning is on the opening page,** in red: "Teaching aid only. Not validated for clinical, forensic or legal use." Above it stands "These estimates come from models. Use published norms for individual scores. This lab is for practice only." The warning takes two lines, so the nine lines above it stand a little closer together, and the last line is 5 pixels lower.
- **Help 11 says that both versions were checked.** ChatGPT's entry asks for that page to follow the evidence. It now reads "In December 2026, versions 01 and 02 were checked against SciPy on a PC and run on the HP Prime Virtual Calculator. G1, G2 and iOS tests and hardware timing are pending."

**What did not change:** no calculation, number, limit, color, key or soft key, and no place on the screen but those of the opening page. `verify/betadistlab_ver02/only_words.py` takes every text and comment out of both versions and compares what is left: 1,554 lines of code in each, 1,544 the same, and 10 lines in which the same numbers stand in another order because the sentence names them in another order. None differs in any other way.

## Checks

- **`verify/verify_BetaDistLab_beta_ver02.py`**: 81 checks, 0 failed. It is beta ver01's script with the new texts and one new part, W: the program is what its build script makes of beta ver01 and the approved wording, every approved text is used, and nothing but words differs. Every number on every page is compared with SciPy again.
- **The four-point standard**, `verify/standard/tests/test_BetaDistLab.py`: 178 checks, 0 failed, in the second runner. The limits, the numbers and the tolerances are those of beta ver01; the texts that it looks for are the new ones.
- **The monkey test**: 1,000 runs of random keys, taps and entries, all OK.
- **The gate**: PASS. No name clashes with another program's.
- **The widest lines** (`verify/betadistlab_ver02/widest_lines.py`): with the longest numbers that the forms take, 594 texts on 109 screens, none over another and none off the screen. The widest line under a picture is 297 pixels of 310.
- **The Virtual Calculator**: Check says "No errors in the program". The checked file was collected before anything was run, and the tour was played with that file on a clean calculator, with no Check: 121 pictures of every page, every form, all 17 refusals and all 11 Help pages (`verify/betadistlab_ver02/calculator_check.md`).

**Not run:** a G1, a G2, an iPhone or an iPad.

## What to look at first on a calculator

1. If beta ver01 is on the calculator, take it off first, because the two versions share the names of their routines.
2. The opening page: the question at the top, and the red warning near the bottom.
3. The main page: 0.9493 and 0.9477. Left and Right move the cutoff by 10; Up and Down by 50.
4. **CDF**: a box says "Calculating both CDFs...". **Time it on a G1** (about 4 seconds expected).
5. Menu, Percentiles: **time it on a G1** (3 to 15 seconds expected). The red stars.
6. Set, with a number that is out of range: a sentence says what the lab accepts, and nothing changes.
7. Help, all 11 pages. Quit, and `BD_VALS` in Home.

## Files

`candidates/` holds beta ver02 only. Beta ver01 and its checked file have moved, unchanged, to `verify/round140/`, and its scripts look for it there. The records of this version are in `verify/betadistlab_ver02/`.
