# MontyLab beta ver01: a new candidate (3 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/MontyLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/MontyLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 2, Chapters 4–6, because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The fourth of six games that show principles of statistics. Roger, 3 December 2026, 07:40: "Shoot--lets do them all".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) in December 2026.*

MontyLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Which book and chapter it belongs to is Roger's choice.

## What it is

The Monty Hall game. A car is behind one of three doors, and a goat is behind each of the other two. The student taps a door. The host, who knows where the car is, opens another door, always one with a goat, and asks whether the student wants to stay or switch to the last closed door. The student taps **Stay** or **Switch** (or taps the door), and every door opens.

- **Record**: the games that counted, how often staying won and how often switching won, each as a share and as a bar, with red marks at the exact chances (1/3 and 2/3).
- **Many**: 1,000 games at the start (10 to 10,000 with Set), each played both ways. A chart follows the share of games won so far, blue for switching and magenta for staying, with red dashes at the exact chances. The two lines settle at the dashes (the law of large numbers), and they are mirror images, because what staying loses, switching wins.
- **Settings** (Menu): the host who knows, or a host who guesses at random. The host who guesses shows the car 1 time in 3, and such a game does not count; in the games where he happens to show a goat, staying and switching each win 1 time in 2. Settings also has the number of doors (3 to 10; the host opens every other door but one, and switching wins (n − 1)/n) and a seed.
- **Six help pages**: the game; why switching wins; a host who guesses, and what that teaches about forensic evidence (what a finding means depends on how it was found); many games and the law of large numbers; the history; settings, Home and sources.
- **MH_VALS** in Home: {games that counted, stays, stays won, switches, switches won, games that did not count}. The program returns "MontyLab: 2 games; won staying 1 of 1, switching 0 of 1; see MH_VALS".

## The numbers

The verify script counts every car, pick and choice of the host as exact fractions, for 3 to 10 doors and both hosts. With the host who knows, staying wins 1/n and switching wins (n − 1)/n. With the host who guesses, he shows the car (n − 2)/n of the time; of the other games, staying wins 1/2 and switching wins 1/2.

## The history

The sources are recorded in `verify/round49/source_facts.json`.

- Steve Selvin of the School of Public Health, University of California, Berkeley, set the puzzle in two letters to *The American Statistician* in 1975, in 29(1) and 29(3). He used three boxes, one of which held the keys to a car, and Monty Hall, who knows where the keys are, opens an empty box. The answer: the chosen box keeps 1/3 and the other box has 2/3. The second letter, "On the Monty Hall problem," was the first to use that name.
- Tierney, J. (1991, July 21), "Behind Monty Hall's doors: Puzzle, debate and answer?", *The New York Times*, reports that:
  - Marilyn vos Savant answered "switch" in her column in *Parade* in September 1990;
  - she estimated 10,000 letters, most of them disagreeing with her, and close to 1,000 signed with a Ph.D.;
  - Monty Hall, the host of *Let's Make a Deal* from 1963 to 1990, played the game at his dining-room table and won four cars in 10 rounds staying and eight cars in 10 rounds switching.

The journal's pages were not seen, so no page numbers are given.

## Credits

Written new. The helpers are CoinLab's (round 48), word for word except for the prefix.

## Checks

**The gate**: PASS (`verify/round49/gate_MontyLab_beta_ver01.txt`). The other static checks:
- `case_scan_v3 --strict` finds nothing. The first draft had `mhMN` (the number of games for Many) beside `mhMn` (the minus sign); the first one is now `mhMK`.
- `fleet_names_v2` finds 0 collisions.
- `screen_text_v1` finds 0 places against the rules.

**`verify/verify_MontyLab_beta_ver01.py`**: 46 checks, 0 failed.
- **S**: static checks, with help pages 5 and 6 compared with `source_facts.json` and the helpers compared with CoinLab's.
- **A**: arithmetic.
  - The exact chances over every case, and `mhExact`.
  - The numbers on help pages 2 and 3.
  - `mhOther` and `mhHost`.
  - Ninety games through the routines, with every page worked out.
  - The doors as drawn, and a tap at every x from 0 to 319, for 3 to 10 doors.
  - The numbers on the closed doors.
  - Many games against the exact chances, with the chart's two lines mirror images about the middle.
- **B**: behaviour.
  - Every soft key and tap in each state.
  - Putting a game away from the menu.
  - Record with no game decided and with games.
  - Many: Set's Cancel, three refusals, and Esc in the middle.
  - Settings: Cancel on its menu and on its form, and three refusals.
  - The seed, the host who guesses, the menu, and the help pages.
  - MH_VALS and the returned line.
  - The pages at their widest numbers.
- **D**: layout.
- **Z**: the checked file.

**Two faults the checks found in drafts**:
- The labels of the chart's axis were taken from a list written straight into an expression, `{...}(i)`, which the harness does not run. They are now in a variable first.
- Every door's number used font 3, and on the narrow doors of 7 to 10 doors the knob stood on the "7" and the "10" on the Virtual Calculator. Neither the harness nor `text_overlap_v1` showed this, because the knob is a shape, not text. A narrow door now has its number in font 2 and no knob, and check A9 tests this.

**The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_MontyLab_beta_ver01_output.txt`).

**The Virtual Calculator 2.4.2**: 35 captures, recorded in `verify/round49/vc_record.txt`.
- The first file was Checked and toured. In three games and in ten games with the host who guesses, the doors read off the captures by `read_doors.py` agree with each page.
- The guessing host showed the car in four of the ten games.
- Many games:

  | Games | Host | Switching won | Staying won | Car shown |
  | --- | --- | --- | --- | --- |
  | 1,000 | knows | 69.1% | 30.9% | 0 |
  | 10,000 | knows | 66.9% | 33.1% | 0 |
  | 10,000 | guesses | 50.5% | 49.5% | 33.5% of games |
  | 10,000, with 10 doors | knows | 90.0% | 10.0% | 0 |

- The tour found the knob standing on the door numbers.
- The corrected file was Checked again, and that file was collected before anything ran. Then 7 and 10 doors and a 10-door game were toured, and the returned line showed in four lines.

## Device checklist

1. Game 1: **tap a door with a finger**. The host opens a goat door; then Stay or Switch.
2. Play twenty games, half staying and half switching, then open Record.
3. Many: **time 10,000 games on a G1**. On the Virtual Calculator, 1,000 games were on the screen within about 9 seconds.
4. Settings: try the host who guesses, then 10 doors.
5. The six help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Which book and chapter it belongs to is Roger's choice.
