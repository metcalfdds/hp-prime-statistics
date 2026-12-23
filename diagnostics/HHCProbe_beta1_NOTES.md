# HHCProbe beta1, RedProbe beta1 and TableProbe beta1: notes

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

*22 December 2026. Three test programs, not teaching programs. They ask the calculator questions that came out of the review of the HHC 2026 drive (`D:\HP-Prime\HHC_2026_Review_2026-12-22\HHC_2026_Review_2026-12-22_v1.md`, section 2.4). Each is run once on the Virtual Calculator and then deleted. All three files are pure ASCII with CRLF line endings.*

## Why

The review found several claims, in forum posts and in other people's programs, about what the Prime does. Our PC harness cannot settle any of them, because inside the harness `BINOMIAL`, `STUDENT_CDF` and the other statistics commands are SciPy's own functions, not HP's. Only the calculator can answer. Three of the answers decide changes to our programs:

- If `BINOMIAL` stops with "Numerical overflow" for a large n, then EpiStats, CICatcher and RankLab need a limit on n (Roger, 22 Dec 2026: "for ALL of our programs, you may put caps on largest and smallest values").
- If `STUDENT_CDF` is slow or stalls for a huge t, the 14 programs that call it need a guard.
- If `LOCAL red` or `LOCAL table` is refused, those names go into `HP_Prime_Builtin_Names.txt`, which our checking tools read.

## How to run them

1. Put the three files into the Virtual Calculator: paste each through the Connectivity Kit, as for any program. Their names on the calculator are HHCProbe, RedProbe and TableProbe.
2. **RedProbe and TableProbe: Check them first.** In the Program Catalog, open each one and tap Check.
   - "Syntax Error" means the calculator will not accept that word as the name of a variable. Write down which one. Nothing more is needed for that program.
   - "No errors in the program" means the name is allowed. Then run it from Home. It should return `"LOCAL red: 5"` (or `"LOCAL table: 5"`). Anything else, or an error, means the calculator read the word as its own command.
   - The two names are in separate programs because a refused name stops the Check of the whole program, which would hide the answer about the other name.
3. **HHCProbe: Check it, then run it from Home** (type HHCProbe, no parentheses). It takes a few seconds, perhaps longer at the end.
   - While it works, the screen names the test that is running. **If one line stays on the screen for more than a minute, press On.** That is the `STUDENT_CDF` stall the review warned about. Write down the test number on the screen. Every answer before it is already saved in `HQ_VALS`.
   - Then four pages of answers appear. Any key or a tap turns the page. Please take a screen capture of each page.
   - Then two message boxes. The first says what the second is for. **The second box holds 200 characters in five lines.** Each group of dots ends with a number, and that number is how many characters the box has shown up to that point, spaces included. Write down the last number you can see. HP wrote in 2014 that a box shows at most 127 characters; our DescribeLab test showed about 165.
   - In Home afterwards, `HQ_VALS` holds all 32 answers as text, and `HQ_MS` holds the time each took in milliseconds (thousandths of a second). An answer longer than 26 characters is cut short on the screen, so read `VERSION` (answer 11) from `HQ_VALS(11)` in Home.

## What each answer tells us

The "expected" column gives the exact value from SciPy (Python's statistics library) where there is one. "error" means the calculator refused the command, which `IFERR` (PPL's "if this fails, do this instead") caught.

| # | Question | Expected | What the answer tells us |
|---|---|---|---|
| 1 | `BINOMIAL(1000,0.5,500)` | 0.0252250181784 | A control: the number of combinations (`COMB`) is about 10^299, well inside the Prime's range. |
| 2 | `BINOMIAL(1600,0.5,800)` | 0.0199439975272 | `COMB(1600,800)` is about 10^480, just inside the Prime's largest number, 9.99999999999E499. |
| 3 | `BINOMIAL(1700,0.5,850)` | 0.0193486974604 | `COMB(1700,850)` is about 10^510, past the largest number. "error" here and a number at 2 means BINOMIAL works out the number of combinations directly, so its limit is near n = 1,660. |
| 4 | `BINOMIAL(1900,0.37,712)` | 0.0172556587635 | The forum's example (2025). The forum says "Numerical overflow". |
| 5 | `BINOMIAL_CDF(1900,0.37,712)` | 0.674739311415 | Whether the cumulative version (the chance of 712 or fewer) has the same limit. (EpiStats takes counts up to 100,000. An earlier draft of this note said 9,999,999, which came from an old change note.) |
| 6 | `BINOMIAL_CDF(100000,0.5,50000)` | 0.501261563107 | The same, at n = 100,000. |
| 7 | `BINOMIAL_CDF(9999999,0.001,10000)` | 0.502663572938 | The same, at n = 9,999,999. Its time matters too. |
| 8 | `COMB(1700,850)` | about 1.09E510 | A control for 3: does `COMB` itself stop with an error, or give infinity? Our Lessons Learned says an overflowing power gives infinity with no error. |
| 9 | `EXPR` of 2π/3 with no `*` | 2.09439510239, or "error" | The forum says this fails from firmware 2.4 on. |
| 10 | `EXPR` of 2*π/3 | 2.09439510239 | The control for 9. |
| 11 | `VERSION` | text | The firmware and hardware version as text. Mark Power (HPCC 2020) says it includes "Hardware Version: A", "D" or "Emu". |
| 12 | `VERSION(1)` | ? | Unknown. |
| 13 | `VERSION(2)` | "Emu" | A CHIP-8 program in our library tests `version(2) == "Emu"` to tell the emulator from a calculator. If it works, GaltonBoard could use it to set its speed. |
| 14 | `TYPE(1/3,1)` | 0.2, or "error" | The 2.4 release notes say this gives 0.1 for an ordinary decimal and 0.2 for an exact fraction. |
| 15 | `STRING(1/3,2,4)` | "0.3333" | Whether an exact fraction prints like a decimal in our fixed-decimal form. |
| 16 | `INSTRING("abcabc","b",3)` | 5, or "error" | The new third argument (where to start the search) from firmware 2.4.2. We do not plan to use it; this only records it. |
| 17 | `INSTRING("abcabc","b",1,2)` | 5, or "error" | The new fourth argument (which occurrence to find). |
| 18 | `LEFT("abcdef",-2)` | "abcdef", or "error" | The release notes say a negative length now gives the whole string. |
| 19 | `RANDSEED(0.3)`, then `RANDOM` | a number | A forum post (2025) says every seed below 1 gives the same random numbers. |
| 20 | `RANDSEED(0.7)`, then `RANDOM` | a number | If 19 and 20 are the same number, that is true. Our programs use whole-number seeds of 1 or more, so either answer is safe for them. |
| 21 | `RANDSEED(1)`, then `RANDOM` | 0.731362440213 | A control: this value was measured with RandProbe on the Virtual Calculator (Lessons Learned, the random-number entry). |
| 22 | `RANDSEED(0.3)` again, then `RANDOM` | the same as 19 | A control: the same seed must give the same number. |
| 23 | `BLIT_P` of a 320 × 240 picture, plain, 20 times | "done" and a time | The copy our programs use. Compare its time with 24. |
| 24 | The same with the colour-key argument | "done" and a time | The forum says the colour-key form became much slower in 2.4.2. "error" would mean this way of writing it is wrong; the probe uses 11 arguments, HP's full form. |
| 25 | `STUDENT_CDF(5,-50)` | 3.0238788133E−8 | A large t that our programs can meet. |
| 26 | `STUDENT_CDF(5,-1000)` | 9.49006556599E−15 | The kind of t a nearly exact regression fit gives ("t in the thousands", Namir Shammas's program). |
| 27 | `STUDENT_CDF(5,1000)` | 1 (0.99999999999999 in full) | The upper side of 26. |
| 28 | `STUDENT_CDF(5,-1000000)` | 9.49016724546E−30 | A very large t. |
| 29 | `STUDENT_CDF(1,-1000000)` | 3.18309886184E−7 | One degree of freedom, whose tail falls slowly. |
| 30 | `STUDENT_CDF(200,-1000000)` | 0 (far below 1E−499) | A tail too small for any calculator number. |
| 31 | `STUDENT_CDF(5,-1E100)` | 0 (9.49E−500, just below the Prime's smallest number, 1E−499) | An absurd t. |
| 32 | `STUDENT_CDF(1000000,-1000)` | 0 | A huge df and a huge t together. |

**What decides the changes to our programs:** for 25 to 32, a time of more than about a second, or a wrong value (more than a few digits away from the expected one), means the guard is needed: for |t| above 40, show p as "< 0.001" without calling `STUDENT_CDF`. For 3 to 7, any "error" or infinity means a limit on n. The limits would follow the fleet's own: StatDist already caps a binomial n at 1,000.

## What was checked before delivery

- **The gate** (`ppl_gate_v1e.py`): all three files PASS. The kit's linter found 0 errors, there were no hard errors, the full parse was OK, and `fleet_names_v2` found 0 collisions, 0 untagged names and 0 built-in matches. The checker's E9 notes on HHCProbe are intended: mode 1 of `STRING` prints the random numbers with all their digits.
- **`case_scan_v3.py --strict`:** nothing reported for any of the three files.
- **The PC harness** (`ppl_run_v3e.py` with `prime_facts_v1` applied):
  - RedProbe returned "LOCAL red: 5" and TableProbe "LOCAL table: 5". The harness does not know these words as commands, so this only shows that the programs run as written.
  - HHCProbe ran to the end and returned its summary line, on a copy with questions 8 to 18 replaced by small ones. The harness cannot model `COMB(1700,850)`, because the PC's numbers stop near 1.8E308. It also cannot model π inside `EXPR`, or the 2.4.2 forms of `VERSION`, `TYPE`, `INSTRING` and `LEFT`; it refuses each of those by design. The harness's answers for 1 to 7 and 25 to 32 are SciPy's, the expected values above. Its answers for 19 to 22 are Python's random numbers, not HP's.
- **The screens:** every line was measured with the glyph widths measured on the Virtual Calculator (`verify/round11/glyph_widths_vc.json`). The widest is 256 pixels of the screen's 320. The second message box was set by `msgbox_fit_v1.py`: it fills exactly five lines, 192 to 204 pixels each, of the 225 the box allows.

## Results: Virtual Calculator 2.4.2, revision 15751, 22 December 2026, 20:01 to 20:04

All three programs passed Check ("No errors in the program") and ran to the end. Claude ran them on Roger's PC. The answers below are the calculator's own text, copied from `HQ_VALS` in Home. The captures are `HHCProbe_beta1_vc_page1.jpg` to `_page4.jpg`, `HHCProbe_beta1_vc_box200.jpg`, `RedProbe_beta1_vc.jpg` and `TableProbe_beta1_vc.jpg`. None of this has been run on a G1 or a G2.

- **`red` and `table` are allowed as variable names.** The programs returned "LOCAL red: 5" and "LOCAL table: 5". They do not need to go into `HP_Prime_Builtin_Names.txt`. The other names in Xprime's list were not tried.
- **`BINOMIAL` does not overflow.** `BINOMIAL(1900,0.37,712)` = 0.0172556587626, and the exact value is 0.0172556587635. The forum's fault of October 2025 is not there in this firmware.
- **`COMB` gives a wrong number with no error when the true value is too large.** `COMB(1700,850)` = 9.99999999999E499; the true value is about 1.09E510.
- **`STUDENT_CDF` does not stall.** All eight answers were right, and each took less than 1 ms. No guard is needed.
- **`EXPR` of 2π/3 without a `*` is an error;** with the `*` it is 2.09439510239.
- **`VERSION(2)` = "Emu" and `VERSION(1)` = 15751.** CipherLab2 already uses `VERSION(2)`; its header says that a G1 gives A, B or C and a G2 gives D. `VERSION` gives a long text with the software version, the hardware version, a serial number and the build date.
- **`TYPE(1/3,1)` = 0.2,** the value for an exact fraction, inside `EXPR`. `STRING(1/3,2,4)` = "0.3333", so it prints as a decimal does.
- **`INSTRING` takes the new third and fourth arguments** (5 and 5), and `LEFT("abcdef",-2)` = "abcdef".
- **`RANDSEED` treats 0.3 and 0.7 as the same seed:** `RANDOM` gave 0.430520770198 after each. `RANDSEED(1)` gave 0.731362440213, as RandProbe found.
- **`BLIT_P`, 20 whole-screen copies:** 1 ms plain and 4 ms with the colour key. These times are too short to give a good ratio, and a PC's times do not carry over to a G1 or a G2.
- **`MSGBOX` showed all 200 characters** in five lines. The 127-character limit of 2014 is not there now; the limit of five lines is the one to keep.

### Found on the way: `BINOMIAL_CDF` is wrong, with no error, when n is very large

Eighteen more values were asked for in Home. Each was compared with a sum worked out in 40-digit arithmetic (Python's mpmath), and SciPy agrees with that sum every time. With p = 0.5 and k at or next to n/2:

| n | Calculator | Exact | Calculator minus exact |
|---|---|---|---|
| 100,000 | 0.50126156948 | 0.501261563107 | 0.000000006 |
| 200,000 | 0.500892048023 | 0.500892060943 | −0.00000001 |
| 500,000 | 0.500564106265 | 0.500564189301 | −0.00000008 |
| 1,000,000 | 0.500388553668 | 0.500398942181 | −0.00001 |
| 2,000,000 | 0.499981609382 | 0.500282094757 | −0.0003 |
| 3,000,000 | 0.498897896871 | 0.500230329414 | −0.0013 |
| 5,000,000 | 0.494222839012 | 0.500178412403 | −0.0060 |
| 9,999,999 | 0.473181293467 | 0.500252313246 | −0.0271 |

The error is smaller when p is farther from 0.5: at n = 9,999,999 it is −0.0005 for p = 0.1 (k = 1,000,000) and 0.0000007 for p = 0.001 (k = 10,000). `BINOMIAL` itself stayed right to about six digits at n = 9,999,998. **A program that calls `BINOMIAL_CDF` should keep n at 200,000 or less.** (A post in a forum thread of 2015 already said that the results are inaccurate for n above about 10,000,000; see item 35 of the review's `Detail_forum_v1.md`.)

### What this means for our programs

No program needs to change for what was measured here. Of the eight that call `BINOMIAL_CDF`, seven keep n at or below 200,000: EpiStats (each count at most 100,000, so a row or column total is at most 200,000), ErrorRate (10,000), RankLab (a list holds at most 10,000 values), OCLab's plans (2,000), CICatcher (100), CipherLab4 (10,000, the most that a list holds) and CipherLab5 (a few hundred, the words in one block of a square code). These limits were read in the code of the versions that were on GitHub after pull request 133 on 22 December 2026; the programs were not run again for this.

**StatDist goes above 200,000 and is still right.** Its binomial stops at n = 1,000. Its negative binomial (the number of failures before the r-th success) goes further: with r = 1,000 and p = 0.001, its search for the edges of the plot asks for `BINOMIAL_CDF` with n up to 1,105,839 (counted in the PC harness). The success chance in those calls is 0.001 or 0.999. The first version of this note named six programs and said that all of them stay at or below 200,000. That was wrong for StatDist, and it left out the two CipherLab programs.

So 12 more questions were pasted into Home on the same Virtual Calculator on 22 December 2026 at 20:21, with n from 250,000 to 1,105,839 and p equal to 0.001, 0.002, 0.996, 0.997, 0.998 or 0.999. The largest difference from the exact value was 0.000000022. StatDist shows six decimals, and all 12 answers are right when rounded to six decimals. The questions, the answers and the exact values are in `verify/hhcprobe/check_statdist_binomial_v1.py`.

### Where these facts were written down

Lessons Learned v7zzzx (sections 3, 5, 14 and 16), v7zzzy (StatDist), v7zzzz (two corrections) and `tools/prime_facts_v1.py` (facts 19 to 23), 22 December 2026.
