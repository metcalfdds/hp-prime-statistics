# RRLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/RRLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/RRLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*An optional program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

RRLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. **The plan lists RRLab as optional, and whether it is in is Roger's decision.**

## What it is

The randomized response technique: a way to ask people about their own crimes without any one answer giving the person away.

- **The survey.** Each of 200 made-up people flips a coin in private. Heads: the person answers the real question truthfully. Tails: the person says yes. A blue square is a person who said yes. Nobody can tell why a person said yes.
- **The estimate.** The share of people with the trait is still worked out: the percent who said yes, less the percent who were told to say yes, divided by the share who got the real question. The page shows that arithmetic in one line, with the margin of error ("give or take").
- **Truth** shows who has the trait, in red. A survey never sees that.
- **Two sliders**, moved with a finger, set the true share (0% to 100%) and the chance of the real question (20% to 100%). The same 200 people answer again with the new setting.
- **Many**: a second page draws 100 surveys with the sliders' settings and shows where their estimates fall, beside the truth and the margin of error.
- **The lesson**: privacy is paid for with a wider margin. With a true share of 20% and 200 people, the margin is about 5.5 points when everyone gets the real question, 13.6 with a coin, and 25.4 when 1 person in 5 gets the real question.
- **Four help pages**: a question that people will not answer; the arithmetic; the price of privacy; settings, Home, and sources.
- **RR_VALS** in Home: {the true share, the chance of the real question, the people who said yes, the estimate, its margin}.

## The numbers

- With t the true share and p the chance of the real question, a person says yes with the chance p t + (1 − p). The estimate is (Y − (1 − p)) / p for the share Y of yes answers that was seen, and its margin is 1.96 standard errors.
- The verify script draws 200,000 surveys with NumPy for each of nine settings. The estimate is right on average for every one, and the margin holds from 94.4% to 96.0% of the surveys.
- An estimate can fall below 0% or rise above 100% by chance. The page shows the estimate as it comes out, and help page 3 says so.

## The source

Warner, S. L. (1965). Randomized response: A survey technique for eliminating evasive answer bias. *Journal of the American Statistical Association, 60*(309), 63–69. The citation is from the list of references of the Wikipedia article "Randomized response", and so is the version with a coin in which tails means "say yes". **I did not read the paper.** Help page 4 says that the page uses a simple version of the technique, with a coin (`verify/round54/source_facts_RRLab.json`).

The plan says that none of its three textbooks covers the technique, so the program names no textbook.

## Credits

Written new. The helpers are FishLab's, and the slider's track is ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round54/gate_RRLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2`, and `screen_text_v1` find nothing. A first draft had a parameter `maP`, which the gate refused because MAP is a built-in name, and a text with `\"`, which is not PPL.
- **`verify/verify_RRLab_beta_ver01.py`**: 40 checks, 0 failed, with the checked file.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 19 captures (`verify/round54/vc_record_RRLab.txt`). Read off the captures by `verify/round54/read_survey.py`, the blue squares are as many as the page's "Said yes" on five pages, the red squares are as many as its "Have the trait", and the orange lines stand at the margins that the page names. No fault was found.
- **A tool was changed**: `tools/vc_cloud_v2/check_all.py` now takes an editor's title that shows a program's whole name as that program. Before, RRLab's Check stopped, because the tool compared the title with the last five letters of BurrLab and CorrLab and found them level.

## Device checklist

1. Tap Truth and Said.
2. **Drag each slider with a finger.**
3. **Tap Many, and time it.** The 100 surveys took about 3 seconds on the Virtual Calculator. How long a G1 takes is not known.
4. Set the real question to 100% and to 20%, and tap Many each time.
5. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Whether RRLab is in the book is Roger's decision (the plan's question 2).
- The paper of 1965 was not read.
