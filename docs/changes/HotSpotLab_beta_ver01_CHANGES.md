# HotSpotLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/HotSpotLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/HotSpotLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The seventh new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

HotSpotLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

Crime hot spots, and what chance alone does. A hot spot is a small area with far more crime than the area around it.

- **The map.** Seventy-two burglaries are dots on the map of a made-up city. A grid of 36 squares counts them, and a square with more dots has a darker color. The mean is 2 dots a square. The busiest square has a red edge.
- **At the start every dot fell by chance alone.** The squares are still not even: some are empty, and one has 5, 6, or more dots.
- **A slider**, moved with a finger, moves from 0 to 50 of the dots into three hot spots. The other dots stay where chance put them.
- **Three numbers**: the dots in the busiest square, the empty squares, and variance / mean (the variance of the 36 counts divided by their mean, which is near 1 when dots fall by chance and rises above 1 with hot spots).
- **Many**: a second page. The program draws 200 maps of 72 dots with no hot spots, and a bar chart shows how many of the 200 maps had a busiest square of 3 dots, of 4 dots, and so on. A red bar marks where the student's map stands. Two lines say how many of the 200 maps were as high as the student's map on the busiest square and on variance / mean.
- **Four help pages**: hot spots, or chance; the numbers and the slider; many maps; settings, Home, and sources.
- **HS_VALS** in Home: {the dots in hot spots, the dots in the busiest square, the empty squares, variance / mean, and the two counts of the 200 maps}.

## The numbers

- In 400,000 maps drawn with NumPy, where every dot fell by chance, the busiest square had 6 dots or more (three times the mean) in 44.6% of the maps, 7 or more in 13.4%, 8 or more in 3.1%, and 9 or more in 0.6%. Help page 1 says "nearly half of all maps" for the first number.
- Variance / mean is exactly 1 on average when every dot falls by chance, because the sum of (count − 2)² has the expected value 72 × 35 / 36 = 70.
- The program's own 200 maps, pooled over 20 draws, fit those chances (chi-square p above 0.001), and every list is that of an exact replica that uses the same random numbers.
- The page gives no verdict. Its last line says that fewer than 10 of 200 maps (5%) is a sign of real hot spots.

## The source

Bachman and Schutt (2024) is the textbook that the plan follows. I did not open it for this program, and nothing is quoted from it. Help page 3 says that real crime analysts use finer methods than a grid, and it names none of them.

## Credits

Written new. The helpers are FishLab's, and the normal numbers and the slider's track are ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_HotSpotLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_HotSpotLab_beta_ver01.py`**: 39 checks, 0 failed, with the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 18 captures (`verify/round53/vc_record_HotSpotLab.txt`). The slider's dots followed the finger. The 200 maps were drawn in about 3 seconds. Read off the captures by `verify/round53/read_map.py`, the white squares are as many as the page's "Empty squares", the red edge is on the square with the most dots, and the bars have the heights that their counts give. No fault was found.

## Device checklist

1. **Drag the slider with a finger**, and watch dots move into the hot spots.
2. Tap New several times with the slider at 0, and read the busiest square each time.
3. **Tap Many, and time it.** The 200 maps took about 3 seconds on the Virtual Calculator. A G1 is slower, and how long it takes is not known.
4. Again; Map; the Esc key on the page of the 200 maps.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. The time that the 200 maps take on a G1 is not known. If it is too long, the number of maps can be lowered.
- The plan says that the student "taps to scatter new random points, and compares how much the random points cluster by chance". The slider for the hot spots is an addition of mine to the plan.
- The grid is fixed at 6 by 6 squares. Help page 3 says that another grid can change the answer.
