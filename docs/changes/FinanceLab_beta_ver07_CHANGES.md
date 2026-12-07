# FinanceLab beta ver07 (6 December 2026, round 65)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 to ver06 are described in their change notes ([ver01](FinanceLab_beta_ver01_CHANGES.md), [ver02](FinanceLab_beta_ver02_CHANGES.md), [ver03](FinanceLab_beta_ver03_CHANGES.md), [ver04](FinanceLab_beta_ver04_CHANGES.md), [ver05](FinanceLab_beta_ver05_CHANGES.md), [ver06](FinanceLab_beta_ver06_CHANGES.md)).

## Why

Codex, the automatic reviewer that GitHub runs on this repository, reviewed pull request #87 (round 64, beta ver06) at 20:48 Central time on 6 December 2026 and found three faults. Each was read again in the code and shown in the PC harness on beta ver06 before it was mended (`verify/verify_FinanceLab_beta_ver07.py`, part X). Roger merged pull request #87 a few seconds after the review was posted, so the mends make a new version, beta ver07, built from beta ver06 as merged (b9a46ff) by `verify/round65/make_financelab_ver07.py`: 14 exact replacements, each matching once.

## What changed

### 1. A forecast too small to show was given as 0 (`fyFcGo`, line 4906; `fyFcVals`, line 5015; `fyFcCv`, line 4884)

The forecasting page works out e^w for the forecasts of EXP and PWR (y from x) and of LOG and PWR (x from y). Beta ver06 refused a w above 1,100 (a value above 5E477) in a sentence, but it gave a w below -1,100 (a value below 2E-478) as an exact 0, with a bound of 0. Codex's example: the EXP curve through the pairs (0, 1) and (1, 0.5), at x = 1,600, gave y = 0, where y is 2^-1,600, about 2.24909E-482, and FIN_FCST held that 0. The Prime holds numbers down to 1E-499, but the bound that FinanceLab shows with a value is a 1E-10 part of it or more, and that bound would itself round to 0 below 1E-489, so FinanceLab keeps to the range from 2E-478 to 5E477.

- A forecast below 2E-478 is now refused in a sentence: "That y is below 2E-478, too small to show." (or "That x ..."). The page says "No forecast" and gives the sentence, and so does the plot.
- The two sentences for a forecast above 5E477 now give the number too: "That y is above 5E477, too large to show." Beta ver06 said "That y is too large for the Prime's numbers.", which was not so between 5E477 and 1E499.
- A B of EXP or PWR beyond the same range was already shown on the page as e^(b), but it went into FIN_FCST as 0. FIN_FCST now holds the text that the page shows, such as "e^(−693,147.2)", in B's place.
- The curve on the plot still draws a y below 2E-478 at 0: it is the same pixel, because the plot's range of y is never less than 0.0001.

### 2. FIN_BKEV kept an old value (`fyBeVals`, line 6037)

When the break-even page cannot work out its orange row (PRICE equal to COST, for UNITS; UNITS 0, for PRICE or COST), the row keeps the value worked out before. Beta ver06 still put the five values into FIN_BKEV. Codex's example: with UNITS worked out (3,200) and COST then typed as 300, the page said that no UNITS can be worked out, but FIN_BKEV was {3200, 300, 300, 150000, 10000}, and those numbers do not fit together (they give a loss of 150,000, not a profit of 10,000). FIN_BKEV is now {} then, and the header says so.

### 3. A chart with FIXED below 0 (`fyBeChSet`, line 6147; `fyBeChDraw`, line 6191)

The break-even page shows a value worked out below 0 in red, with the sentence "Then FIXED is below 0, which cannot be: no business has it." Beta ver06 still drew the chart for it. Codex's example: UNITS 100, PRICE 1, COST 0.9999 and PROFIT 10,000 give FIXED = −9,999.99, and the break-even point, at −99,999,900 units, lay far to the left of the chart, at about 230 million pixels from it. Its dashed line was 18,285,697 dashes long (counted in part X), each drawn by a command of its own, and nearly all of them off the screen.

- Chart (and the menu's Chart) now refuses a value worked out below 0 with a sentence: "The chart needs values that a business can have, and FIXED came out below 0, so no chart was drawn." (or UNITS, PRICE or COST).
- The break-even point and its dashed line are now drawn only inside the chart. For 3,000 random break-even pages, every chart that was drawn had its break-even point inside it, so this changes no chart that was right.

### The label

"beta ver07" in the header's title line and on the opening page, the verify script's name in the header, the header's account of FIN_BKEV, and a "beta ver07" paragraph.

## Verification

**In the PC harness**: `verify/verify_FinanceLab_beta_ver07.py`, **160 checks, 0 failed** (`verify_FinanceLab_beta_ver07_output.txt`). It is beta ver06's script, written by `verify/round65/make_verify_ver07.py` with its names changed, S8 counting the new refusal, R1 reading round 65's build back (14 replacements), round 65's model of the 12 digits, and a part X that runs each of Codex's three examples on beta ver06 as merged (b9a46ff), where each fault shows, and on beta ver07, where it is mended:

- X1, X2: Codex's forecast (y = 0 in beta ver06) is refused with its sentence on the page and on the plot, and FIN_FCST then holds the model, M, B and CORR; the other ends (y from x by EXP, x from y by LOG, both ways by PWR, with values a student can type) are refused with theirs.
- X3: in the model of the 12 digits (`verify/round65/fcst12_model_v2.py`, `edges()`), 13 forecasts on both sides of e^(−1,100) and e^(1,100) are shown with the exact digits and a bound of 1.6E-484 or more, and 9 beyond the ends are refused; the harness, whose numbers stop near 1E-308, cannot show the values between. The model's sweep of round 64 gives the same results as before (50,167 values within their bounds, 0 texts wrong).
- X4: a B beyond the range, e^(−693,147.2), goes into FIN_FCST as that text (0 in beta ver06).
- X5: Codex's break-even example, through the keys: FIN_BKEV is {} (beta ver06: {3200, 300, 300, 150000, 10000}); typing COST back as 250 brings the five values back.
- X6, X7: Codex's chart example, through the keys: beta ver06 drew the chart with a dashed line of 18,285,697 dashes; beta ver07 refuses Chart and the menu's chart with the new sentence, and the sentence for each of UNITS, PRICE, COST and FIXED fits its box (part D, D6).
- X8: for 3,000 random break-even pages, every chart drawn (1,726) had its break-even point inside the chart.

**Monkey test**: 1,000 runs of 120 events (`verify/round65/monkey_FinanceLab_beta_ver07.txt`): 999 OK and 1 stopped by the PC harness at e^966 (about 1E419, which the Prime holds), the same run as in round 64.

**On the Virtual Calculator** (2.4.2, build 2026-09-09; `verify/round65/vc_record_FinanceLab_ver07.txt`): Checked, "No errors in the program"; `candidates/FinanceLab_beta_ver07_checked.zip` is that Check, collected before anything ran. The tour went to the three mends: LOG on the radio ads with y = 999,999,999 and y = −999,999,999 (typed with the minus key), each refused with its sentence on the page and the plot; the 10bII+'s break-even chart, with its green point; and Codex's chart example typed on the page, whose Chart gave the new box at once. `verify/round65/read_tour.py` read the 15 captures: **10 readings, 0 failed**.

## Gate

`tools/ppl_gate_v1e.py`: PASS (`verify/round65/gate_FinanceLab_beta_ver07.txt`). hp-prime-kit lint 0 errors; ppl_check no hard errors; the full parse stops at the file-level LOCAL after an EXPORT list, which is the kit's limit, as for every earlier version; fleet_names_v2 finds no clash. `tools/case_scan_v3.py --strict` and `tools/screen_text_v1.py` pass.

## Device checklist (for Roger, on a G1 or a G2)

1. Run FinanceLab, pick item 7 and then Break-even. Tap FIXED, then type UNITS 100, PRICE 1 and COST 0.9999: FIXED is −9,999.99, in red. Tap Chart: a sentence says that no chart was drawn, and the calculator answers at once.
2. Tap COST and type 300 with UNITS as the orange row (tap UNITS first): "No UNITS can be worked out". Leave FinanceLab and type FIN_BKEV in Home: {}.
3. Forecasting: tap Model and pick LOG, then tap y and type 999,999,999: "No forecast", "That x is above 5E477, too large to show."
4. The checklist of beta ver06 (`FinanceLab_beta_ver06_CHANGES.md`) still holds.

## Unresolved

- **A G1 and a G2.** FinanceLab has not run on either.
- The bound that a value of FinanceLab carries is kept at 1E-489 or more by the range of the forecasts; whether the Prime gives 0 or an error for a number below 1E-499 was not needed, and was not measured.
