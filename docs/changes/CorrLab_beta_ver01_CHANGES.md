# CorrLab beta ver01: a new candidate (5 December 2026)

*The sixth of six games that show principles of statistics. Roger, 3 December 2026, 07:40: "Shoot--lets do them all"; 5 December 2026, 17:47: "please go ahead with the correlation game".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

CorrLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Which book and chapter it belongs to is Roger's choice.

## What it is

Guess the correlation. A plot shows 30 points. The correlation, r, is a number from −1 to 1 that says how closely the points follow a straight line: the sign says uphill or downhill, and the size says how closely. The student sets a guess of r on a slider, by a drag or a tap of a finger, and taps **OK**. The plot then shows its own r, its line of best fit in magenta, and r squared, and the student earns 100 points, less 2 points for each 0.01 that the guess is off.

- **The slider.** A finger sets the guess, and the guess follows the finger while it moves. The + and − keys move the guess by 0.01, and the Left and Right keys by 0.05.
- **Zoom** draws the same points at half the size. Cleveland, Diaconis, and McGill (1982) found that people judge the same points to be more closely tied when the points are drawn smaller in the frame, and the student can see whether that happens to them.
- **Record**: the plots guessed, the points, the average miss, the guesses within 0.05 and within 0.10 of r, and a chart with one dot for each plot: across is the plot's r, and up is the guess. A dot on the diagonal line is a perfect guess.
- **Many**: 500 plots of 30 points at the start, all from one population whose r is 0.60 (Set: an r from −0.95 to 0.95, 5 to 100 points, 20 to 2,000 plots). A chart shows the r of every plot. The plots do not agree, because each plot is a sample. Two magenta lines show where about 95% of the r's should fall, by Fisher's z, and the page counts how many did.
- **Settings** (Menu): plots whose r runs from 0 to 1 only, or from −1 to 1; 10 to 100 points in a plot; and a seed.
- **Six help pages**: the game; what r says; what r does not say (a curve, one far point, correlation is not causation, and the eye); many plots; the history; settings, Home and sources.
- **CR_VALS** in Home: {plots guessed, points, the sum of the misses, guesses within 0.05, guesses within 0.10}. The program returns "CorrLab: 5 plots; 62 points; average miss 0.84; see CR_VALS".

## The numbers

- Each point is x = z₁ and y = ρ z₁ + √(1 − ρ²) z₂, where z₁ and z₂ are independent standard normal numbers and ρ is the population's correlation, picked at random from −0.95 to 0.95 in steps of 0.01. The number to guess is the r of the plot's own points, rounded to two decimals.
- The normal numbers come from the polar method, which needs no sine and no cosine, so the calculator's angle setting does not matter.
- r is worked out from the deviations from the two means in a second pass, as the fleet's rule asks.
- Fisher's z is half of the natural logarithm of (1 + r)/(1 − r). The two limits are the r's whose z's lie 1.96/√(n − 3) below and above the population's z. The verify script measured the share of r's between the limits by simulation for 35 settings: from 94.9% to 95.7%. So the pages say "about 95%".

## The history

The sources are recorded in `verify/round52/source_facts.json`, with what was read and what was not.

- Galton, F. (1888). Co-relations and their measurement, chiefly from anthropometric data. *Proceedings of the Royal Society of London, 45*, 135–145. The paper's text was read. It was received on 5 December 1888. Galton had measured adult males at his anthropometric laboratory at South Kensington; for stature and cubit he found r = 0.8; and he wrote that the results had interest for Bertillon's system of anthropometric identification.
- Cleveland, W. S., Diaconis, P., & McGill, R. (1982). Variables on scatterplots look more highly correlated when the scales are increased. *Science, 216*(4550), 1138–1141. The abstract was read, not the article.
- Fisher, R. A. (1921). On the "probable error" of a coefficient of correlation deduced from a small sample. *Metron, 1*, 3–32. Only the citation was read, in the catalogue of the University of Adelaide. The help page gives the formula and does not say what the paper says.
- Wagih, O. (2016). *Guess the Correlation* (a web game). What is said of it is from the Wikipedia article on the game; the game's own page was not reached.

Help page 5 says that a tie like the one that Galton measured is why a person's height can be estimated from the length of a bone. That sentence has no source in `source_facts.json`; it is general knowledge of forensic anthropology, and Roger can strike it or keep it.

## Credits

Written new. The idea of the game is Wagih's; none of its code or pictures was seen or used. The helpers are FishLab's (round 51), word for word except for the prefix.

## Checks

**The gate**: PASS (`verify/round52/gate_CorrLab_beta_ver01.txt`). The other static checks:
- `case_scan_v3 --strict` finds nothing.
- `fleet_names_v2` finds 0 collisions.
- `screen_text_v1` finds 0 places against the rules.

**`verify/verify_CorrLab_beta_ver01.py`**: 48 checks, 0 failed.
- **S**: static checks, with help pages 3, 5 and 6 compared with `source_facts.json` and the helpers compared with FishLab's.
- **A**: arithmetic.
  - `gqCorr` against NumPy and SciPy for 300 samples, a third of them a million away from 0.
  - The normal numbers and the samples against an exact replica that draws the same random numbers, and against the normal distribution.
  - 600 new plots against the replica.
  - The points, and the slider at every pixel.
  - Sixty plots through the routines, with every page and the record worked out, and the record's chart dot by dot.
  - The plot as drawn: every point at its pixel, and the line of best fit on the line that `gqCorr` found.
  - The numbers of the help pages.
  - Many plots against 400,000 samples drawn by NumPy.
  - "About 95%" for every setting.
- **B**: behaviour.
  - Every soft key, key and tap in each state.
  - The slider by a tap and by a drag.
  - Putting a plot away from the menu.
  - Record with no plot and with plots.
  - Many: Set's Cancel, six refusals, and Esc in the middle.
  - Settings: Cancel on its menu and on its form, and six refusals.
  - The seed, the menu, and the help pages.
  - CR_VALS and the returned line.
  - The pages at their widest numbers.
- **D**: layout.
- **Z**: the checked file.

**Three faults the checks found in drafts**:
- A local was named `reM` and a parameter `caS`, which the calculator reads as its own REM and CAS. The gate found both.
- The file's variables `gqX`, `gqN` and `gqG` were spelled like words of four other programs. Check S7 found them, and they are now `gqPX`, `gqPN` and `gqGs`.
- My first check of the slider said that every guess has a pixel of its own. That is true for guesses from 0 to 1 (101 guesses on 151 pixels) and false for guesses from −1 to 1 (201 guesses on 151 pixels), where a finger sets the guess to within 0.01 and the + and − keys do the rest. The program was right and the check was wrong; the check now says what is true.

**The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_CorrLab_beta_ver01_output.txt`).

**The Virtual Calculator 2.4.2**: 28 captures, recorded in `verify/round52/vc_record.txt`.
- The file was Checked ("No errors in the program") and collected before anything ran.
- A tap, a drag and the four keys set the guess as the program's arithmetic says.
- Six plots were guessed. `read_plot.py` read each plot's points off its capture, and the r of the pixels agrees with the r that the page shows:

  | The page's r | r of the pixels |
  | --- | --- |
  | −0.66 | −0.657 |
  | 0.13 | 0.138 |
  | −0.10 | −0.098 |
  | 0.84 | 0.834 |
  | −0.29 | −0.288 |
  | 0.09 (100 points) | 0.095 |

- Many plots:

  | Plots | Points | Population's r | The r's ran | Average | Between Fisher's limits |
  | --- | --- | --- | --- | --- | --- |
  | 500 | 30 | 0.60 | 0.16 to 0.86 | 0.60 | 472 of 500 (94.4%) |
  | 200 | 10 | 0.00 | −0.78 to 0.82 | −0.05 | 193 of 200 (96.5%) |

- The six help pages, the two forms, the two menus and the returned line were captured. No fault was found.

## Device checklist

1. Plot 1: **drag the slider with a finger**, and see that the big green number follows the finger. Tap OK.
2. Try the + and − keys and the Left and Right keys before OK.
3. Tap Zoom on a finished plot, twice.
4. Guess ten plots, then open Record.
5. Many: **time 500 plots of 30 points on a G1**. The tour on the Virtual Calculator did not time them. Then Set: 10 points, and 100 points.
6. Settings: r from 0 to 1 only, with 100 points.
7. The six help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Whether a drag feels smooth on a G1 is not known: every move of the finger draws the whole page again.
- Which book and chapter it belongs to is Roger's choice.
