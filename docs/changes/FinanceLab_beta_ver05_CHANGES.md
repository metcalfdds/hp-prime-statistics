# FinanceLab beta ver05 (6 December 2026, round 63)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 to ver04 are described in their change notes ([ver01](FinanceLab_beta_ver01_CHANGES.md), [ver02](FinanceLab_beta_ver02_CHANGES.md), [ver03](FinanceLab_beta_ver03_CHANGES.md), [ver04](FinanceLab_beta_ver04_CHANGES.md)); Roger merged beta ver04 (pull request #85) at 17:22. Beta ver05 adds two pages, and it has run in the PC harness and **on the Virtual Calculator, and not yet on a G1 or a G2.**

## Why

Roger, 6 December 2026, 13:58: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". Round 61 (beta ver03) added Bonds, Cash flows and Amortization from the menus of HP's 17BII and 19BII business calculators. This round adds the next two of those menus: ICNV, which converts between a nominal and an effective interest rate, and DEPRC, which spreads the cost of an asset over its life. Forecasting, the economic order quantity and the break-even chart are the next round (64).

## What changed

Beta ver05 is built from beta ver04 by `verify/round63/make_financelab_ver05.py`: 18 exact replacements, each matching once (`financelab_ver05_replacements.json`, written by `make_replacements_v1.py`), one of which puts in the two new pages whole (`financelab_ver05_block.txt`, before the section HELP FROM FINANCELAB'S MENU). The verify script reads the build back (R1). Line numbers are beta ver05's. Nothing of the four earlier pages changed.

### FinanceLab's menu and the opening page

- **FinanceLab's menu** (`EXPORT FinanceLab()`, line 4644) lists six pages: "Classic 12C (money over time)", "Bonds: price and yield", "Cash flows: NPV and IRR%", "Amortization of a loan", "Interest rates: NOM% and EFF%" and "Depreciation: DB, SOYD, SL", then Help and Quit: eight items, all in sight. **Help moved from item 5 to item 7, and Quit from item 6 to item 8**, for the book's next draft. Help offers the help of six pages (`fyHelpAll`).
- **The opening page** (`fyWelcome`) names the six pages.
- **What the program returns** is now "FinanceLab: last answer, EFF% 6.8702; see the six FIN_ lists in Home", because the names of six lists would not fit the Program Catalog's box of five lines. The lists are FIN_VALS, FIN_BOND, FIN_CFLO, FIN_AMRT, FIN_ICNV and FIN_DEPR, as the header and the help pages say.

### Interest rates (the ICNV menu; `fyIcnv`, line 4056)

- **The page**: P (how many times a year the interest is paid, 1 to 10,000), NOM% (the nominal rate a year, the rate that a bank states) and EFF% (the effective rate a year, the rate that, paid once at the end of the year, gives the same money). Type NOM% and EFF% is worked out; type EFF% and NOM% is worked out, in the orange row. Cont pays the interest at every instant, as the 17BII's CONT menu does. Under the rows, in plain sight: what each period pays and what 100 grows to, the rate once a year and at every instant, and the formula.
- **The arithmetic** (`fyIcEff`, line 3602; `fyIcNom`, line 3611): the 17BII manual's equations (Appendix B), EFF% = 100 [(1 + NOM%/100/P)^P - 1], or 100 [e^(NOM%/100) - 1] at every instant, and back. The power is worked out as EXPM1(P LNP1(r/P)), which keeps the 12 digits at daily compounding, where r/P is near 0.0001.
- **Digits**: a rate worked out shows up to four decimals, each decided by a bound of 1E-9 of its size (`fyIcCalc`, line 3622); in a model of the 12 digits no rate of 6,000 was off by more than 0.0112 of that bound.
- **The plots**: **Curve** (`fyIcCvDraw`, line 3826) draws EFF% against P from 1 to 10,000 times a year, on a scale of powers of ten, with the rate at every instant as a dashed green line that the curve levels off at; a finger dragged across it moves P, and Left and Right step P through 1, 2, 4, 12, 52, 365, 1,000 and 10,000. **Grow** (`fyIcGrDraw`, line 3931) draws 100 over one year: a step each time interest is paid (blue), the smooth curve of interest at every instant (magenta), and the dashed line of simple interest (gray), which never earns interest on interest; Left and Right step P.
- **The menu**: keep EFF% and work out NOM% (or the other way), compound P times a year or at every instant, eight examples from the books (17BII pages 73, 76 and 78; 19BII page 102, the Canadian mortgage; 12C page 216; 10bII+ page 80), the two plots, and two help pages.
- **Reasonable numbers**: P a whole number from 1 to 10,000; NOM% and EFF% typed from 0 to 100. A value outside its range is refused with a sentence, and nothing changes.
- **FIN_ICNV** in Home: {NOM%, EFF%, P (0 at every instant)}.

### Depreciation (the DEPRC menu; `fyDeprc`, line 4513)

- **The page**: BASIS (what the asset cost), SALV (what it is worth at the end of its life, the salvage value), LIFE (its useful life in years), FACT% (the declining-balance factor; 200 is double declining balance) and YR# (the year shown). Under the rows, a table of the year: each method's depreciation that year and the remaining depreciable value (RDV, what is still to be depreciated: the book value less SALV) after it.
- **The arithmetic** (`fyDpCalc`, line 4191): the 17BII manual's equations (Appendix B) and the 12c guide's (Appendix E, page 255): SL, (BASIS - SALV)/LIFE a year; SOYD, (LIFE - j + 1)/(LIFE (LIFE + 1)/2) of BASIS - SALV in year j; DB, FACT%/LIFE of what is left of the cost, never below SALV, with the last year taking what is left (17BII manual, Appendix B). Each RDV is rounded to the cent, as the 17BII and 19BII round their values inside (19BII manual, page 141), and each year's depreciation is the drop in RDV. That is why the 17BII's camera shows SOYD 1,672.72 in year 3 (17BII manual, page 109), where (BASIS - SALV) 8/55 is 1,672.7272...: the RDVs 7,527.27 and 5,854.55 differ by 1,672.72.
- **The cents are the exact value's** (`fyDpQ`, line 4129; `fyDpDB`, line 4150). SL and SOYD are fractions with small whole numbers of BASIS - SALV in cents; such a value often falls exactly on half a cent, so it is divided with its remainder in whole numbers, and a half rounds up. DB's power (1 - FACT%/100/LIFE)^j is kept to about 24 digits in two parts (Dekker's product, as LRLab's lrZ2), because in plain 12 digits a BASIS of hundreds of millions keeps only a tenth of a cent, and each power loses more: in the verify script's model of the 12 digits, the plain power was a cent or more off in 546 of 24,617 values, and the program's way in none.
- **The plot** (`fyDpPlDraw`, line 4352): the book value at the end of each year for the three methods, DB magenta, SOYD green and SL blue, with SALV dashed in gray and the year shown in red; Bars draws each year's depreciation, three bars a year, with the year shown outlined in red. A tap or a finger moved across chooses the year, and Left and Right step it.
- **The menu**: five examples from the books (the 12C's machine, page 84; the 19BII's SL in year 3, page 142; the 17BII's camera, page 109; the 10bII+'s SOYD and DB, pages 85 and 86), the plot, and two help pages.
- **Reasonable numbers**: BASIS from 0.01 to 999,999,999.99 and SALV from 0 to BASIS, each to the cent; LIFE a whole number from 1 to 50; FACT% a whole number from 1 to 200; YR# a whole number from 1 to LIFE (a smaller LIFE moves YR# down with it). A value outside its range is refused with a sentence, and nothing changes. Partial first years (the 17BII manual, pages 108 and 109) and ACRS, which needs the tax tables of the Internal Revenue Service, are not on the page.
- **FIN_DEPR** in Home: {YR#, DB, SOYD, SL, then the RDV after that year by DB, SOYD and SL}.

## Checks

**The gate** (`tools/ppl_gate_v1e.py`): PASS (`verify/round63/gate_FinanceLab_beta_ver05.txt`; "PARSE FAIL ... expected a name after EXPORT" is the kit's limit, as before). `case_scan_v3 --strict`: nothing. `fleet_names_v2` over `programs/` and `candidates/`: 0 collisions. `screen_text_v1`: 0 places against the rules.

**The references** (`verify/round63/icnv_deprc_reference_v1.py`, output beside it): the conversions at 50 digits (mpmath) and the depreciation exactly (Python's fractions) reproduce all 31 answers that the books print: 17 interest-rate conversions of the 17BII manual (pages 73, 76 and 78), the 19BII manual (page 102), the 12c guide (pages 213 to 216) and the 10bII+ guide (pages 80 and 81), and 14 years of depreciation of the 12c guide (pages 84 and 85), the 17BII manual (pages 106 and 109), the 19BII manual (page 142) and the 10bII+ guide (pages 84 to 86); and the closed form rounded gives 1,672.73 for the camera, where the manual prints 1,672.72 (32 checks, 0 failed).

**`verify/verify_FinanceLab_beta_ver05.py`**: 126 checks, 0 failed (`verify/verify_FinanceLab_beta_ver05_output.txt`). It is beta ver04's script with its names changed, FinanceLab's menu of eight items and the new returned line (B12, B13, NM1, NM2, D8), the build read back (R1), and a part N5 for the new pages:
- **Interest rates**: the 17 printed answers through the program's own routines, in the harness and in a model of the 12 digits (`verify/round63/icnv_deprc12_model_v1.py`) (NI1); the eight examples through the menu (NI2); 6,000 random rates in the 12 digits within 0.0112 of the bound, and the text of 1,500 of them the exact rate's (NI3); the page through its keys, with every refusal (NI4); the menu (NI5); the curve with a finger, Left and Right (NI6); the growth of 100 (NI7); the help pages and their numbers (NI8).
- **Depreciation**: the 13 printed years through the program's routines (ND1); 1,500 random assets, BASIS up to 999,999,999.99 and LIFE up to 50, whose every RDV by every method is the exact cents, in the harness and, for 1,000 of them, in the model of the 12 digits, where the plain power would be a cent or more off in 546 of 24,617 values (ND2); 586 assets whose first year of DB falls exactly on half a cent, each rounded up in the 12 digits as the exact rule does (ND2b); the RDV starts at BASIS - SALV, never rises, never goes below 0 and ends at 0 (ND3); the page through its keys, with every refusal (ND4); the menu and its five examples (ND5); the plot, its finger, Left and Right, and Bars (ND6); the help pages' numbers (ND7).
- **The widest numbers**: both pages and their plots at P 10,000 and 9,999, NOM% and EFF% of 100, at every instant, BASIS 999,999,999.99 over 50 years and a LIFE of 1, and their widest message boxes (NW5, NW6), which part D then measures with the rest.
- **Z1**: `candidates/FinanceLab_beta_ver05_checked.zip` holds the file that the Virtual Calculator wrote back after Check (6 December 2026, 17:57, "No errors in the program"), collected before anything ran.
- Its first run found two lines of the rate page and one of the depreciation table that ran past their width or off the screen (the plain-sight lines are shorter now, and the table's right-hand texts are placed by the measured glyph widths, `fyTWk`), and that the harness, which counts in binary, lands a hair below an exact half cent in 8 DB lists, where the model of the decimal 12 digits rounds each up; the check now says so (ND2, ND2b).

**The monkey test** (`tools/monkey_v1b.py`, 1,000 runs of 120 events): 1,000 OK (`verify/round63/monkey_FinanceLab_beta_ver05.txt`).

**The Virtual Calculator** (`verify/round63/vc_record_FinanceLab_ver05.txt`, the captures in `verify/round63/vc_financelab_ver05/`): two Checks, each "No errors in the program", and the tour of the two pages. `verify/round63/read_tour.py` reads every capture: 30 readings, 0 failed. On the calculator's own 12 digits the rate page showed 6.8702 for the 17BII's first bank, 11.7106 for the Canadian mortgage and 19.5618 for 18% monthly; the curve rose and levelled off at the green line, and a finger moved P to 1,348; Grow showed four steps at P 4 beside the magenta curve; the depreciation page showed the 12C's machine and the 17BII's camera, with SOYD 1,672.72; the plot drew the three methods' book values and bars; and the returned line showed whole. The first tour showed the tallest bar touching the plot's top edge; the bars' plot now has one step of the grid above the tallest bar.

## Device checklist

On the **Virtual Calculator**: done (above).

On a **G1 or a G2**, when Roger runs it: FinanceLab's menu of eight items; the rate page, Cont, the curve with a finger dragged along it (how quickly the point follows) and the growth of 100 with Left and Right; the depreciation page, its plot with a tap on a year, and Bars; the line returned to the Program Catalog.

## Unresolved

- Not yet run on a G1 or a G2.
- The harness counts in binary and cannot hold a value exactly half a cent, so for DB it can round such a value down; the calculator counts in decimal, and the model of its 12 digits rounds each up. A test on a G1 or a G2 of a BASIS whose first year falls on half a cent (8,975.41, SALV 5,557.81, LIFE 19, FACT% 150: RDV 2,709.02 after year 1) would show the calculator's own rounding.
- Partial years and ACRS are not on the depreciation page.
- Forecasting, the economic order quantity and the break-even chart are round 64.
