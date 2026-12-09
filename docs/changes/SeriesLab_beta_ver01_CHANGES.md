# SeriesLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/SeriesLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/SeriesLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The fourth new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

SeriesLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

An interrupted time series: a long record of counts, broken at the month a program began. The page shows 48 months of made-up counts of a crime. The months before the program are blue dots, and the months from the program on are magenta dots.

- **The question.** The counts after the program are lower than the counts before. How much of that change is a trend that was already under way, and how much is a jump at the month the program began?
- **Two sliders**, moved with a finger, set the trend (from −1.0 to +1.0 counts a month) and the program's real effect (from −30 to +30).
- **The red line** is the month the program began. A finger drags it on the plot to any month from 7 to 42.
- **The orange line** is one straight line through all 48 months that is allowed one jump at the red line.
- **Three numbers**: the change (the average after, less the average before), the trend's part of that change, and the jump. The last line of the page gives the truth, which is the real effect that the second slider set.
- **At the start** the trend is −0.5 a month and the real effect is 0. The average after is about 12 lower than the average before, and the program did nothing.
- **Four help pages**: before and after; the three numbers; things to try, and what the design cannot do; settings, Home, and sources.
- **IT_VALS** in Home: {the trend, the real effect, the month, the average before, the average after, the change, the trend's part, the jump}.

## The numbers

- The count of month m is 100 + (trend)(m − 24.5) + (effect, from the program's month on) + 4z, rounded to a whole number, where z is a standard normal number. The random numbers stay the same while the sliders and the red line move, so a student sees the same counts split at another month.
- The jump is the least-squares fit of count = a + (slope)(month) + (jump, from the program's month on). The verify script compares it with NumPy's least squares.
- The change is exactly the jump plus 24 months of slope, wherever the red line is, because the middle of the months after is always 24 months later than the middle of the months before. The page shows the change and the jump with one decimal, and the trend's part as their difference, so the three numbers always add up.
- The jump is an estimate, and it strays from the truth. Over 200 starts with the program in month 25 the average miss was −0.2 and the largest was 7.0. On the Virtual Calculator, with the program in month 13, the jump was 6 counts away from the truth. Help page 2 says that the jump is near the truth and not exactly on it, and sends the student to New.

## The source

Bachman, R. D., & Schutt, R. K. (2024). *The practice of research in criminology and criminal justice* (8th ed.). SAGE. The plan places the interrupted time series with this book's chapter on experimental designs. I did not open the book again for this program, and the program quotes nothing from it.

## Credits

Written new. The helpers are FishLab's, and the normal numbers and the sliders' tracks are ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_SeriesLab_beta_ver01.txt`). `case_scan_v3 --strict` and `fleet_names_v2` find nothing.
- **`verify/verify_SeriesLab_beta_ver01.py`**: 37 checks, 0 failed, with the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 16 captures (`verify/round53/vc_record_SeriesLab.txt`). Both sliders and the red line followed the finger. Read off the captures by `verify/round53/read_series.py`, every month has one dot of the right color, the orange pixels are within 1.8 pixels of a fit to the dots, and the jump as a share of the change agrees with the page's numbers on each of eight pages. No fault was found.

## Device checklist

1. **Drag each slider with a finger**, and drag the red line across the plot.
2. Set a trend of 0 and a real effect of −15, and compare the change with the jump.
3. Set a trend of +0.5 and a real effect of −12, and see the change near 0.
4. Tap New several times, and watch how far the jump strays from the truth.
5. Menu, Back to the start; the four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a drag feels smooth on a G1 is not known.
- **No season.** The plan describes SeriesLab "with the trend and the season taken into account". This version has a trend and no season. A season could be a third slider in a later version, if Roger wants it.
- The noise (a standard deviation of 4 counts) is my choice. With less noise the jump would stay closer to the truth.
