# Round 83: ChaosLab beta ver03, whose page of bars keeps each percent clear of its black line (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Round 82's tour on the Virtual Calculator looked at the new words of ChaosLab beta ver02 and showed a fault of layout on the page of bars: a black line ran through a bar's percent ("31.5%" under the line at 33.3%). The page drew a percent 13 pixels above the top of its bar and drew the black line of the corner's probability afterwards, so the two met whenever a bar ended 6 to 14 pixels under its line, which happens often in the first few thousand moves (at 1,000 moves on the triangle, to about one bar in seven). The code was beta ver01's.

Beta ver03 mends it: when a bar ends 3 to 16 pixels under its line, the percent stands above the line. Two more locals and three statements in `kgShares`; no word, number or key changed. `docs/changes/ChaosLab_beta_ver03_CHANGES.md` has the lines.

## The files

| File | What it is |
| --- | --- |
| `make_round83.py` | the build: beta ver03 from beta ver02 (round 82's commit) by exact, counted replacements |
| `gate_ChaosLab_beta_ver03.txt` | the gate: PASS, the kit's lint 0 errors |
| `make_verify_ver03.py`, `part_L.py.txt`, `../verify_ChaosLab_beta_ver03.py` and its output | the verify script, written from beta ver02's with a part L new: 52 checks, 0 failed |
| `monkey_ChaosLab_beta_ver03.txt` | the monkey test: 1,000 runs, all OK |
| `check_log.txt`, `make_checked_zip_output.txt` | the Check on the Virtual Calculator, and the zip of the Checked file, which is beside the program |
| `vc_tour.py`, `vc_tour_output.txt`, `vc/`, `read_bars.py`, `read_bars_output.txt`, `vc_record_r83.txt` | the tour of the page of bars on the Virtual Calculator, and the reading of its captures pixel by pixel |
| `make_docs_r83.py` | this README, the record, the change note, the edits of four documents and Lessons Learned v7zzzq |

## What was checked, and what was found

- **In the harness (part L).** The page of bars was drawn for every proportion of the first bar from 0 to 100% in 600 steps on five rules, 13,222 bars: every percent keeps at least 2 rows clear of its line and ends above its own bar; 4,049 percents are lifted above the line, and the other 9,173 stand where beta ver02 drew them. Beta ver02, through the same sweep, has the line through the percent in 2,601 bars.
- **On the Virtual Calculator.** Checked ("No errors in the program"), then 7 captures of the page of bars, 24 bars: none has a line within 2 rows of its percent, and 6 percents stand above their lines (`read_bars_output.txt`).
- **Everything else is beta ver02's.** The script's other checks are beta ver02's and pass; the five other showcase scripts were run again and pass.

## What this taught

The layout check of a verify script compares texts with texts. It does not see a line drawn through a text, and no check of rounds 77 or 82 asked whether a percent and its line could meet. Lessons Learned v7zzzq has the rule (158): where a page draws a label beside a mark whose place depends on the data, sweep the data and ask that the label's ink and the mark keep apart; and measure where a text's ink is on a capture of the calculator (a text of font 1 drawn at y has its ink in rows y to y + 7).

## Not yet done

No G1 or G2 has run beta ver03.
