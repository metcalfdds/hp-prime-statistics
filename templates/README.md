# Templates

Two programs to start from. Neither is one of the 31 *Statisticles*, so neither is in the starter pack or the Prime Loader.

| File | What it is |
| --- | --- |
| [`HelloDice_v1.txt`](HelloDice_v1.txt) | The first program of the book's Appendix F ("A first program of your own"): two dice are rolled 600 times, and a bar is drawn for each sum. It is 28 lines, each with a comment that says what the line is for, and it keeps the fleet's rules in small: the pragma line first, the book's four Home settings set at the start, every name carrying the program's own prefix (`hd`), and a returned value. The book prints it line for line and names this file, so the file and the page can be compared. |
| [`HelloDice_v3.txt`](HelloDice_v3.txt) | HelloDice with three message boxes (23 December 2026, round 133): one before the dice are rolled, and two after the picture that say how to read the bars. The sentences are ChatGPT's. It is 33 lines; the dice, the counting, and the picture are those of v1 ([what v2 changed](../docs/changes/HelloDice_v2_CHANGES.md)). v3 (the same day, round 138) is v2 with one comment mended: the list of 12 zeros counts the eleven sums in places 2 to 12, and the comment said "one for each sum" ([what v3 changed](../docs/changes/HelloDice_v3_CHANGES.md)). v1 keeps the old comment, because the book prints it. A calculator holds one of the two, because both are named HelloDice. |
| [`TouchKit_template_v4.txt`](TouchKit_template_v4.txt) | The house touch-and-graphics kit as a starting point for a new program: drain, wait for a key or a tap, soft keys with "More" pages, hit boxes, and a draggable bar chart. v4 (23 December 2026, round 133) adds a page at the start and a page at the end, to be taken out or given sentences of your own ([what changed](../docs/changes/TouchKit_template_v4_CHANGES.md)). |

## HelloDice: what was tried, and where

- **On the Virtual Calculator 2.4.2 (build 2026-09-09), 28 November 2026.** The file was made into `HelloDice.hpprgm` with hp-prime-kit, copied into the calculator's folder, Checked ("No errors in the program") and run: the white screen, the title, the eleven blue bars with the sums under them, and, after a key, the list of 12 counts in a box with OK. The book's Figure F.3 is that screen. The same day the program's frame was made the way a student makes it: Program Catalog, New, the name, OK twice, which opens `EXPORT` with the name, `BEGIN`, an empty line and `END;`, with no pragma line, so the pragma line is one of the lines a student types.
- **The gate** (`tools/ppl_gate_v1e.py`): PASS. Its third tool takes a file's whole name for the entry point, and so remarks that there is no routine called `HelloDice_v1`; it says the same of every program of the fleet, whose files carry a version in their names too.
- **v2** passed the same Check on 23 December 2026; `verify/round133/calculator_check.md` says what was seen of it. **v3** passed it the same day and was started (`verify/round138/calculator_check.md`).
- **Not tried:** a G1 or a G2.

A program started from either template is the reader's own. Give every routine and every name in it a prefix of its own, because all the programs on a calculator share one pool of routine names (Lessons Learned, section 5).
