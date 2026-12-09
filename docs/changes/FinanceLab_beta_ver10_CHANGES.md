# FinanceLab beta ver10 (8 December 2026, round 70)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/FinanceLab_beta_ver10.txt`, and the zip with its checked file is now `verify/round72/checked/FinanceLab_beta_ver10_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 12, Section IV (business and finance), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. It is one of the six that went onto Roger's G1 on 8 December 2026 (`How_to_run_these_six.txt`), where he has begun running them; its device checklist below is still to be worked through. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Built from beta ver09 (round 67, e340ccf) by `verify/round70/make_financelab_ver10.py`: 26 exact replacements and two moves of a block of code, each matching once. Nothing that a page works out changed.

## Why

Roger ran beta ver09 on his G1 on the morning of 8 December 2026 and wrote at 09:52: "Ok I tried FinanceLab on our G1 and it runs acceptably fast enough--one small suggestion--for all the plots use soft key "Plot" for consistency...some use "Curve"". In beta ver09, four pages opened their plots from soft keys with other names: Bonds from Curve, Cash flows from NPV and Flows, Interest rates from Curve and Grow, and Break-even from Chart. Depreciation, Forecasting, Order size and Linear programming already used Plot, always as soft key 6.

## What changed

- **Every plot opens from soft key 6, Plot.** Bonds' Curve became Plot (line 2118). Break-even's Chart became Plot (line 6168). The line numbers are those of beta ver10.
- **Cash flows** (line 2873): NPV and Flows became one key, Plot, as soft key 6, which opens the NPV curve (`fyCfCurve`, line 3236). Soft key 5 is now blank. On the NPV curve, soft key 5 reads Flows and opens the flows drawn as arrows (line 3214, and line 3251). Back or Esc on the arrows goes back to the NPV curve, and Back or Esc there goes back to the cash-flow page.
- **Interest rates** (line 3861): Curve and Grow became one key, Plot, as soft key 6, which opens the plot of EFF% against P (`fyIcCurve`, line 4124). Soft key 5 is now blank. On that plot, soft key 5 reads Grow and opens 100 growing over a year (line 4093, and line 4137). Back or Esc on the growth goes back to the EFF% plot, which keeps the P that Left and Right chose there.
- **The second plot of a page is soft key 5 of its first plot**, as Stock already was on the order-size plot of beta ver06, so the two pages with two plots now work alike and like Order size.
- **Two blocks of code moved, unchanged.** Because the second plots are now called from the first plots, and the fleet's rule is that a routine is defined before its first call, the diagram of the flows (`fyCfAt`, `fyCfDgDraw`, `fyCfDiag`, from line 3024) now comes before the NPV curve (from line 3136), and the growth of 100 (`fyIcGrDraw`, `fyIcGrow`, from line 3948) before the EFF% curve. The verify script's check S9 found the first build of this change without the moves, and the Virtual Calculator had Checked and run that first build without a complaint (see Unresolved).
- **The words that named the old keys.** Bonds help 2/3 (line 2434), Cash flows help 1/3 (line 3282) and 3/3 (line 3302), Interest rates help 2/2 (lines 4170 and 4174), Break-even help 2/2 (line 6460), and the break-even menu's item 2, now "Plot: revenue and cost" (line 6478). Each help line was measured to fit its 296 pixels before it was written, and the Virtual Calculator showed each one whole.
- **The label** (beta ver10), the header's "beta ver10" paragraph, the firmware paragraph (beta ver09 ran on Roger's G1; this version has not), and the opening page.

**For the book (Section IV):** on the cash-flow page, the soft keys NPV and Flows are now Plot (soft key 6) and, on the NPV plot, Flows (soft key 5); on the interest-rate page, Curve and Grow are now Plot (soft key 6) and, on the EFF% plot, Grow (soft key 5); Bonds' Curve and Break-even's Chart are now Plot; and the break-even menu's item 2 reads "Plot: revenue and cost". No menu item moved.

## Verification

- **`verify/verify_FinanceLab_beta_ver10.py`**: 189 checks, 0 failed. It is beta ver09's script, written by `verify/round70/make_verify_ver10.py`: the names changed, the keys of the cash-flow and interest-rate tours (NC12, NC13, NI6 and NI7: Plot, then Flows or Grow), the break-even menu's item and the soft keys' labels (D9), R3 (the build of this round read back), and a new part P, put in before part D so that part D's layout checks read its screens too:
  - P1, the source: each of the eight pages with a plot has Plot as soft key 6 and nowhere else, soft key 6 opens the plot, the plot's soft key 6 is Back, no soft key reads Curve, Chart or NPV, and soft key 5 of Cash flows and of Interest rates does nothing;
  - P2, through the keys: on each of the eight pages, Plot opens the page's plot and Back goes back;
  - P3, Cash flows: soft key 5 opens nothing; Plot, Flows, Back (to the NPV plot, where Left still moves I%), Flows again, Esc, Back;
  - P4, Interest rates: soft key 5 opens nothing; Plot, Grow, Right (P 12), Esc (the EFF% plot shows P 12), Right (P 52), Grow (52), Back, Back; and the curve set again after Grow is the one a fresh start draws;
  - P5, the break-even menu's item and the help pages' words, and no help line left that says Curve, Chart, NPV, Flows or Grow draws from the page.
- **The gate**: PASS, with the same 14 problems of `lint_ppl` that beta ver09 has (`verify/round70/gate_FinanceLab_beta_ver10.txt`). `case_scan_v3 --strict`, `fleet_names_v2` over `programs/` and `candidates/`, and `screen_text_v1` find nothing.
- **The monkey test**: 1,000 runs of 120 events, 1,000 OK (`verify/round70/monkey_FinanceLab_beta_ver10.txt`). And 300 runs started on the two new places by `tools/monkey_directed_v1.py`, then handed to the monkey: 150 on the flows' arrows reached from the NPV plot (FinanceLab's item 3, Plot, Flows), 150 OK, the arrows on the screen in all 150, and 150 on the growth of 100 reached from the EFF% plot (item 5, Plot, Grow), 150 OK, the growth on the screen in all 150 (`verify/round70/monkey_directed_ver10.txt`).
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") at 12:24 Central, the checked file collected before anything ran (`candidates/FinanceLab_beta_ver10_checked.zip`), then toured (`verify/round70/vc_record_FinanceLab_ver10.txt`, 27 captures in `verify/round70/vc_financelab_ver10/`). Each of the four pages showed Plot as soft key 6 and opened its plot from it; soft key 5 of Cash flows and of Interest rates changed nothing; Flows and Grow opened from the first plots, and Back and Esc went back to them; the help pages and the break-even menu showed the new words whole.

## Device checklist (for Roger, on a G1 or a G2)

1. Delete FinanceLab_beta_ver09 from the Program Catalog first, then load FinanceLab_beta_ver10. If Shift, then 1 opens its Check screen, tap Check once.
2. Bonds, Cash flows, Interest rates and Break-even: soft key 6 reads Plot, and it opens the page's plot.
3. Cash flows: on the NPV plot, tap Flows (soft key 5), then Back: the NPV plot comes back. Esc on the NPV plot goes back to the list of flows.
4. Interest rates: on the EFF% plot, tap Grow (soft key 5), press Right once, then Esc: the EFF% plot shows P = 12. Back goes back to the rate page.
5. Break-even: Enter opens the menu, whose item 2 reads "Plot: revenue and cost".

## Unresolved

- **Not yet run on a G1 or a G2.** Beta ver09 has, on Roger's G1, and he found it fast enough; this version changes only the soft keys and the order of two blocks of code.
- **A call to a routine defined later in the file.** The first build of this change called `fyCfDiag` and `fyIcGrow` from routines above them. The Virtual Calculator Checked it with "No errors in the program" and ran both calls. The fleet's rule (define a routine before its first call) was kept anyway, because one run on the Virtual Calculator does not show that a G1 or a G2 does the same, and no probe has looked at it.
