# RTMLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/RTMLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/RTMLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The second new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

RTMLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

A demonstration of regression to the mean: things that are picked because they were extreme come back toward the average the next time, with no help at all.

- **The places.** Sixty made-up places have their crimes counted in two years. Each dot is one place: across is year 1, and up is year 2. The 10 places with the most crimes in year 1 are magenta, as if they had been picked for a crackdown. Nothing is done to them, and in year 2 their average is lower. A big orange dot shows their average, below the gray line of no change.
- **Two sliders**, moved with a finger. "Share that is chance" (0% to 100%) sets how much of the spread among the counts is luck. At 0% every place repeats its count, and no group falls. At 100% the picked places come all the way back to the average. "Places picked" runs from 5 to 30.
- **Best** picks the places with the fewest crimes instead, and they get worse in year 2.
- **Four help pages**: the trap; why it happens (level and luck); what to do about it (a comparison group chosen by chance), with Galton's paper of 1886; settings, Home and sources.
- **RM_VALS** in Home: {the share that is chance, the places picked, the picked places' two averages, the change, the two averages of all 60 places}.

## The numbers

- A place has a level t and two years' luck, e1 and e2. Its crimes in a year are 100 + 20 (√(1 − c) t + √c e), rounded, where c is the share that is chance.
- Before rounding, the two years have the correlation (1 − c). So a group keeps the share that is not chance of its distance from the average: half of it at 50%. The verify script checks this rule with 40,000 sets of places at each of five shares (kept: 1.000, 0.750, 0.500, 0.250 and 0.000, each within 0.01).
- The change on the screen is worked out from the two averages as the screen shows them, so the three numbers always agree.

## The source

Galton, F. (1886). Regression towards mediocrity in hereditary stature. *The Journal of the Anthropological Institute of Great Britain and Ireland, 15*, 246–263. What the help page says is from the Wikipedia article "Regression toward the mean"; I did not read the paper (`verify/round53/source_facts_RTMLab.json`).

## Credits

Written new. The helpers are FishLab's, and the normal numbers, the frame, the dots, the line and the sliders' tracks are ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_RTMLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2` and `screen_text_v1` find nothing.
- **`verify/verify_RTMLab_beta_ver01.py`**: 36 checks, 0 failed.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 13 captures (`verify/round53/vc_record_RTMLab.txt`). Every change on the pages is the difference of the two averages beside it, the orange dot lies on the side of the gray line that the page says, and no fault was found.

## Device checklist

1. Read the first page, then tap New a few times: the picked places fall almost every time.
2. **Drag the first slider with a finger** to 0% and to 100%.
3. Tap Best, then Worst.
4. Drag the second slider.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a drag feels smooth on a G1 is not known.
- The made-up example (places and their crimes) is Roger's to change.
