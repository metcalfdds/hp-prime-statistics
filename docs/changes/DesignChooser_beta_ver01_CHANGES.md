# DesignChooser beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/DesignChooser_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/DesignChooser_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The fifth new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

DesignChooser is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

A guide from a research question to a research design. A research design is the plan of a study: who is measured, when, and how each person comes to be in a group. The student taps the answer to each question, as in TestChooser, and the program leads to one of nine designs.

- **Six questions**, of which a student meets four at most: What do you want to find out? Can you decide who gets the treatment? Can chance decide who gets the treatment? Where is the information that you need? Is there a long record of counts? Can you measure the same people more than once?
- **Nine designs**: a true experiment, a quasi-experiment, an interrupted time series, a panel study, a cross-sectional study, a survey, a study of existing records, field research, and an evaluation.
- **Each design's page** has a diagram, a few lines on what the design is, a strong point, a weak point, and a line of other programs to try.
- **Soft keys**: Back (one page back), Start (the first question), List (all nine designs, to tap), Help, and Menu. On the page of An evaluation a soft key Cause leads to the questions about a cause, because an evaluation needs one of those designs to show that a program caused a change.
- **The Esc key** goes one page back, and on the first page it ends the program.
- **Three help pages**: how to use it; the letters R, O, and X; Home and sources.
- **DC_VALS** in Home: the pages of the last path (1 to 6 is a question, 11 to 19 is a design, and 20 is the list).

## The paths

The header of the program has the table. There are 10 paths from the first question, and the verify script walks every one by taps.

## The sources

- **Campbell, D. T., & Stanley, J. C. (1963).** *Experimental and quasi-experimental designs for research.* Rand McNally. The diagrams use this book's letters: O for a measurement, X for the treatment, R for groups formed by chance, time from left to right, one row for each group, and a dashed line between groups that chance did not form. I read the book's own definitions of the letters and of the dashed line in a scan of the book (`verify/round53/source_facts_DesignChooser.json`). The James Lind Library gives the book as 1963, Chicago, Rand McNally. The scan's copyright line says 1963, Houghton Mifflin, with a preface dated 1966. **Roger may want to choose which publisher the citation names.**
- The diagrams of designs 1, 2, and 3 are the book's pretest-posttest control group design, its nonequivalent control group design, and its time-series design. I wrote the three from memory of the book and did not compare them with the scan one by one.
- **Bachman and Schutt (2024)** is the textbook that the plan follows. I did not open it for this program.
- **The questions, their order, and the words on each design's page are mine.** No textbook is quoted. Roger should read the nine pages, because a methods instructor may want other words for a strong point or a weak point.

## Credits

Written new. TestChooser leads from a question to a statistical test in the same way; none of its code is used here. The helpers are FishLab's, word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_DesignChooser_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing.
- **`verify/verify_DesignChooser_beta_ver01.py`**: 38 checks, 0 failed, with the checked file. Every program that a line "Try:" names is a file of `programs/` or `candidates/`.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 28 captures (`verify/round53/vc_record_DesignChooser.txt`). Read off the captures by `verify/round53/read_design.py`, the diagrams hold the letters that the program's header names. No fault was found.

## Device checklist

1. Tap through one path to a design, and tap Back at each page on the way out.
2. List; tap each of the nine rows.
3. An evaluation; Cause.
4. The Esc key on a design, on a question, and on the first page.
5. The three help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- The words of the nine pages are mine (see above).
- Three of the programs that the pages name are candidates and not yet among the *Statisticles*: ConfoundLab, RTMLab, and SeriesLab. If one of them is renamed or left out, the line "Try:" that names it changes with it.
