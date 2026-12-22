# Round 102: the 17 lab web pages, checked by use

21 December 2026. Pull request #120 changed the wording of the Labs, and round 101 checked the ten changed calculator
programs. This round checks the web pages: the five of `cipherlab/` and the twelve of `math-theory-claude/`. Each page
was opened, read, used and measured in a real browser, at desktop, tablet and phone widths, in light and dark colours,
beside the same page as it was before #120.

## What was wrong, and what was done

**1. Four wording slips of #120.** "Probability" had been put where "chance" meant the cause, which left sentences that
mean nothing: "too far from 6/π² to be probability" (the EuclidLab page), "is what probability gives" (CipherLab4
notes), "even with no probability at all" (CipherLab5 notes), "another probability rejection" (PiDigitsLab notes).
They now say "random variation".

**2. Titles cut off on a phone.** On eleven Math Labs the first word of the title was wider than a narrow window: up to
485 pixels for PerfectNumberLab. The title now shrinks just enough to fit, and only where it used to be cut. Long links
in the reference lists wrap. (`phone_fix.py`)

**3. Text too faint to read.** Every page failed the contrast rule of WCAG 2.1 level AA (4.5 to 1) somewhere, mostly
white words on orange buttons. The shared colours are a little deeper now, and the ring that shows where the keyboard
is can be seen on white. No chart colour changed. (`contrast_fix.py`, which lists each colour and its contrast)

**4. Charts drawn in plain black.** Six pages gave their charts a colour in a form, `light-dark(...)`, that a style
sheet reads but a canvas often does not. In Chrome 156 the Venn diagrams of LogicLab were solid black boxes, and the
charts of PiDigitsLab, PrimeRaceLab, GoldbachLab and the last CipherLab page had lost their colours; PrimeSpiralLab
lost one. They now ask the browser for the finished colour first, as the other eleven pages always did.
(`colour_fix.py`)

The automatic tests could not see number 4, because they run in Chromium 161, which does read that form. It was found
by looking at the pages in another browser. `pages_colours.js` now looks for the fault itself.

## The checks, and how to run them

They need Node with Playwright, and Python 3. Run them from the top of the repository.

| Script | What it asks |
|---|---|
| `node verify/round102/pages_walk.js 266ae8e` | Every button and list of every page used, before and now: any error, any difference that no changed word explains, anything cut off? |
| `node verify/round102/pages_layout.js e56cb61` | Is the title whole at every width from 240 to 1920 pixels, and is every other layout unchanged? |
| `node verify/round102/pages_phone.js e56cb61 new` | Does any text run off a phone's screen? |
| `node verify/round102/pages_axe.js` | What does axe-core find (WCAG 2.0 and 2.1, levels A and AA), light and dark? |
| `node verify/round102/pages_colours.js` | Does a page give a canvas a colour that some browsers cannot read? |
| `python verify/round102/web_words_only.py` | Did #120 change only words in the pages? |

`pages_kit.js` holds what they share. 266ae8e is main before #120; e56cb61 is the pages as #120 left them.
