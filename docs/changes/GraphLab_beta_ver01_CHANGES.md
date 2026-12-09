# GraphLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/GraphLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/GraphLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*An optional program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

GraphLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. **The plan lists GraphLab as optional, and whether it is in is Roger's decision.**

## What it is

The same numbers, drawn honestly and drawn to mislead.

- **The bars.** Two bars show the burglaries of a made-up city: 1,000 last year and 1,050 this year, which is 5% more. A slider, moved with a finger, sets the number where the axis starts. With the axis from 0, this year's bar is 5% taller. With the axis from 980, this year's bar is 250% taller, and the numbers have not changed.
- **A second slider** sets this year's number, from 800 to 1,400.
- **Honest** puts the start of the axis back at 0. **Worst** puts it as high as the page allows, which is 20 below the smaller number.
- **The pictures**: a second page. Two houses stand for the two numbers, and this year has twice as many burglaries. Scaled by **Height**, this year's house is twice as tall and twice as wide, so it covers 4 times the area. Scaled by **Area**, it covers twice the area. A slider sets the multiple, from 1.0 to 3.0.
- **The lie factor** (Tufte, 1983) on both pages: the change that the graph shows, divided by the change in the numbers. An honest graph has a lie factor of 1.
- **Three help pages**: where the axis starts; pictures; the lie factor, Home, and sources.
- **GR_VALS** in Home: {this year's number, the axis's start, the bars' lie factor, the pictures' multiple, their scaling, their lie factor}.

## The numbers

- The bars' lie factor works out to 1,000 / (1,000 − the axis's start), whatever this year's number is. The verify script checks that for every setting, exactly.
- For pictures scaled by height, the lie factor is the multiple plus 1.
- A house is drawn in whole pixels. Scaled by area, the page gives the area that the pixels have (2.01 times for a multiple of 2.0), not the multiple itself.
- When the two numbers are equal there is no change to exaggerate. The page then says that the numbers are equal, and `GR_VALS` and the returned line hold 0 for the lie factor.

## The sources

- **Tufte, E. R. (1983).** *The visual display of quantitative information.* Graphics Press. The definition of the lie factor was read on the page "Lie Factor" of Michael Friendly's gallery of data visualization, which cites the book at page 57. **I did not read the book**, and I did not read its publisher on a page of the book.
- **Huff, D. (1954).** *How to lie with statistics.* Norton. The citation is from the list of references of the Wikipedia article "Misleading graph", which describes the axis that does not start at zero and the picture scaled in two directions. **I did not read the book.**
- The record is `verify/round54/source_facts_GraphLab.json`.

## Credits

Written new. The helpers are FishLab's, and the slider's track is ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round54/gate_GraphLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_GraphLab_beta_ver01.py`**: 35 checks, 0 failed, with the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 18 captures (`verify/round54/vc_record_GraphLab.txt`). Read off the captures by `verify/round54/read_graph.py`, the bars have the heights that the page's words give (76 and 80 pixels for "5.0% taller", 23 and 80 for "250.0% taller"), and the houses have the widths that the page gives. No fault was found.
- A first draft let the axis start no higher than 780, and the opening page's "a rise of 5% looks like a rise of 250%" was then false. The axis now goes as high as 20 below the smaller number.

## Device checklist

1. **Drag the second slider with a finger**, and watch this year's bar grow while the numbers stay.
2. Worst and Honest.
3. Picture; Height and Area; drag the slider.
4. The three help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Whether GraphLab is in the book is Roger's decision (the plan's question 2).
- The returned line says "lie factor 0.0" when the two numbers are equal. Roger may want other words there.
- Neither book was read.
