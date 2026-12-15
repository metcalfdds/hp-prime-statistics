# CentralLimit_beta_ver04: changes (14 December 2026, evening)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 and Claude Opus 5.5 (Anthropic) in December 2026.*

Round 86. The 300 random runs of beta ver03's verify script, which finished after beta ver03 had been sent to Roger, found that a very small or very large number typed into a population's form stops the app (`docs/changes/CentralLimit_beta_ver03_CHANGES.md`, "Found by the random-use test"):

- an exponential mean of 1E-300 made the dashboard ask `STRING` for 300 decimals, which the Prime refuses with "Invalid input" (it takes at most 12);
- a mean of 1E300 has a square beyond the calculator's range.

Beta ver02, the version on `main`, does the same. The app never had the limits that round 10 gave every other program on 5 November 2026 (Roger: "cap everything at reasonable values"), because the PC harness could not run an app then. Beta ver04 gives it those limits, refuses a list D1 that it cannot draw, and makes room for long numbers in three places that a sweep at the ends of the new ranges found.

The file is `programs/CentralLimit_beta_ver04.txt`, built from beta ver03 by `verify/round86/make_centrallimit_ver04.py`. Every change is an exact replacement that the script counts, 17 in all.

## What changed (line numbers are beta ver04's)

1. **Limits on what a student types into the five population forms** (`cltChoosePop`, lines 1961 to 2014). Each form's help line now gives its field's range, and a number outside it is refused with a sentence that names the field and gives the range again; the population does not change. A form that breaks several rules gets the sentence of the first rule broken.

   | Form | Field | Range | The sentence when it is broken |
   |---|---|---|---|
   | Uniform | Lowest, Highest | −10,000 to 10,000 each | "Lowest (or Highest) must be from -10,000 to 10,000, so the population did not change." |
   | Uniform | Highest | at least 0.01 larger than Lowest | "Highest must be at least 0.01 larger than lowest, so the population did not change." |
   | Normal | Mean μ | −10,000 to 10,000 | "μ must be from -10,000 to 10,000, so the population did not change." |
   | Normal | SD σ | 0.01 to 1,000 | "σ must be from 0.01 to 1,000, so the population did not change." |
   | Exponential | Mean | 0.01 to 1,000 | "The mean must be from 0.01 to 1,000, so the population did not change." |
   | Geometric | p | 0.001 to 0.999 | "p must be from 0.001 to 0.999, so the population did not change." |
   | Bimodal | Hump 1, Hump 2 | −10,000 to 10,000 each | "Hump 1 (or Hump 2) must be from -10,000 to 10,000, so the population did not change." |

   The size N stays 20 to 3,000 and the number of samples 10 to 2,000, as before. The bimodal form's help lines now say "Center of hump 1 (SD 1), -10,000 to 10,000" and "Center of hump 2 (SD 1), -10,000 to 10,000", where they said "Center of the left hump (each hump has SD 1)" and "Center of the right hump", so that each names the field by the number on its label and gives its range.
2. **The student's own data in D1 are refused when the app cannot draw them** (`cltDataMsg`, a new routine, lines 1107 to 1144; called by `cltRecover`, line 1176, and by the shape menu's "My own data, already in D1", lines 1941 to 1950). Two rules, each with its own sentence, which also says what to do:
   - every number from −100,000 to 100,000: "D1 holds a number outside the range -100,000 to 100,000, which the app cannot draw. Divide every number in D1 by 1,000 (a larger unit), and try again." The app's own populations stay well inside this range (a normal one with μ = 10,000 and σ = 1,000 reaches about 15,000), so the app takes them back when it is reopened; beyond 100,000 the square-root law page's table has no room for σ. The test comes before any number is squared.
   - numbers that are not all the same need an SD of at least 0.001: "The numbers in D1 are too close together for the app to draw: their SD is under 0.001. Multiply every number in D1 by 1,000 (a smaller unit), and try again." Whether the numbers are all the same is read from the smallest and the largest of them, because the SD of numbers near 1E-300 comes out as 0 (their squares are below the smallest number that the calculator holds); the first build of beta ver04 took {1E-300, 2E-300, 3E-300} for "all the same" and stopped as beta ver03 did.

   After a refusal there is no population: the dashboard says "No population yet", and every action that needs one asks again, so the box comes back until D1 changes or a population is chosen from the menu. When the refusal comes from the shape menu while a population was on show, its sample means go with it (D2 is emptied), as `cltRecover` already did when D1 changed.
3. **The dashboard's axis leaves out a label that would touch the one before it** (`cltDash`, lines 1722 to 1734). At μ = −10,000 and σ = 0.01, beta ver03 wrote "−10,000.002" over "−10,000.001". The label's width is reckoned at 6 pixels a character, which is at least the width of every character it uses; its tick stays.
4. **The box that a held bar opens is as wide as its first line needs, and stays on the screen** (`cltTipDraw`, lines 1470 to 1479). It is 150 pixels wide, as before, unless its first line, such as "x̄ from −9,999.9995 to −9,999.9990", needs more; then it grows, and it moves left so that it ends inside the screen. With the book's populations every box is beta ver03's, to the pixel.
5. **The square-root law page moves its y-axis right when its top label needs the room** (`cltLaw`, lines 2214 to 2218). The labels stand right-aligned 3 pixels left of the axis; a label of six characters ("0.0030", or "10,000" for the bimodal population with humps at −10,000 and 10,000) reached the axis at x = 34. Now the axis stands at 34, as before, or further right when the widest label needs it.
6. **The header**: the title line says beta ver04 (line 3); the entry for this version (line 40); and the steps for installing the app (lines 312 to 330) now give the simplest way first: on the Virtual Calculator the Prime Loader page's one button, and on a G1 or a G2 a drag of the folder `CentralLimit_beta_ver04.hpappdir` onto the calculator's name in the Connectivity Kit, with no copy to make, nothing to paste and nothing to Check. The steps by hand follow, with the copy named `CentralLimit_beta_ver04`.

Nothing else changed: no formula, no other text on the screen, no key, no menu item and no place of any menu item. The line `Hwidth := cltMW;`, which the README names for the error that a copy of the wrong app gives, is line 2091.

## Verification

- **Its verify script**, `verify/verify_CentralLimit_beta_ver04.py`, with its output beside it:
  - B: the build script, run on beta ver03 from git, gives the file byte for byte.
  - T: no pragma line; the code lines that left and came are exactly the ones listed above; the header; no new "chance" or "share"; every help line of the six forms fits its form (at most 316 pixels at the glyph widths of font 3; the widest is 287); and each of the 11 new sentences takes five lines of its message box at most.
  - H: 27 forms filled in with numbers outside their ranges, each refused with the sentence of its rule and no population made; a refused form with a population on show, which stays as it was; the ends of every range taken (11 forms); Cancel on each form; seven lists in D1 that the app cannot draw, numbers up to 1E300 among them, refused when the dashboard starts; "My own data, already in D1" with 250,000 in D1, refused, with D2 emptied; five lists at the ends of what the app takes, every page drawn; the axis labels at μ = −10,000 and σ = 0.01, apart; the box that a held bar opens and the law page's axis with the book's five populations (beta ver03's, to the pixel) and at the ends of the ranges (inside the box and before the axis).
  - P: with each of the book's five populations, through n = 1, 4, 16 and 100, the law page, the menu's plot with Means and Back, one sample watched and one at once, every page, box and STARTVIEW call is beta ver03's; and so are `START()` and `Plot()`.
  - D: the sweep (`verify/round86/clt_sweep.py`), 51 populations at the ends of the ranges, typed and in D1, every screen read with the glyph widths that GlyphProbe measured on the Virtual Calculator.
  - M: 300 random runs, 200 with odd lists in D1 and D2, and two sets of directed runs that start on each plot of the menu.
  - K: the checked file holds the source and a compiled block.
  - The script ends 32 PASS, 0 FAIL. The sweep found nothing in beta ver04 but the law page's "100" beside its "n", which beta ver03 has with the same 49 populations, where beta ver03 had 73 other findings with 14 of the 51 populations (axis labels over one another, a bar's box too narrow for its first line, and a law page label across its axis). All 300 random runs, all 200 with odd lists, and all 60 directed runs on each of the two plots ended OK, and each directed run stood on its page.
- **The gate** (`verify/round86/gate_CentralLimit_beta_ver04.txt`): PASS. The kit linter: 0 errors; `ppl_check_v5`: no hard errors, and the same tally as beta ver03; `lint_ppl`: the same four notes as beta ver03, all about the app's exported name; the full parse stops at a `#RRGGBB:24h` color, the kit's limit, as it does for beta ver03; `fleet_names_v2`: 64 files, 0 collisions.
- **`tools/case_scan_v3.py --strict`**: the same two pairs as beta ver02 and beta ver03 (`cpOK` and `cpOk`, `exPv` and `expv`), each in two different routines; none of the new names makes another.
- **`tools/screen_text_v1.py`**: 0 places against the rules.
- **The HP Prime Virtual Calculator 2.4.2** (build 2026-09-09) in the cloud workspace, 14 December 2026 (`verify/round86/vc/`, whose `vc_record.txt` says what each capture shows):
  - Check of the app's program: "No errors in the program"; the checked file was collected before anything was run (`verify/round86/checked/`).
  - A tour of the app as starter pack v40 installs it: the opening page at once, with nothing to Check; the normal form's help lines; σ = 0.001 refused with its sentence in a box of two lines; μ = 10,000 and σ = 0.01, the ends of the ranges: every other axis label left out and none touching, the readouts on their lines, the two boxes of a bar's numbers inside the screen, and the law page; a uniform population from 0 to 0.01, whose law page moved its y-axis right for labels such as "0.0030"; 250,000 typed into D1, refused from the shape menu and again from the dashboard, each time in its box of five lines, whole; and, with an ordinary number back in D1, "Data in D1, N = 500" on the dashboard.

## Device checklist (for Roger)

1. Put the app on the G2 or the G1 in the simplest way: unzip `CentralLimit_beta_ver04_app.zip` (or take the folder from the Prime Loader's **Download the programs**), connect the calculator, open the Connectivity Kit, and drag the folder `CentralLimit_beta_ver04.hpappdir` onto the calculator's name. If an older copy of the app is on the calculator, delete it first: Apps, move the highlight to it, and tap Delete (if that key says Reset, the copy is the app in use, so open Function first and then come back to Apps).
2. Apps, move the highlight to CentralLimit_beta_ver04 with the arrow keys, and tap Start: the opening page, with nothing to Check.
3. View, CLT dashboard, Normal: type 0.001 for σ and tap OK: the box "σ must be from 0.01 to 1,000, so the population did not change."
4. View, CLT dashboard, Normal: μ = 10,000 and σ = 0.01: the dashboard, with every other axis label left out and no two labels touching. Enter, Change sample size n, n = 100; then tap the tallest bar of means: its box, inside the screen.
5. Enter, Square-root law: the labels of the y-axis end before the axis.
6. In the Numeric view, type 250000 over the first number of D1; then View, Choose population, "My own data, already in D1": the box "D1 holds a number outside the range -100,000 to 100,000, ...".

## Not resolved

- The drag of the app's folder onto the calculator in the Connectivity Kit, the simplest way to put the app on a G1 or a G2, has not been tried with CentralLimit on a real calculator; Roger was asked to try it once on the G2 (14 December 2026, 16:25 and after).
- On the Virtual Calculator, the OK of a population's form, tapped and held for 0.35 s by the driver, opened the dashboard's menu at once, because the finger was still on the screen at the place of the Menu button when the dashboard began (`vc/t08_dashboard_corner.png`). That part of the program is beta ver03's; whether a real finger on a G1 or a G2 does the same was not tried.
- The law page's "100", under the end of its x-axis, and its "n", beside that end, share 2 or 3 pixels of their ink boxes in the sweep's measure, with every population, in beta ver03 as in beta ver04; on the Virtual Calculator's screens they stand apart (`vc/t13_law_corner.png`). This round leaves that layout alone, because the book's screens of the law page show it.
- The book's next draft names the app `CentralLimit_beta_ver04` (Claude_11, Chapter 4, names `CentralLimit_beta_ver02`), and its table "What the programs accept" gains CentralLimit's ranges.
- Nothing of this version has run on a G1 or a G2 yet.
