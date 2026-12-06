# FinanceLab beta ver03 (6 December 2026, round 61)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 and ver02 are described in their change notes ([ver01](FinanceLab_beta_ver01_CHANGES.md), [ver02](FinanceLab_beta_ver02_CHANGES.md)); beta ver02 is pull request #81, not yet merged when this version was built on it. Beta ver03 adds three pages, and it has run in the PC harness and **on the Virtual Calculator, and not yet on a G1 or a G2.**

## Why

Roger, 6 December 2026, 13:50: "can you add a bond price calculator too?", and at 13:58, once he had remembered that Beyond the 12C is a section of its own: "Please add in things from the 17, 18, and 19 that you can find, especially ones that could have very cool plots". The HP 17BII, the HP 18C and the HP 19BII are the business calculators that HP made after the 12C; their menus BOND, CFLO and AMRT work out a bond's price and yield, the net present value and the internal rates of return of a list of cash flows, and where each payment of a loan goes. Their manuals print worked examples, so each page can be checked against the books. The plan sent to Roger that afternoon has seven pages in three pull requests; this is the first: bonds, cash flows and amortization. Interest-rate conversion and depreciation come next (round 62), then forecasting and the order quantity (round 63).

## What changed

Beta ver03 is built from beta ver02 by `verify/round61/make_financelab_ver03.py`: 12 exact replacements, each matching once (`financelab_ver03_replacements.json`), one of which puts in the new pages whole (`financelab_ver03_block.txt`, 2,060 lines, before the section THE START). The verify script reads the build back (R1). Line numbers are beta ver03's. Nothing of Classic 12C's code changed.

### FinanceLab's menu and the opening page

- **FinanceLab's menu** (`EXPORT FinanceLab()`, line 3593) lists four pages: "Classic 12C (money over time)", "Bonds: price and yield", "Cash flows: NPV and IRR%" and "Amortization of a loan", then Help and Quit. **Help moved from item 2 to item 5, and Quit from item 3 to item 6**, for the book's next draft. Help now asks which page's help (`fyHelpAll`, line 3512).
- **The opening page** (`fyWelcome`) names the four pages and leads to the menu; until beta ver02 it led straight to Classic 12C. Its second line is the book section's title in Roger's words (14:53): "Beyond the Iconic 12C: Doing Business with the Prime"; the header says the same.
- **What the program returns** names the four lists in Home: "FinanceLab: last answer, PRICE 120.3796; see FIN_VALS, FIN_BOND, FIN_CFLO and FIN_AMRT". The last answer is the last one worked out on any page.

### Bonds (the BOND menu; `fyBond`, line 2268)

- **The page**: settlement (SETT, the day you buy), maturity (MAT, the day the bond ends), the coupon (CPN%, a year), the yield (YLD%, a year) and the price (PRICE, per 100 of face value). Type the yield and the price is worked out; type the price and the yield is worked out, in the orange row. Under the rows: the accrued interest worked out in plain sight ("Accrued: 146 of 183 days since the coupon of 4 Dec 2003"), and a panel with the price or the yield, the accrued interest, what the buyer pays in all, and the coupons still to come.
- **The arithmetic** (`fyBdSch`, line 1737; `fyBdPr`, line 1779): the formulas of the 12c platinum user's guide (Appendix E, page 253) and of the HP 19BII owner's manual (Appendix B), with the coupons a year in place of 2. The coupon dates step back from the maturity, with the end-of-month rule (`fyCd`, line 1715); days are actual (`fyJd`, line 1679, a day count) or the 12C's 30/360 (`fyD3`, line 1692). The sum of the coupons is in closed form with LNP1 and EXPM1. The yield is found by halving between 0% and 50% a year (`fyBdSolY`, line 1812), because the price falls as the yield rises; a price that no yield in that range gives is answered with the range of prices it does give.
- **Digits**: the price and the yield show up to four decimals, each one decided by a bound on its error (`fyBdErr`, line 1797; `fyDecE`, line 1622), as Classic 12C shows its money (Lessons Learned rules 56 and 108).
- **The menu**: coupons once or twice a year, actual or 30/360 days, a call or redemption value (50 to 200; 100 at maturity, another value for the yield to a call), seven examples from the books (12C pages 82, 83, 220 and 224; 19BII pages 137 and 138; 10bII+ page 106), the curve, and three help pages.
- **The plot** (`fyBdCvDraw`, line 2079): the price against the yield, shaded green above the redemption value (a premium) and orange below it (a discount), with the coupon rate dashed in green, the point in red and, in magenta, the line that touches the curve there, whose slope is how much the price falls for each 1% of yield. A finger dragged across the plot moves the yield to a hundredth of a per cent and the price follows; Left and Right move it by 0.05%.
- **Reasonable numbers**: dates from 1901 to 2199 that exist, a maturity after the settlement and no more than 100 years after it, a coupon of 0% to 30%, a yield of 0% to 50%, a price of 1 to 1,000. A date that does not exist, or a value outside its range, is refused with a sentence, and nothing changes; a settlement after the maturity leaves the answer "?" with the reason on the page.
- **FIN_BOND** in Home: {price, yield, accrued interest, coupons to come}.

### Cash flows (the CFLO menu; `fyCflo`, line 3118)

- **The page**: FLOW(0), now, and up to 50 flows after it, each with how many times it comes in a row (1 to 999), over 1,200 periods at most; six rows at a time, the chosen one orange. A tap chooses a row and a second tap types it; Insert puts a flow after the chosen one, Delete takes it away (FLOW(0) stays). The panel shows NPV, NUS, NFV and TOTAL at I%, the rate for one period, and the IRR% rates once the IRR% key has found them.
- **The arithmetic** (`fyCfNpv`, line 2314): the 19BII manual's equation (Appendix B), each group of equal flows as an annuity, with LNP1 and EXPM1. IRR% (`fyCfIrr`, line 2441) reads the NPV's sign at 301 rates from −10% to 100% a period, as Classic 12C does, closes in on each change of sign by halving, and searches every dip of the NPV toward 0 for two rates inside one step of the grid. It finds every rate there, up to ten; the 19BII shows one and asks for a guess to look for another (manual, pages 284 and 285).
- **Digits**: NPV, NUS and NFV are money with the digits their bound allows (`fyCfErr`, line 2355); each IRR% with the decimals its bound decides (`fyCfRtE`, line 2421).
- **The plots**: NPV draws the NPV against the rate, as the 19BII does (pages 125 and 126), shaded green where the NPV is above 0 and orange where it is below, with each IRR% a green dot on the 0 line and I% a red dot that a finger moves (`fyCfCvDraw`, line 2846); Wide shows the whole search range. Flows draws the flows as arrows over the periods, up in green for money in and down in red for money out, with a magenta dot at what each one is worth now at I%; a tap reads one period (`fyCfDgDraw`, line 2958).
- **The menu**: type the chosen flow, I%, the periods a year (for IRR% a year), five examples from the 19BII manual (pages 119, 121, 123 and 130, the last with three rates), three help pages, and Clear.
- With FLOW(0) alone there is no period for NUS: the page says so, and FIN_CFLO gives NUS as 0 (the verify script's first run found a division by zero there, `fyCfVals`, line 2559, and `fyCfDraw`, line 2586).
- **FIN_CFLO** in Home: {NPV, NUS, NFV, TOTAL, then each IRR% found}.

### Amortization (the AMRT menu; `fyAmrt`, line 3456)

- **The page** draws the loan of the Classic 12C page (n, i, PV, PMT, End or Begin): bars of #P payments each, interest in magenta and principal in blue, and under them the balance after each bar, in green; the bar chosen is outlined in red and its numbers are in the panel ("Interest −8,085.15 and principal −239.49, so the balance after payment 24 is 64,549.03."). Prev, Next, Left and Right, a tap on a bar, First and Last choose a bar; #P sets the payments in each bar.
- **The arithmetic** (`fyAmCalc`, line 3183): the 12c guide's rule (page 69 and Appendix E, page 251) and the 19BII manual's (pages 85 to 88): PV and PMT taken to the cent, each period's interest rounded to the cent with the sign of PMT, none for the first payment in Begin mode.
- **Reasonable numbers**: n a whole number from 1 to 1,200; at most 260 bars, so #P is at least n / 260; a balance that passes 999,999,999.99 (a payment that does not keep up with the interest) or a bar's sums that pass 9,999,999,999.99 stop the schedule with the reason, because beyond them 12 digits no longer keep the cents (the verify script's random loans found three such balances). Before Classic 12C has a payment, the page says "No schedule yet" and why.
- **The menu**: #P, two examples (the 19BII's loan of 65,000 at 12.5%, page 87, and the 12c guide's of 250,000 at 5.25%, page 69, each put on the Classic 12C page with PMT as the book types it), and two help pages.
- **FIN_AMRT** in Home: {first payment, last payment, interest, principal, balance after} of the bar chosen.

### Shared helpers

`fyTWk` (line 1485, text widths in fonts 1 to 3 from the glyph widths measured on the Virtual Calculator), `fyNice`, `fyAxT`, `fyDash`, `fyDot`, `fyBox`, `fyGx`, `fyGy`, `fyGv`, `fyGridP` (line 1592, a plot's grid, its labels kept inside the frame's rows), `fyDecE` and `fyPlotWait`. The header has a "beta ver03" paragraph, the three new lists, and the verify script's name.

### After Codex's review of pull request #84

An automatic review by Codex (OpenAI) of the pull request found four faults, each with an example; each example was run in the PC harness, and each was real.

- **A rate below 0** (`fyAmCalc`): the interest of a period was |balance × i| with the sign of PMT, the 12C guide's rule, which charges interest where a rate below 0 credits it: End, PV 1,000, i −1%, PMT −90 left a balance of 920, where 1,000 × 0.99 − 90 = 900. The interest is now −(balance × i), rounded to the cent, which is the guide's rule for every ordinary loan and credits the interest at a rate below 0; the bars draw a credited interest below 0, in magenta.
- **#P after a bar's sums were too large** (`fyAmSetP`): the schedule's sentence said "choose a smaller #P", and #P refused to change because there was no schedule. #P now changes whenever the loan itself is known.
- **TOTAL's cents** (`fyCfTot`, `fyCfTotE`): a flow times its times can pass 12 digits with its cents; 999,999,999.99 and −999,999,999.98, each 599 times, gave 6 in a model of the 12 digits, where TOTAL is 5.99, and the page wrote it as known to the cent. The whole parts and the cents are now added apart, which keeps every cent while the partial sums stay below 1,000,000,000,000, and TOTAL shows the digits that a bound allows beyond that.
- **A rate where the NPV touches 0** (`fyCfIrr`, `fyCfTch`, `fyCfRtE`): −10,000, 21,000, −11,025 has NPV −10,000 (1 − 1.05 v)², which is 0 at exactly 5% and never changes sign; the search of the dips found the bottom and kept nothing, because it asked for the other sign there. A dip whose bottom is 0 within the NPV's rounding is now one rate, and so are two rates that the rounding cannot tell apart; such a rate's bound comes from the NPV's curvature (5.0%, within 0.002%).

## Checks

**The gate** (`tools/ppl_gate_v1e.py`): PASS (`verify/round61/gate_FinanceLab_beta_ver03.txt`; "PARSE FAIL ... expected a name after EXPORT" is the kit's limit, as for beta ver02). `case_scan_v3 --strict`: nothing (its first run found the routine `fyGrid` beside the colour `fyGRID`; the routine is now `fyGridP`). `fleet_names_v2` over `programs/` and `candidates/`: 0 collisions.

**`verify/verify_FinanceLab_beta_ver03.py`**: 107 checks, 0 failed (`verify/verify_FinanceLab_beta_ver03_output.txt`). It is beta ver02's script with its names changed and its runs going through FinanceLab's new menu, the build read back (R1), and a part N for the new pages:
- **Bonds**: the 24 answers that the 12c guide, the 19BII manual and the 10bII+ guide print for their 15 bond examples, to the two decimals the books show (NB1, from `verify/round61/bond_reference_v1.py`, which reproduces each of them at 50 digits); the dates, the 30/360 days and the coupon dates against Python's and the reference's (NB3); 2,500 random bonds whose schedule is the reference's, and whose price and yield agree with mpmath within the bound the program works out, in the harness and in a model of the Prime's 12 digits (NB4, `verify/round61/bond12_model_v1.py`); the price's text from the 12 digits, the exact price's to the same decimals, for 2,000 bonds (NB5); the curve (NB6); then the page through its keys: every row and soft key, Cancel and each refusal, the reasons for "?", the menu, the seven examples, the drag, the help pages and FIN_BOND (NB7 to NB14); and every number of the help pages worked again (NB15).
- **Cash flows**: the 19BII manual's examples (NC1: TOTAL 54,000.00, IRR% 11.93, NPV 4,774.63, NUS 1,275.66, NFV 7,865.95; NPV 2,762.43; IRR% 11.30 and NPV 6,728.63; IRR% 2.43, 9.72 a year) and the three rates of page 130 (NC2); 650 random lists of flows, 150 of them built from two or three chosen rates, whose IRR% rates are the roots of the flows' polynomial (numpy, polished by mpmath, an independent way) and whose NPV agrees with mpmath and the 12-digit model (NC3); two rates inside one step of the grid, found by the search of the dips (NC4); then the page through its keys (NC6 to NC14) and the help pages' numbers (NC15).
- **Amortization**: every amortization the 19BII manual (pages 87 and 88) and the 12c guide (pages 69 to 71) print (NA1); 300 random loans payment by payment to the cent against `verify/round61/cflo_amrt_reference_v1.py`, which reproduces all 28 cash-flow and amortization numbers of those books (NA2); then the page through its keys, its reasons, Begin mode and FIN_AMRT (NA3 to NA9).
- **Codex's four examples** (NX1 to NX4), with a model of the 12 digits for TOTAL and 400 random lists within its bound.
- **FinanceLab's menu** and what it returns (NM1, NM2, B12, B13); the new pages at their widest numbers and their widest message boxes (NW1, NW2), which part D then measures with the rest.
- **Z1**: `candidates/FinanceLab_beta_ver03_checked.zip` holds the file that the Virtual Calculator wrote back after Check (6 December 2026, 15:36, "No errors in the program"), collected before anything ran.
- Its first full run found the division by zero with FLOW(0) alone, three random loans whose balance outgrew 12 digits' cents (now refused, below), and labels of the plots' y axes that met the text above and below the plots (now kept inside the plot's rows); each was mended in the program, and the checks that had been written wrong (a 30/360 example at a date that is not a coupon date, the 19BII's payments 25 to 42 read from bars of 18, the cell of the grid holding two rates) were mended in the script.

**The monkey test** (`tools/monkey_v1b.py`, 1,000 runs of 120 events): 1,000 OK (`verify/round61/monkey_FinanceLab_beta_ver03.txt`).

**The Virtual Calculator** (`verify/round61/vc_record_FinanceLab_ver03.txt`, the captures in `verify/round61/vc_financelab_ver03/`): four Checks, each "No errors in the program", and four tours. `verify/round61/read_tour.py` reads every number on the captures and compares it with the references at 50 digits: 55 readings, 0 failed. On the calculator's own 12 digits the bond page showed the books' answers (120.3796, 4.5996, 102.5458, 94.7472, 25.2274, 5.7218, against 120.38, 4.60, 102.55, 94.75, 25.23 and 5.72), the curve followed a finger, the cash-flow page showed NPV 4,774.63 and IRR% 11.92625, the three rates of page 130 and the NPV curve with its green dots, and the amortization bars gave the 19BII's and the 12c guide's numbers to the cent. The tour found that the flow diagram's second line ended at a semicolon when PV is off; it now reads "Periods across, 0 = now; PV shows each one's value now".

## Device checklist

On the **Virtual Calculator**: done (above).

On a **G1 or a G2**, when Roger runs it: FinanceLab's menu of four pages; the bond page and its curve, with a finger dragged along it (how quickly the point follows); typing a date in the three-field form (Enter moves to the next field, and OK closes the form); the cash-flow page, IRR% on the 19BII's page-130 example (how long the search of 301 rates and the dips takes on a G1), the NPV curve and the flows drawn as arrows; the amortization of the 19BII's loan, Next, and a tap on a bar; the line returned to the Program Catalog.

## Unresolved

- Not yet run on a G1 or a G2.
- The calculator's own form for a date shows the year with the book's digit grouping, "2,020" (Home's setting 123,456.789, which every program sets). FinanceLab's own text never puts a comma in a year. Whether to ask for the date another way (the 12C's M.DDYYYY, for example) is Roger's choice.
- The bound on a yield and on an IRR% is worked out from the price's or the NPV's bound and the slope there, not modelled step by step in 12 digits; the price and the NPV themselves are modelled (NB4, NB5, NC3).
- The HP 18C was not read for this version: its BOND, CFLO and AMRT menus are those of the 17BII and 19BII, whose manuals were the sources, with the 12c guide and the 10bII+ guide.
- Interest-rate conversion, depreciation, forecasting and the order quantity are the next two versions (rounds 62 and 63). The break-even chart that T-018 lists comes with round 63 unless the other session takes it.
- Where these pages go in the book's Beyond the 12C section, and the section's title, are Roger's and ChatGPT's to decide.
