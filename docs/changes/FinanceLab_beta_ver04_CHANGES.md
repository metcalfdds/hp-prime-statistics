# FinanceLab beta ver04 (6 December 2026, round 62)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

FinanceLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Beta ver01 to ver03 are described in their change notes ([ver01](FinanceLab_beta_ver01_CHANGES.md), [ver02](FinanceLab_beta_ver02_CHANGES.md), [ver03](FinanceLab_beta_ver03_CHANGES.md)); Roger merged beta ver03 (pull request #84) at 16:20. Beta ver04 changes only how the bond page asks for a date, and it has run in the PC harness and **on the Virtual Calculator, and not yet on a G1 or a G2.**

## Why

Roger, 6 December 2026, 16:19: "Ler's use the 12c date format please". Beta ver03 asked for a bond's date in a form of three fields, Day, Month and Year, and the calculator's own form wrote the year 2020 as "2,020", because the book's Home setting for digit grouping (123,456.789), which every program sets, puts a comma into any number of four digits or more. The 12C asks for a date as one number instead, M.DDYYYY: the month, a decimal point, then two digits for the day and four for the year, so 4.282004 is 28 April 2004 (12c platinum user's guide, pages 37 and 38). With its D.MY setting on, the 12C takes D.MMYYYY instead, so 28.042004 is the same day.

## What changed

Beta ver04 is built from beta ver03 by `verify/round62/make_financelab_ver04.py`: 10 exact replacements, each matching once (`financelab_ver04_replacements.json`). The verify script reads the build back (R1). Line numbers are beta ver04's. Nothing changed but the bond page's dates, its settings line, its third help page and its menu, and the label.

- **A date is one number, as on the 12C** (`fyBdDate`, line 1963). The form for SETT (the settlement, the day you buy the bond) or MAT (the maturity, the day the bond ends) has one field, "Date:", which shows the date the page holds, 4.282004 for 28 April 2004, with the help line "M.DDYYYY, as the 12C: 4.282004 is 28 Apr 2004". Enter closes it, because it is a form of one field (beta ver03's form of three fields needed OK).
- **The form shows six decimals, as the 12C shows a date** (line 1977). Home's Standard format, the book's setting, writes a number without its trailing zeros, so the form showed 15.012010 (15 January 2010, D.MMYYYY) as "15.01201" on the Virtual Calculator, without the last 0 of its year. Home is now set to Fixed 6 just before the form opens (`HFormat := 1; HDigits := 6;`) and back to Standard, with the reader's own number of digits, just after it closes, before anything else runs; the form then showed 15.012010 and 12.312030 whole. Home's digit grouping leaves the decimals alone: 4.282004 shows as typed.
- **What is refused, each with a sentence, and nothing changes**: a number below 1 or with more than six decimals ("A date is typed as M.DDYYYY, as on the 12C (4.282004 is 28 Apr 2004), so nothing was changed."); a year outside 1901 to 2199, which also catches a date typed without its year, such as 4.28 ("The year must be from 1901 to 2199 (the last four decimals of M.DDYYYY), so nothing was changed."); a month outside 1 to 12; and a day that the month does not have, as before.
- **D.MY, as on the 12C**: the Bonds menu has a new item 7, "Type dates as D.MMYYYY (D.MY)", which switches the form to D.MMYYYY (28.042004), and then reads "Type dates as M.DDYYYY (M.DY)" to switch back (`fyBdMenu`, line 2289). While D.MY is on, the page's settings line ends ", D.MY" and is orange (`fyBdDraw`, line 1883), as it is when the call value is not 100. Items 1 to 6 keep their numbers. FinanceLab starts with M.DDYYYY, as the 12C works when its D.MY is off (`fyInit`, line 3592).
- **`fyDtTw`** (line 1952), a new routine, writes a date {year, month, day} as the 12C does, for the form.
- **The page still writes each date as "28 Apr 2004"**, which reads the same whichever setting is on, and never puts a comma in a year.
- **The third bond help page** (`fyBdHelp`, line 2269) has two new lines: "Dates are typed as on the 12C: 4.282004 is 28 Apr 2004 (M.DDYYYY); the menu switches to 28.042004 (D.MMYYYY)." The lines below them moved down; the words of the page are otherwise those of beta ver03.
- **The label**: "beta ver04" in the header, the opening page and the name of the verify script in the header, and a "beta ver04" paragraph in the header.

## Checks

**The gate** (`tools/ppl_gate_v1e.py`): PASS (`verify/round62/gate_FinanceLab_beta_ver04.txt`; "PARSE FAIL ... expected a name after EXPORT" is the kit's limit, as before). Its first run found the new routine's first name, `fy12Dt`, untagged, because the fleet's tag check wants a capital letter after the program's prefix; it is `fyDtTw`. `ppl_check_v5`'s count of E7, a name that the file never declares, is 4 where beta ver03's was 3: the new one is `HDigits`, a Home setting that its list of names lacks, as it lacks the other three, `HSeparator`, `HFormat` and `Entry`; the Virtual Calculator has read and set all four (Lessons Learned §3). `case_scan_v3 --strict`: nothing. `fleet_names_v2` over `programs/` and `candidates/`: 0 collisions. `screen_text_v1`: 0 places against the rules.

**`verify/verify_FinanceLab_beta_ver04.py`**: 108 checks, 0 failed (`verify/verify_FinanceLab_beta_ver04_output.txt`). It is beta ver03's script with its names changed, and:
- **R1**: `make_financelab_ver04.py`'s 10 replacements turn beta ver03 as merged into this file, character for character.
- **S5**: the forms are still 13, the date's now with one field, `dtV`.
- **NB8**: a date typed with seven decimals (4.2820045) or below 1 (0.282004), the year 1900, 4.28 with no year, month 13, 31 April and 29 February 2005 are each refused with their sentence, and 2.292008 is a maturity.
- **NB9**: a maturity before the settlement (1.012004) and more than 100 years after it (1.012110), then 6.042018, typed as one number.
- **NB10b**, new: the form's number (4.282004), label and help line; the Bonds menu's item 7 both ways; ", D.MY" in orange on the settings line; 28.042004 and 4.062018 taken as D.MMYYYY, 4.282004 refused there (month 28), 12.312003 as M.DDYYYY again; `fyDtTw` for 28 April 2004, 31 December 2199 and 1 January 1901; HFormat back to 0 and HDigits back to the value it had (3) after the forms, and the INPUT between the two settings in the source.
- **D11**: a year after a month's name ("28 Apr 2004") in a message box is a date's year, as on a page, and needs no comma.
- **Z1**: `candidates/FinanceLab_beta_ver04_checked.zip` holds the file that the Virtual Calculator wrote back after Check (6 December 2026, 16:48, "No errors in the program"), collected before anything ran.

The PC harness could not read HDigits ("on HP's list of names and is not covered"); `tools/prime_facts_v1.py`, fact 6, now gives a new harness the book's Home settings and HDigits 4, a stand-in, so that a program may read them. The harness does not model what Fixed 6 does to a form, so the six decimals are the Virtual Calculator's evidence. With the change, 34 programs of `programs/`, each called by its entry point with no keys, started and ended in the harness without an error; DataLoad stopped at its data matrix M1, which the harness was not given.

**The monkey test** (`tools/monkey_v1b.py`, 1,000 runs of 120 events): 1,000 OK (`verify/round62/monkey_FinanceLab_beta_ver04.txt`).

**The Virtual Calculator** (`verify/round62/vc_record_FinanceLab_ver04.txt`, the captures in `verify/round62/vc_financelab_ver04/`): two Checks, each "No errors in the program", and the tour of the dates. Its first run, on the first file, showed 15.012010 as "15.01201" (above). On the second file, `verify/round62/read_dates.py` read every capture: 22 readings, 0 failed. The form showed 4.282004, 6.042018, 15.012010 and 12.312030 whole, and its help line fitted the screen; Enter closed it; the bond page took 1.152010 as 15 Jan 2010 (PRICE 113.6934), 12.312030 as 31 Dec 2030 (126.3611) and, with D.MY on, 28.042004 as 28 Apr 2004 (130.059), each the reference's price at 50 digits; seven decimals and month 28 were refused in boxes of four and three lines; the menu's seven items were all in sight; the settings line was orange with ", D.MY" and gray without it; and the line returned to the Program Catalog showed whole.

## Device checklist

On the **Virtual Calculator**: done (above).

On a **G1 or a G2**, when Roger runs it: everything in beta ver03's checklist, with a date typed as M.DDYYYY in its form of one field (Enter closes it), and the Bonds menu's item 7, D.MMYYYY.

## Unresolved

- Not yet run on a G1 or a G2.
- If the student breaks out of the program (the On key) while the date's form is open, Home stays in Fixed 6 until a program of the book sets Standard again at its start.
- The rest of beta ver03's list stands: the bound on a yield and on an IRR% is worked out from the slope, not modelled step by step in 12 digits; the HP 18C was not read; interest-rate conversion and depreciation (round 63), then forecasting, the order quantity and the break-even chart (round 64), are next; where these pages go in the book's section Beyond the Iconic 12C: Doing Business with the Prime is Roger's to decide.
