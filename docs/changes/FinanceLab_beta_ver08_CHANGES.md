# FinanceLab beta ver08 (7 December 2026, round 66)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): it is checked by the fleet's rules, it is not one of the 36 *Statisticles*, and it is in no starter pack and in no Sample of the Prime Loader. Beta ver01 to ver07 are described in their own change notes ([ver07](FinanceLab_beta_ver07_CHANGES.md) and the ones it names).

## Why

On the break-even chart of beta ver06 and ver07, a finger could move only the number of units sold. Roger, 7 December 2026, 06:12: "Yes add drag the price". Dragging the price shows a student how the price changes the slope of the revenue line, and so moves the break-even point and turns a loss into a profit.

## What changed

Beta ver08 is built from beta ver07 (round 65, bdc9092, on the branch `claude/round65-financelab-ver07`) by `verify/round66/make_financelab_ver08.py`: 13 exact replacements, each matching once. The line numbers below are beta ver08's. (This change was first built on beta ver06 as a beta ver07 of its own, at the same time as the other chat's round 65; it was built again on that round's beta ver07, so that FinanceLab has one line of versions.)

- **Two soft keys on the chart, Units and Price** (`fyBeChDraw`, line 6202; `fyBeChart`, line 6329). They choose what a finger moves. Units is the start, as in beta ver07. With Price, the blue line of the revenue swings about 0 so that it passes under the finger, and the PRICE is the money at the finger divided by the units at the finger (`fyBeChDrag`, line 6299). A finger near the left edge, where the units are less than a twentieth of the chart, moves nothing, because a small number of units would make the price jump.
- **The PRICE's range and steps** (`fyBeChPr`, line 6283). The PRICE goes from 0 up to twice the price whose revenue line reaches the chart's top right corner, and never above 999,999,999, which is the most the page takes. It moves in steps of a tenth of a tidy step of that corner price (10 for the 10bII+ example), with at most four decimals. PROFIT is then the orange row, worked out at each step, as it is when the units move.
- **Up and Down step the PRICE**, and Left and Right step the units, whichever soft key was chosen.
- **The chart's top line gives the PRICE**: "Money against units sold, at a PRICE of 300.00". The footer says what a drag moves: "Drag = the price, Left/Right = units, Up/Down = price".
- **A break-even point off the chart** (a PRICE dragged near the COST) is named: "Break-even at 15,000.00 units (off the chart)". Beta ver07 already draws the point only inside the chart, but its sentence still said "(green): revenue = cost" for a point that was not there. And where FIXED was worked out below 0 and PROFIT was then worked out from it, which takes the point below 0 units, the chart says "No break-even: FIXED is below 0".
- **Help page 2 of the break-even page** says how to use Price, Units, Up and Down (`fyBeHelp`, line 6364).
- **The file-level variable `fyBeDM`** (line 320) keeps what a finger moves: 0 for the units, 1 for the PRICE.
- **The label** (beta ver08), the header's "beta ver08" paragraph and the opening page.

Nothing else changed. In particular, FinanceLab's menus keep their items and their numbers.

## Verification

- **`verify/verify_FinanceLab_beta_ver08.py`**: 164 checks, 0 failed. It is beta ver07's script with its names changed, the build of round 66 read back (R1), the chart's soft keys in D9, and four new checks:
  - NE5: Price makes a finger swing the blue line, and the PRICE follows the finger as a model written in the script, from the page's own frame, says it should. Up stops at twice the corner's price. Every chart's profit or loss is the reference's for its PRICE and UNITS. Units gives the finger back to the units. The footer and the soft keys read as they should.
  - NE6: Down steps the PRICE from 300 to 260, even with Units chosen. As the price nears the COST, the break-even point moves right, and past the chart's edge it is named and not drawn. No line or point of these charts lies off the screen.
  - NE7: help page 2 tells of Price, Units, Up and Down.
  - NE8: the case that the monkey test found on the first file of this change (seed 1000918): FIXED worked out at -35,999.40, then PROFIT worked out from it, then the chart. The chart is drawn at once and says "No break-even: FIXED is below 0".
  - The pages at their widest numbers (part D) now include the PRICE's line and footer, and a break-even point past the chart's edge, at the widest values.
- **The gate**: PASS, with the same 13 problems of `lint_ppl` that beta ver07 has (`verify/round66/gate_FinanceLab_beta_ver08.txt`). `case_scan_v3 --strict` and `fleet_names_v2` find nothing.
- **The monkey test**: 1,000 runs of 120 events, 1,000 OK (`verify/round66/monkey_FinanceLab_beta_ver08.txt`). The first file of this change, built on beta ver06, had a run that never ended (seed 1000918), which beta ver06 has too; round 65's guard and this change's sentence cover it.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") at 07:41 Central, and toured from 07:42 to 07:52 (`verify/round66/vc_record_FinanceLab_ver08.txt`, 11 captures). A finger moved the 10bII+ example's PRICE from 300 to 330 (break-even at 1,875 units, a profit of 106,000.00). Down took it to 260 (break-even at 15,000 units, off the chart). A finger below the cost line took it to 70 (no break-even, a loss of 726,000.00). Units then moved the units, and Up took the PRICE to 80. Every number on those screens was worked again by hand from its own PRICE, UNITS, COST and FIXED, and the returned box was whole.

## Device checklist (for Roger, on a G1 or a G2)

1. FinanceLab's menu item 7, then Break-even, then Chart. Tap Price, put a finger on the chart, and move it up and down: the blue line should follow the finger, and the PRICE at the top should change.
2. Press Down until the break-even point leaves the chart: the second line should say "(off the chart)".
3. Tap Units and drag: the red line should follow the finger again.

## Unresolved

- Not run on a G1 or a G2.
