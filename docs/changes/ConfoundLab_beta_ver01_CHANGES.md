# ConfoundLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/ConfoundLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/ConfoundLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The first new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

ConfoundLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

A demonstration of a third variable, which is also called a confounder: something that moves both of the things a study looks at.

- **The towns.** Sixty made-up towns have more crimes where they have more police officers (r = 0.74 at the start). The student taps **Hold**. The towns are then colored by their size (small, medium, large), and inside towns of one size the tie is gone (r = 0.00), because the size of a town moved both numbers.
- **Two sliders**, moved with a finger. "Pull of town size" (0 to 3.0) sets how strongly size moves officers and crimes. "Real tie inside a size" (−0.90 to 0.90) sets the r between officers and crimes among towns of the same size. With a tie of −0.50 and a pull of 3.0, all the towns together go uphill while every size goes downhill.
- **Groups**: a second page on the ecological fallacy. Five districts line up: higher average income, more thefts (r = 1.00). **People** shows the 12 people of each district: inside every district, people with higher incomes suffer fewer thefts (r = −0.80).
- **Five help pages**: the question; a third variable, with Bachman and Schutt's five criteria for a cause; the two sliders; districts and people, with Robinson's study of 1950; settings, Home and sources.
- **CF_VALS** in Home: {the pull, the tie, the r of all towns, the r inside one size, the r of the districts' averages, the r inside the districts}.

## The numbers

- A town of size g (−1, 0 or 1) has officers x = a g + u and crimes y = a g + b u + √(1 − b²) v, where a is the pull and b is the tie.
- The random numbers u and v are adjusted inside each size so that their r with each other is exactly 0. So inside each size the r on the screen is exactly the tie, and the page shows the idea without the noise of a small sample. (My first draft did not do this, and one set of towns showed r = −0.50 inside the small towns by chance, beside a help page that said the tie was gone.)
- Over all 60 towns r is exactly (40 a² + 57 b)/(40 a² + 57), whatever the random numbers. The verify script checks this as an exact fraction for 36 settings.

## The sources

Recorded in `verify/round53/source_facts.json`, with what was read and what was not.

- Bachman, R. D., & Schutt, R. K. (2024). *The practice of research in criminology and criminal justice* (8th ed.). SAGE. The five criteria are as the plan for the research methods part took them from the book. I did not open the book again for this program.
- Robinson, W. S. (1950). Ecological correlations and the behavior of individuals. *American Sociological Review, 15*(3), 351–357. What the help page says is from the Wikipedia article "Ecological fallacy"; I did not read the paper. That article also reports a correction of 2011 that changes Robinson's −0.53 to −0.46, so the help page says "as he reported it".

## Credits

Written new. The helpers are FishLab's, word for word except for the prefix, and the normal numbers and the line of best fit are CorrLab's.

## Checks

- **The gate**: PASS (`verify/round53/gate_ConfoundLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2` and `screen_text_v1` find nothing.
- **`verify/verify_ConfoundLab_beta_ver01.py`**: 40 checks, 0 failed (S static; A the arithmetic, with both pages read dot by dot and line by line; B every soft key, tap and drag, the menu, the settings, the seed and the help pages; D layout; Z the checked file).
- **Two faults the checks found in drafts**: a parameter named `seC`, which the calculator reads as its own SEC; and the prefix `cf`, which six other programs use for their own variables, so the prefix is now `zf`. The first returned line ended a line of the Program Catalog's box with an equals sign, and it was reworded.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 16 captures (`verify/round53/vc_record_ConfoundLab.txt`). The r's on the pages are the exact values for each setting, the sliders follow a finger, and no fault was found.

## Device checklist

1. Tap Hold, then Free.
2. **Drag each slider with a finger**, and watch the towns move.
3. Set a tie of −0.50 and a pull of 3.0, and tap Hold.
4. Groups, then People, then New.
5. The five help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a drag feels smooth on a G1 is not known: every move of the finger draws the whole page again.
- The made-up examples (police officers and crimes; income and thefts) are Roger's to change.
