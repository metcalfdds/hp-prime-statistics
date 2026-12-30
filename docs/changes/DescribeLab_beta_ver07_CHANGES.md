# DescribeLab_beta_ver07: changes (29 December 2026)

Round 148: clear instructions on every screen. Everything in the note of beta ver06 still holds, except where a line here says otherwise.

## Why

Roger, on 29 December 2026, of TippettLab's chart, whose lines said "Drag the red line or press Left and Right. Tap LR= to type an LR": "this is too cryptic--'Press Left or Right' WHAT? hands? buttons? arrows? ... you need to fix ALL the ... screens so it is CLEAR what to do".

## What changed

Every line of a screen that tells a student what to press, tap, drag or type now is a whole sentence. It begins with what to do, it names the thing as a student sees it (the arrow keys, the Enter and Esc keys, a button by the word on it), and it says what happens. The line at the bottom of a form and a refusal say what to type. The 34 texts below changed (a "…" stands where the program puts in a number or a sign, or where a line of the screen is made of two texts). The first activity on the opening page names the button to tap, the line of the menu to choose, or the thing to drag. No calculation and no key was changed.

| What the screen said | What it says now |
|---|---|
| `.  +/- = width,   …  = start.` | `.  Press the + or − key for another width.` |
| `:   …  moves down the table.` | `.  The down arrow key shows more.` |
| `Tap a row, or  … , to read its class.` | `Tap a row, or press the up or down arrow key, to read its class.` |
| `Tap a bar, or  … , to read its class.` | `Tap a bar, or press the up or down arrow key, to read its class.` |
| `Drag up or down, or  … , to move the red marker.` | `Drag up or down, or press an arrow key, to move the red line.` |
| `Tap a row twice, or Enter, to see it worked out from the table.` | `Tap a row twice, or press Enter, to see it worked out.` |
| `Tap a row twice, or Enter, to see it worked out.` | `Tap a row twice, or press Enter, to see it worked out.` |
| `No wider class is needed, as the arrows can put every value in one.` | `No wider class is needed: arrow keys can put them all in one.` |
| `A table's marks fix its classes, so the arrows leave them alone.` | `A table's marks fix its classes, so arrow keys do nothing here.` |
| `Classes one unit wide have just one start, so the arrows stay put.` | `Classes one unit wide have one start: arrow keys do nothing.` |
| `Tap or any key = back to the statistics` | `Press any key or tap the screen to go back to the statistics.` |
| `Table = the frequency table.  Histo = the histogram and` | `Table shows the frequency table, Histo the histogram and` |
| `the frequency polygon.  Ogive = the ogive, for reading` | `the frequency polygon, Ogive the ogive, for reading` |
| `percentiles.  Stats = the statistics, and their work.` | `percentiles, and Stats the statistics and their work.` |
| `Data = the Rossi data, your own list, or your own table.` | `Data has the Rossi data, your own list, or your own table.` |
| `+ and` | `The + and` |
| `= wider or narrower classes, and the left and` | `keys make classes wider or narrower.  Left and` |
| `right arrows move where they start.  Up and down pick a` | `right arrow keys move their start.  Up and down pick a` |
| `Menu: the classes typed, Sturges' rule, a percent for the` | `The menu has classes you type, Sturges' rule, a percent for` |
| `ogive, Help and Quit.  Esc leaves DescribeLab.` | `the ogive, Help and Quit.  Press Esc to leave DescribeLab.` |
| `the left and right arrows move the start.` | `the left and right arrow keys move the start.` |
| `Tap a row, or press the up and down arrows, to read a` | `Tap a row, or press the up or down arrow key, to read a` |
| `table moves with the arrows.  A column that does not fit` | `table moves with those keys.  A column that does not fit` |
| `Same data, different pictures: press + and` | `Same data, different pictures: press the + and` |
| `and watch` | `keys and watch` |
| `Tap a bar, or press the up and down arrows, to read it.` | `Tap a bar, or press the up or down arrow key, to read it.` |
| `Drag a finger up or down the plot, or press the up and` | `Drag a finger up or down the plot, or press the up or` |
| `down arrows, to move the red marker; Menu types a percent.` | `down arrow key, to move the red marker.  Menu types a percent.` |
| `/9, tap or key = next page, Esc = back` | `Page  …  of 9.  Tap the screen to go on.  Press Esc to go back.` |
| `Any key or tap = Help pages, Esc = back` | `Tap the screen for more help, or press Esc to go back.` |
| `Tap Data and choose Rossi: prior convictions.` | `Tap the Data button, and choose Rossi: prior` |
| `Open Table.` | `convictions. Tap Table to read the counts.` |
| `Then view the same counts in Histo.` | `Then tap Histo to see the same counts as a histogram.` |
| `Any key or tap = start` | `Press any key or tap the screen to start.` |

## Checks

- `verify/standard/tests/test_DescribeLab.py`: 90 checks, 0 failed.
- Every saved test: 132 tests, 12,263 checks, 0 failed (`verify/round148/all_tests_output.txt`).
- `verify/round148/build.py` measured every new line in the calculator's letter widths: each fits its place. `verify/round148/pages.py` did the same for the texts that run over several lines of code.
- `tools/clear_words_v1.py` finds no instruction in the old short form.
- The gate, the case scan and the screen-text check give this file what they gave beta ver06 (`verify/round148/static_checks_output.txt`).
- Random use, 20 sessions of 120 keys and taps: this file and beta ver06 end every session the same way (`verify/round148/random_use_output.txt`).
- The Virtual Calculator, on a clean calculator: Check says "No errors in the program", and the first three screens after Run were looked at (`verify/round148/calculator_check.md`). Not tried on a G1 or a G2.
