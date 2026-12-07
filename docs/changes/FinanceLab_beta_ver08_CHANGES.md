# FinanceLab beta ver08 (7 December 2026, round 66)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): it is checked by the fleet's rules, it is not one of the 36 *Statisticles*, and it is in no starter pack and in no Sample of the Prime Loader. Beta ver01 to ver07 are described in their own change notes ([ver07](FinanceLab_beta_ver07_CHANGES.md) and the ones it names).

## Why

On the break-even chart of beta ver06 and ver07, a finger could move only the number of units sold. Roger, 7 December 2026, 06:12: "Yes add drag the price". Dragging the price shows a student how the price changes the slope of the revenue line, and so moves the break-even point and turns a loss into a profit.

## What changed

Beta ver08 is built from beta ver07 (round 65, bdc9092, on the branch `claude/round65-financelab-ver07`) by `verify/round66/make_financelab_ver08.py`: 15 exact replacements, each matching once. The line numbers below are beta ver08's. (This change was first built on beta ver06 as a beta ver07 of its own, at the same time as the other chat's round 65; it was built again on that round's beta ver07, so that FinanceLab has one line of versions.)

- **Two soft keys on the chart, Units and Price** (`fyBeChDraw`, line 6204; `fyBeChart`, line 6349). They choose what a finger moves. Units is the start, as in beta ver07. With Price, the blue line of the revenue swings about 0 so that it passes under the finger, and the PRICE is the money at the finger divided by the units at the finger (`fyBeChDrag`, line 6319). A finger near the left edge, where the units are less than a twentieth of the chart, moves nothing, because a small number of units would make the price jump.
- **The PRICE's range and steps** (`fyBeChPr`, line 6303). The PRICE goes from 0 up to twice the price whose revenue line reaches the chart's top right corner, and never above 999,999,999, which is the most the page takes. It moves in steps of a tenth of a tidy step of that corner price (10 for the 10bII+ example), with at most four decimals. PROFIT is then the orange row, worked out at each step, as it is when the units move.
- **Every step of the chart is at least 0.0001** (`fyBeChSu`, line 6276, for the units, and `fyBeChSp`, line 6281, for the PRICE), after Codex's review of pull request #88. A value on this page keeps at most four decimals, so 0.0001 is the smallest step that the rounding keeps. The first file of this change worked out the step from the chart alone: with UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0, the step of the PRICE was 0.00002, and both 0.00102 and 0.00098 were rounded back to 0.0010, so Up and Down changed nothing. Now the keys and the rounding take their step from the same routine, and where the chart's whole range is less than one step (a PRICE of 0 on a chart whose corner price is below 0.0001), the range is one step wide, so that Up still moves the PRICE.
- **Up and Down step the PRICE**, and Left and Right step the units, whichever soft key was chosen.
- **The chart's top line gives the PRICE**: "Money against units sold, at a PRICE of 300.00". The footer says what a drag moves: "Drag = the price, Left/Right = units, Up/Down = price".
- **A break-even point off the chart** (a PRICE dragged near the COST) is named: "Break-even at 15,000.00 units (off the chart)". Beta ver07 already draws the point only inside the chart, but its sentence still said "(green): revenue = cost" for a point that was not there. And where FIXED was worked out below 0 and PROFIT was then worked out from it, which takes the point below 0 units, the chart says "No break-even: FIXED is below 0".
- **Help page 2 of the break-even page** says how to use Price, Units, Up and Down (`fyBeHelp`, line 6384).
- **The file-level variable `fyBeDM`** (line 322) keeps what a finger moves: 0 for the units, 1 for the PRICE.
- **The label** (beta ver08), the header's "beta ver08" paragraph and the opening page.

Nothing else changed. In particular, FinanceLab's menus keep their items and their numbers.

## Verification

- **`verify/verify_FinanceLab_beta_ver08.py`**: 165 checks, 0 failed. It is beta ver07's script with its names changed, the build of round 66 read back (R1), the chart's soft keys in D9, and five new checks:
  - NE5: Price makes a finger swing the blue line, and the PRICE follows the finger as a model written in the script, from the page's own frame, says it should. Up stops at twice the corner's price. Every chart's profit or loss is the reference's for its PRICE and UNITS. Units gives the finger back to the units. The footer and the soft keys read as they should.
  - NE6: Down steps the PRICE from 300 to 260, even with Units chosen. As the price nears the COST, the break-even point moves right, and past the chart's edge it is named and not drawn. No line or point of these charts lies off the screen.
  - NE7: help page 2 tells of Price, Units, Up and Down.
  - NE8: the case that the monkey test found on the first file of this change (seed 1000918): FIXED worked out at -35,999.40, then PROFIT worked out from it, then the chart. The chart is drawn at once and says "No break-even: FIXED is below 0".
  - NE9: Codex's case. With UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0, Up, Up, Down, Down and Down give the PRICES 0.0011, 0.0012, 0.0011, 0.001 and 0.0009, with profits of 11.00, 12.00, 11.00, 10.00 and 9.00. A PRICE of 0 on a chart whose corner price is far below 0.0001 goes to 0.0001 with Up and back to 0 with Down. The 10bII+ example's steps (10 for the PRICE, 100 for the units) are unchanged. Every step of the chart's keys and rounding comes from `fyBeChSp` or `fyBeChSu`.
  - The pages at their widest numbers (part D) now include the PRICE's line and footer, and a break-even point past the chart's edge, at the widest values.
- **The gate**: PASS, with the same 13 problems of `lint_ppl` that beta ver07 has (`verify/round66/gate_FinanceLab_beta_ver08.txt`). `case_scan_v3 --strict` and `fleet_names_v2` find nothing.
- **The monkey test**: 1,000 runs of 120 events, 1,000 OK (`verify/round66/monkey_FinanceLab_beta_ver08.txt`). The first file of this change, built on beta ver06, had a run that never ended (seed 1000918), which beta ver06 has too; round 65's guard and this change's sentence cover it.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") at 07:41 Central, and toured from 07:42 to 07:52 (`verify/round66/vc_record_FinanceLab_ver08.txt`, 11 captures). A finger moved the 10bII+ example's PRICE from 300 to 330 (break-even at 1,875 units, a profit of 106,000.00). Down took it to 260 (break-even at 15,000 units, off the chart). A finger below the cost line took it to 70 (no break-even, a loss of 726,000.00). Units then moved the units, and Up took the PRICE to 80. Every number on those screens was worked again by hand from its own PRICE, UNITS, COST and FIXED, and the returned box was whole.
- **The Virtual Calculator again, after Codex's review**: the mended file Checked at 08:31 Central, then toured with Codex's case (`verify/round66/vc_financelab_ver08b/`, 9 captures, `tour_codex.py`). With UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0 typed on the break-even page, the chart's PRICE went 0.001, 0.0011, 0.0012, 0.0011, 0.001 and 0.0009 with Up, Up, Down, Down and Down, and its profit 10.00, 11.00, 12.00, 11.00, 10.00 and 9.00 (10,000 times the PRICE). Because that tour's run left its values in the calculator's copy, the file was written again from its source, Checked alone at 08:34 with nothing run, and that is the checked file (`candidates/FinanceLab_beta_ver08_checked.zip`).

## Device checklist (for Roger, on a G1 or a G2)

1. FinanceLab's menu item 7, then Break-even, then Chart. Tap Price, put a finger on the chart, and move it up and down: the blue line should follow the finger, and the PRICE at the top should change.
2. Press Down until the break-even point leaves the chart: the second line should say "(off the chart)".
3. Type UNITS 10,000, PRICE 0.001, COST 0 and FIXED 0, tap PROFIT, then Chart, and press Up and Down: the PRICE should step by 0.0001 (0.0011, 0.0012, and back).
4. Tap Units and drag: the red line should follow the finger again.

## Unresolved

- Not run on a G1 or a G2.
