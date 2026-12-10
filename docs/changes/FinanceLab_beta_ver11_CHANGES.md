# FinanceLab beta ver11: two places of the help set right, and new names for some local variables (9 December 2026, round 79)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

## Why

ChatGPT read FinanceLab beta ver10 for the book's business section, "Beyond the Iconic 12C: Doing Business with the Prime", and found two places where the program's words say more than is true (`editorial/integration/FinanceLab_Help_wording_proposals_2026-12-09.md` in the private manuscript repository). The program's code and its help are Claude's to change, so this version changes them.

1. **The refusal of a BASIS below SALV.** On the depreciation page, a BASIS (what the asset cost) below SALV (what it will be worth at the end) was refused "because an asset is not worth more at the end than it cost". That is not true of every asset: a building or a painting can be worth more at the end than it cost. What is true is that this model of depreciation spreads BASIS minus SALV over the years of LIFE, so it cannot describe an asset whose value increases.
2. **Forecasting help 2/2.** The page said that the LOG model rises fast and then slowly, and that the EXP model grows by the same per cent at each step of x. The program fits M, the slope, from the student's pairs, and M can be below 0. Then both curves fall, and with M of 0 both are level lines.

A third change comes from round 72 (`verify/round72/README.md`). IDLab's check S6 found that `idNm`, a local variable of FinanceLab's routine fyIcDraw, is spelled like a variable of IDLab's file. Nothing can go wrong on the calculator, because a routine's local variables belong to that routine alone. But a sweep of all the local variables and parameters of beta ver10 against the routines and the file-level variables of every other program found 22 such names in 16 routines, and the fleet's name checks are clearer with none.

Nothing that a page works out changed.

## What changed (line numbers are beta ver11's)

`verify/round79/make_financelab_ver11.py` builds beta ver11 from beta ver10 (`919072e`) by 8 exact replacements, each of which must match exactly once, and by new names for 127 local variables of 16 routines.

- **Line 4 and line 7538:** the label, `beta ver11`, in the header's title and on the opening page.
- **Line 42:** the header names this version's verify script.
- **Lines 252 to 264:** the paragraph of beta ver11 in the header's "What changed" list.
- **Line 4486:** the refusal now reads "BASIS must be at least SALV (500.00) in this depreciation model, so nothing was changed." It takes 3 lines of the message box at the widest SALV (999,999,999.99), where the box shows 5.
- **Lines 4658 to 4680, Depreciation help 1/2:** two new lines under the three that say what depreciation spreads: "In this model SALV must be from 0 to BASIS, because the model does not describe an asset whose value increases." The three methods (SL, SOYD and DB) stand 26 pixels lower, and the page's last line is at y = 188, where it was at y = 162.
- **Lines 5538 to 5574, Forecasting help:** page 2/2 now reads, under "LIN: y = B + M x, a straight line.":
  > LOG: y = B + M ln x (x above 0). As x grows, y rises if M is above 0 and falls if M is below 0, more and more slowly.
  > EXP: y = B e^(M x) (y above 0). Each step of 1 in x multiplies y by e^M, so y grows if M is above 0 and shrinks if M is below 0.
  > If M is 0, LOG and EXP give a level line, where y stays the same.
  > PWR: y = B x^M (x and y above 0).

  The lines about how each model is fitted and about the best fit stand 39 pixels lower, and the page's last line is at y = 196. The credit line ("Checked against the examples of the 17BII and 19BII manuals, the 12c guide and the HP 10bII+ guide.") moved to page 1/2, at y = 188 and 201, to make room.
- **The new names of local variables.** In each of these 16 routines, every local variable and parameter that began with the prefix in the first column begins with the prefix in the second column now, in the routine and in the comment lines just above it. Each routine's locals still share one prefix.

  | Routine (line) | Old prefix | New prefix | Locals | The name that was spelled like another program's |
  | --- | --- | --- | --- | --- |
  | fyTrim (510) | tr | tj | 4 | trK, trP and trS (TrendTest's routines) |
  | fyLastPay (1410) | lp | ly | 12 | lpE (FDAES's file) |
  | fyBdSlope (2001) | sl | bz | 1 | slY (ScatterLab's file) |
  | fyBdCvSet (2282) | cs | bv | 6 | csN (ChiTable's file) |
  | fyCflo (3348) | cl | cw | 8 | clX (PowerViz's file) |
  | fyIcDraw (3814) | id | iw | 12 | idNm (IDLab's file) |
  | fyIcCvSet (4041) | cs | iv | 5 | csN (ChiTable's file) |
  | fyDpTP (4275) | tp | dq | 7 | tpA and tpB (TippettLab's file) |
  | fyFcGo (4990) | fc | fz | 11 | fcW (FitCheck's file) |
  | fyFcPlSet (5363) | ps | fp | 10 | psD (FDAES's file) |
  | fyFcst (5594) | fs | fw | 8 | fsY (PowerViz's file) |
  | fyBeNm (6060) | bn | bm | 2 | bnK (BiNorm3D's file) |
  | fyBeLn (6261) | ln | bl | 6 | lnA and lnB (PowerViz's file) |
  | fyOpCalc (6773) | oc | oq | 22 | ocF, ocNw and ocP (OCLab's file) |
  | fyOpChSet (7131) | cs | ov | 9 | csV (ChiTable's file) |
  | fyOpSt (7176) | st | ox | 4 | stHi and stLo (StatDist's file) |

  The other routines of FinanceLab keep their locals' names. A local variable cannot clash with anything outside its routine, so this is tidiness and not a mend.

No menu item moved, and no soft key changed.

## Verification

- **The gate** (`verify/round79/gate_FinanceLab_beta_ver11.txt`): PASS, with the kit's linter at 0 errors and the same counts of notes and warnings as beta ver10's gate (4 E7 and 31 W3 of `ppl_check_v5`, and 14 problems of `lint_ppl`). `tools/case_scan_v3.py --strict` finds nothing, and `tools/fleet_names_v2.py` over the main set and the extras finds 0 collisions.
- **The verify script** (`verify/verify_FinanceLab_beta_ver11.py`, with its output beside it): 195 checks, 0 failed, the checked file included. It is beta ver10's script, written by `verify/round79/make_verify_ver11.py`, with a part W for this version: the build read back (R4); the refusal, at SALV 500 and at the widest SALV, in at most 5 lines of the box (W1); the two help pages as they are drawn, line by line (W2, W3); the new words against the program's own fits and curves, with y falling, rising and level (W4: with y falling, LOG's M is −25.0454 and its drops get smaller at each step, and each step of 1 in x multiplies EXP's y by e^M); and the new names (W5: no local of FinanceLab is spelled like a routine, a file-level variable or an EXPORT of any other program, and each of the 16 routines, with the old prefix put back, is beta ver10's character for character, so nothing but the names changed in them).
- **The monkey test** (`verify/round79/monkey_FinanceLab_beta_ver11.txt`): 1,000 runs of 120 random events each, 1,000 OK.
- **The Virtual Calculator** (`verify/round79/vc_record_r79.txt`): Check said "No errors in the program", and the file that the calculator wrote back was collected before anything ran (`verify/round79/checked/FinanceLab_beta_ver11_checked.zip`, which is also the checked file of starter pack v37). The tour, `verify/round79/vc_tour.py`, showed the refusal in 3 lines of the box, the two pages of Depreciation help and the two pages of Forecasting help, each whole, with no line cut and none below the footer, and the returned line at the end.
- **Starter pack v37 and the Prime Loader v3d** carry beta ver11 (`verify/round79/pack_compare.py`: every file of v37 but FinanceLab's and the instructions is v36's, byte for byte).

## Device checklist (not yet run on a G1 or a G2)

1. Run FinanceLab from the Program Catalog: move the highlight to it with the up and down arrow keys, and tap Run. Does it start with no Check?
2. Item 6, Depreciation. Tap BASIS and type 100. Does the box say "BASIS must be at least SALV (500.00) in this depreciation model, so nothing was changed." in full?
3. Enter, Help. Does Depreciation help 1/2 show the two new lines, with nothing cut at the bottom?
4. Esc, item 7, item 1, Forecasting. Enter, Help. Is the credit line at the bottom of page 1 clear of the footer, and does page 2 show the seven lines about the four models whole?
5. On any page that beta ver10 ran on your G1, does beta ver11 run the same? (Nothing that a page works out changed, so it should.)

## Not yet done

- No G1 or G2 has run beta ver11. Beta ver09 ran on Roger's G1 on 8 December 2026, fast enough.
- The book quotes FinanceLab's help in places; ChatGPT has a note with the final wording (`editorial/integration/Claude_FinanceLab_ver11_help_wording_2026-12-09_v1.md` in the private repository).
