# Round 86 (14 December 2026, evening): CentralLimit beta ver04, starter pack v40 and the Prime Loader v3g

Round 85's random runs found, after beta ver03 had been sent to Roger, that a very small or very large number typed into a population's form stops CentralLimit: an exponential mean of 1E-300 made the dashboard ask `STRING` for 300 decimals ("Invalid input" on the Prime, which takes at most 12), and a mean of 1E300 has a square beyond the calculator's range. Beta ver02 does the same. The app had never had the limits that round 10 gave every other program on 5 November 2026 (Roger: "cap everything at reasonable values"), because the PC harness could not run an app then.

So beta ver04:

- gives the five population forms round 10's limits, each in its help line and in a refusal that names the field: a center (Lowest, Highest, μ, Hump 1, Hump 2) from −10,000 to 10,000; σ and the exponential mean from 0.01 to 1,000; Highest at least 0.01 larger than Lowest; p from 0.001 to 0.999;
- refuses the student's own data in D1, with a sentence that says what to do, when the app cannot draw them: a number outside −100,000 to 100,000, or numbers that are not all the same with an SD under 0.001;
- makes room for long numbers in the three places that a sweep at the ends of the new ranges found: the dashboard's axis labels, the box that a held bar opens, and the square-root law page's y-axis.

With the book's own populations every page, box and STARTVIEW call is beta ver03's. `docs/changes/CentralLimit_beta_ver04_CHANGES.md` has the changes line by line, the verification and the device checklist.

Roger also wrote, at 16:25: "And we need a very simple way to load this app, students won't do anything too hard". The simplest way is the app's folder, not the paste: on the Virtual Calculator, the Prime Loader's one button puts the app in place (this round's tour started it from the pack's files at once, with nothing to Check); on a G1 or a G2, the Prime Loader's way 2 already tells the student to drag the folder `CentralLimit_beta_verNN.hpappdir` onto the calculator's name in the Connectivity Kit. hp-prime-kit's notes, measured on its own G2, call a drag from the file manager onto the calculator in the Kit "the way" for a file, and give the same drag for an app's folder. Nobody has tried CentralLimit's folder that way on a real calculator, so Roger was asked to try it once on his G2; the README now gives that way first and the steps by hand after it, and the app's header does the same.

## The files

| File | What it is |
|---|---|
| `make_centrallimit_ver04.py` | builds beta ver04 from beta ver03 by 17 exact, counted replacements |
| `../verify_CentralLimit_beta_ver04.py`, `../verify_CentralLimit_beta_ver04_output.txt` | the program's verify script and its output: 32 PASS, 0 FAIL |
| `clt_sweep.py`, `clt_sweep_output.txt`, `clt_sweep_output.json` | the sweep: 51 populations at the ends of the ranges, typed and in D1, each screen read with the glyph widths measured on the Virtual Calculator, beta ver04 beside beta ver03 |
| `gate_CentralLimit_beta_ver04.txt` | the gate: PASS |
| `mk/` | the monkey's reports (300 runs, all OK; 200 with odd lists, all OK) and the directed runs (60 on each plot, all OK), one JSON line a run |
| `checked/CentralLimit_beta_ver04_checked.zip`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the app's program as the Virtual Calculator wrote it back after one Check, collected before anything was run |
| `pack_v40_pass1_output.txt`, `pack_v40_pass2_output.txt`, `pack_compare.py`, `pack_compare_output.txt` | starter pack v40, in two passes (in the second, all 64 programs and the bonus are "checked"), and v40 beside v39: the app's three files and the instructions changed, and the other 65 files are v39's, byte for byte |
| `make_v3g.py`, `build_loader_v3g_output.txt`, `../../prime-loader/tests/test_loader_v3g_output.txt` | the Prime Loader v3g, v3f's page built from pack v40, and its test: 190 PASS, 0 FAIL |
| `current_check_output.txt`, `pages_a11y_output.txt` | the pack, the pages and the programs agree (0 failed); the two pages against WCAG 2.1 AA (32 PASS, 0 FAIL) |
| `vc/` | the captures of the Check and of the tour on the Virtual Calculator, and `vc_record.txt`, which says what each one shows |
| `make_docs_r86.py` | the documents: Lessons Learned v7zzzt, the READMEs, CLAUDE.md |

## What was found while making it

- **The first build of beta ver04 took {1E-300, 2E-300, 3E-300} in D1 for "all the same".** The SD of those numbers comes out as 0, because their squares are below the smallest number that the calculator holds, and the dashboard then asked `STRING` for 301 decimals, as beta ver03 did. The verify script's H5 found it in the harness, before the build was Checked on the Virtual Calculator. The test of "all the same" now reads the smallest and the largest number, and the build was Checked again.
- **The overlap tool's estimate and the measured widths disagree.** `tools/text_overlap_v1.py` reckons 6.5 pixels a character, and on beta ver03 it flagged lines of ordinary screens, such as "SD of x̄'s = ... (standard error)", that GlyphProbe's measured widths fit with room to spare; the sweep therefore reads every screen with the measured widths (`../round11/glyph_widths_vc.json`). It also tells the box of a bar's numbers from a bar of the histogram 40 pixels high by the box's place, 13 pixels below a panel's top.
- **Two pieces of the layout that this round leaves alone**: the law page's "100" and "n" share 2 or 3 pixels of their ink boxes in the sweep's measure (they stand apart on the Virtual Calculator's screen, `vc/t13_law_corner.png`); and the OK of a form, tapped and held for 0.35 s by the tour's driver, opened the dashboard's menu at once, because the finger was still on the place of the Menu button when the dashboard began (`vc/t08_dashboard_corner.png`). Both are beta ver03's.

## For the book's next draft

The book's Chapter 4 (Claude_11) names `CentralLimit_beta_ver02`; the next draft names `CentralLimit_beta_ver04`, and its table "What the programs accept" gains CentralLimit's ranges. The menu's items keep their names and their numbers.
