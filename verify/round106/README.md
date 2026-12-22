# Round 106: the 17 lab web pages, used as a student uses them

21 December 2026. Round 102 looked at the web pages of the Labs (the five of `cipherlab/`, the twelve of
`math-theory-claude/`) and mended four things on all of them; round 103 gave them one heading plan, with a guide and
numbered steps for every tool. This round used each page the way a student does: read it, followed it, typed right and
wrong things into it, on a desk, a tablet and a phone, with a mouse, a finger and a keyboard, in light and dark
colors, and worked its numbers out again elsewhere. No calculator program changed.

Each page had five readers. The first looked for faults. When they were mended, a second tried to prove the mends
wrong; that reader took 18 of 202 apart and found new faults besides. A third looked at the pages with everything put
in. A fourth followed every numbered step of round 103 to the letter, and found about 190 places where a step, a
sentence or the page behind it was not right. The fifth looked at all of that together: it used the mends that touch
each other side by side, and found 50 more things, two of them serious. An amount such as US$1,234.56 in a pasted list
was cut at its comma (FirstDigitLab), and on a small phone a button of EuclidLab slid away from the finger, with
another one in its place.

## What was wrong, and what was done

**1. Pages with a blank top in an older browser.** The pages write their colors as pairs, `light-dark(...)`, which
browsers from before the spring of 2024 do not know: an iPad that stays at iOS 16, Windows 7, some school Chromebooks.
There the dark band behind every title was missing, and the title, the introduction and the first boxes were white on
white, on all 17 pages. The page now writes the colors out for such a browser, and looks the same there to the pixel
(`page_fixes.py`, 12; `pages_old.js` imitates such a browser).

**2. Steps that could not be read or followed.** The lists of steps of round 103 used a style name that three pages
had already given to something else. On LogicLab the first five steps were white on white and had no numbers; on
EuclidLab and FirstDigitLab the names of the buttons were dark orange on dark blue. The lists have a style of their
own now. (`page_fixes.py`, 16)

Followed to the letter, many a step did not lead where it said. The keys of LogicLab wrote behind the statement that
already stood in the box, so the first step ended in an error message. A typed number is taken in when Enter is
pressed or the box is left, and on four pages no step said so: whoever typed 5000 and looked at the chart read the
numbers of 100,000. Steps of PrimeSpiralLab and LogicLab had the student switch on what was on already, and so
switched it off. EuclidLab's step named a button that was not there at that moment, TwinPrimeLab's a box "at the top
of the page" that stands two screens down, and Enigma's third step wiped out what the first had asked for. The steps
now say what happens; where the page was in the wrong, the page was changed.

**3. What was wrong on single pages.** 569 mends, each with its reason and its exact old and new text, are in
`page_fixes.json`; `python verify/round106/page_fixes.py --list` prints them. The ones that mattered most:

- LogicLab: choosing Cesare showed Celarent; ten of the 24 named syllogisms did this. The verdict of a truth table
  stayed on the page beside the message that the statement could not be read. In dark colors the key to the 256
  squares was the wrong way round. A screen reader spoke its keys as "right arrow" or "up tack", now as "If then",
  "False".
- TwinPrimeLab: "Next twin pair" jumped over 109 pairs on the way to 1,000,000; the proportion of primes in a pair
  counted the prime 5 twice (64.0% up to 100, where 60.0% is right); numbers in the grid lost their last digits.
- PiDigitsLab: "Passing five tests means only that these five patterns are absent" is false. A test that is passed has
  found no clear pattern; that is all.
- PrimeSpiralLab: the main spiral was a dot-sized picture in a card eight times as wide; a sentence said that every
  quadratic beats the random guess, which is false for many.
- PrimeRaceLab: a sentence on why the bias is there did not give what it claimed; after typing a number, 16 of 22
  presses on a button were lost.
- RiemannLab: on wide stretches the curve missed many of the zeros that it was drawn to show; a close pair of zeros at
  the end of a stretch was not found; the page promised that its orange curve climbs the stairs, and it stops a little
  short; the name of a chosen button was black on black.
- EuclidLab: 12 and 18 in lowest terms came out as 3/2.
- GoldbachLab: the estimate was off in its last digit for about one number in six; Play took 53 minutes for 2,000,000;
  a pointer on a dot of the comet mostly read another dot, because only its place from left to right counted.
- PvsNPLab: the map was stretched, so that the shortest tour did not look shortest. The guide said that a proposed
  shortest tour is quick to check; only its length is.
- FirstDigitLab: "a large p-value means the first digits fit Benford's Law" is false. It means that the test found no
  clear misfit, and with few numbers even made-up amounts often pass.
- PerfectNumberLab: a chain "that keeps growing has not been shown to end" was said of the chain from 840, which is
  known to come down to 1.
- CipherLab3: another time limit rewrote a race that was over. CipherLab5: the address that the page itself copies was
  refused by its own box. CipherLab2: two tables hid the last digits of their numbers on a tablet.

**4. What several pages shared.** `page_fixes.py` does these on every page that needs them, and its head explains
each:

- After the Back button the controls of seven pages did not match what the page showed.
- On a phone, a finger that landed on a chart could not scroll the page (11 pages).
- A chart that a mouse can read can now be read by one tap and by the arrow keys, and a screen reader speaks the
  reading (19 charts).
- A line under a chart went on describing the old chart after a new number was chosen (eight pages).
- Boxes that scroll can be reached with the keyboard and have names; messages about a wrong entry are spoken; a chosen
  button says that it is chosen.
- Sentences that name a color ("dark", "black") were false in the dark colors on five pages.
- When the server of the web font did not answer, a page stayed blank until the browser gave up. It now waits two and
  a half seconds and goes on without that font.
- On paper the title and the introduction came out pale gray; the band behind them is now printed.
- Eleven pages still held a small script from the preview they were first built in. It did nothing here, and is gone.

**5. The pages around them.** The Math Labs page shows the twelve Labs in frames, on a small phone only 248 pixels
wide: there the ends of lines were cut off, and in a browser that loads closed frames at once LogicLab stopped with an
error. The Math Labs page and the program index ran off a phone's screen, the index by up to 133 pixels, because long
program names could not break (`tools/make_site_pages_v1.py`, which writes both). Nine small labels on the front page
were too faint. Every link of the site leads to a file that is there; of the links in the reference lists one was dead
(CollatzLab's, to the 1985 paper by Lagarias) and now goes to the paper's DOI. The references were compared with the
publishers' records.

## The programs

The calculator programs were not touched. Where a program says what its page no longer says, it was only written down:
`program_lines.md` lists 87 lines, with the reason for each. (Five programs were rewritten in round 104, pull
request #124. The list has been compared with their new versions.)

## The checks, and how to run them

They need Node with Playwright and axe-core, and Python 3. Run them from the top of the repository. "Before" is the
site as pull requests #123 and #124 left it (the pages of b226b84), measured with these same scripts. What each
printed for the pages as they are now is in the file `NAME_output.txt` beside it. They take the place of the scripts
of the same names in `verify/round102/`.

| Script | What it asks | Before | Now |
|---|---|---|---|
| `pages_axe.js` | What does axe-core find (WCAG 2.0 and 2.1, A and AA), as opened, with messages showing, after every button? | 69 of 110 runs broke a rule | none |
| `pages_ink.js` | Are the words drawn inside the charts dark or light enough? | 17 kinds of words not | all |
| `pages_colours.js` | Does a page give a canvas a color that some browsers cannot read? | none, since round 102 | none |
| `pages_walk.js b226b84` | Every button and list of every page used, before and now: any error, any difference that no change explains, anything cut off? | | no error |
| `pages_layout.js b226b84` | Is the title whole at every width from 240 to 1920 pixels, also beside a scroll bar? | whole, since round 102 | whole |
| `pages_phone.js b226b84 new` | Does any text run off the screen, from 248 to 430 pixels? | 11 of 17 pages, at 248 | none |
| `pages_touch.js` | Can a finger that starts on a chart scroll the page? | 37 of 70 charts not | all |
| `pages_keys.js` | Can every chart that a mouse can read be read by the keyboard and by one tap? | none of 19 | all 19 |
| `pages_press.js` | Is a press on a button ever lost right after typing? | 43 of 1,541 | none |
| `pages_back.js` | After Back, do the controls say what the page shows? | 7 of 17 pages not | all |
| `pages_font.js` | When the web font comes late, do the charts end up in it? | 3 of 17 pages not | all |
| `pages_fit.js` | Does every label fit inside its button or box? | 4 not | all |
| `pages_pressed.js` | Does a chosen button look different from its neighbors? | 2 of 58 not | all |
| `pages_old.js` | Does a browser from before 2024 show a page as a new one does? | none of 17 pages | all, to the pixel |
| `pages_tab.js` | Does the Tab key reach every control, in order and in sight? | 11 of 34 walks not | all |
| `pages_fuzz.js new 3 200` | Nonsense in random order, 20,400 steps: any error, freeze, NaN, empty chart, anything too wide? | 2 finds in 10,200 | none |
| `site_pages.js` | The front page, the two lists, the starter pack and the loaders: do they fit a phone, break a rule, or wait for the font? | the index off by up to 133 px, nine labels too faint | none |
| `site_frames.js` | Each Math Lab in its frame on the Math Labs page: does it work, is all of it drawn, does anything stick out? | LogicLab could stop with an error | all work |

`pages_kit.js` holds what the scripts share. `pages_walk.js` still names three kinds of difference that are meant:
buttons that no longer change their words, and the tiles of PvsNPLab's second panel, which looked like buttons and are
none. `title_width.js` measures the longest word of each title, which is what the sizes of the titles on a phone go
by.

## What was not tried

Safari, a real phone or tablet, a real older browser, and a screen reader in use. The scripts run in Chromium 161; the
pages were also looked at in Chrome 156. The two loaders still wait for the server of their web font; that is noted
for their next version.
