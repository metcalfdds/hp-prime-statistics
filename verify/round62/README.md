# Round 62: FinanceLab beta ver04, the 12C's dates (6 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

Roger, 6 December 2026, 16:19: "Ler's use the 12c date format please", and at 16:20 he merged beta ver03 (pull request #84). FinanceLab beta ver04 asks for a bond's dates as the 12C does, as one number: M.DDYYYY, so 4.282004 is 28 April 2004 (12c platinum user's guide, pages 37 and 38), or D.MMYYYY, 28.042004, after the Bonds menu's new item 7, as the 12C's D.MY setting. Beta ver03 asked for the day, the month and the year in a form of three fields, and the calculator's form wrote the year 2020 as "2,020" with the book's digit grouping. The change note, [`docs/changes/FinanceLab_beta_ver04_CHANGES.md`](../../docs/changes/FinanceLab_beta_ver04_CHANGES.md), says what changed, line by line.

## The files

| File | What it is |
| --- | --- |
| `../../candidates/FinanceLab_beta_ver04.txt` | the program, built from beta ver03 by `make_financelab_ver04.py` |
| `make_financelab_ver04.py`, `financelab_ver04_replacements.json` | the build: 10 exact replacements, each matching once, applied to beta ver03 (from `candidates/` while it is there, else from git at 6be5aad) |
| `../../candidates/FinanceLab_beta_ver04_checked.zip` | the file that the Virtual Calculator wrote back after Check, collected before anything ran |
| `../verify_FinanceLab_beta_ver04.py`, `../verify_FinanceLab_beta_ver04_output.txt` | the verify script and its output: 108 checks, 0 failed |
| `gate_FinanceLab_beta_ver04.txt` | the gate's record: PASS |
| `monkey_FinanceLab_beta_ver04.txt` | the monkey test: 1,000 runs of 120 events, 1,000 OK |
| `vc_record_FinanceLab_ver04.txt`, `vc_financelab_ver04/`, `read_dates.py`, `read_dates_output.txt` | the two Checks and the tour of the dates on the Virtual Calculator (2.4.2, build 2026-09-09), its captures and tour script, and the reader that compares every date and price on them with `../round61/bond_reference_v1.py` at 50 digits: 22 readings, 0 failed |

Beta ver03's files stay where round 61 left them: its source and checked file are in git (`git show 6be5aad:candidates/FinanceLab_beta_ver03.txt`), and its verify script, `../verify_FinanceLab_beta_ver03.py`, runs again with that file put back in `candidates/`.

## What was found

- **The gate** found the new routine's first name, `fy12Dt`, untagged, because the fleet's tag check wants a capital letter after the prefix `fy`; it is `fyDtTw`.
- **The Virtual Calculator** showed, on the first file, that the form writes its number in Home's Standard format, which drops a last 0, and in M.DDYYYY or D.MMYYYY that 0 is the year's: 15.012010 (15 January 2010, D.MMYYYY) was "15.01201". The form is now shown in Fixed 6 (`HFormat := 1; HDigits := 6;` just before the INPUT, Standard and the reader's own digits just after it), and the second file's form showed 15.012010 and 12.312030 whole. Home's digit grouping left the decimals alone (4.282004).
- **The PC harness** could not read HDigits; `tools/prime_facts_v1.py`, fact 6, now gives a new harness the book's Home settings and HDigits 4 as a stand-in, so that a program may read them. What they do to a form is not modelled, so the six decimals are the Virtual Calculator's evidence only.
- **The verify script** found that its check of commas (D11) took the year of "28 Apr 2004" in the new refusal's box for a number of 1,000 without its comma; a year after a month's name is now a date's year in a box, as it already was on a page.
- **Roger merged beta ver03 at 16:20**, a minute after asking for the 12C's dates, while this change was being made on beta ver03's branch; so the change became beta ver04, built from the merged beta ver03, and beta ver03's records in `../round61/` stay as they were merged.

[Lessons Learned v7zzzd](../../docs/lessons-learned_v7zzzd.md) (rule 115) has the second and the third.

## Not yet done

- **A G1 and a G2.** FinanceLab has not run on either.
- Interest-rate conversion and depreciation (round 63), then forecasting, the order quantity and the break-even chart (round 64).
