# MeasureLab beta ver01: a new candidate (5 December 2026)

**8 December 2026, night (round 72): taken into `programs/`.** The program is the same file, byte for byte, now `programs/MeasureLab_beta_ver01.txt`, and the zip with its checked file is now `verify/round72/checked/MeasureLab_beta_ver01_checked.zip`. It is in starter pack v35 and in the Prime Loader v3a, where a real HP Prime gets it in Sample 11, Section III (research methods), because Roger asked for all 28 on 8 December 2026 ("OH I think I want them all to go in"); the book is still a draft, and nothing has gone to students. **It has not run on a G1 or a G2 yet**, so the device checklist below is still to be worked through on a calculator. Where the notes below name `candidates/`, that is where the files stood until round 72 ([verify/round72/README.md](../../verify/round72/README.md)).

*The third new program of the plan for the research methods part (*Statisticles III*, plan Draft 4). Roger, 5 December 2026, 20:13: "go ahead and work on the rest of the programs".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

MeasureLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader.

## What it is

Reliability and validity, shown as twenty shots at a target. The bullseye is the true value, and each shot is one measurement.

- **The target.** Shots that land close together are a reliable measure. Shots whose middle is on the bullseye are a valid measure. Two sliders, moved with a finger, set how far the aim is off the bullseye (0 to 2.5 rings) and the spread of the shots (0.1 to 1.5 rings). The page says "Reliable: yes" or "no" and "Valid: yes" or "no", with a sentence for each of the four cases (a scale that reads 5 pounds too heavy every time is reliable and not valid).
- **Noise**: a second page. Sixty made-up people have two traits whose true scores go together (the true r). Each trait is measured with noise, and the r as measured is weaker: it is the true r times the reliability. **Seen** and **True** switch between the scores as measured and the true scores. Two sliders set the true r (0 to 0.90) and the reliability (0.10 to 1.00).
- **Four help pages**: reliable and valid; the four cases; noise weakens a tie, with Spearman (1904); settings, Home and sources.
- **MS_VALS** in Home: {the aim, the spread, reliable (1 or 0), valid (1 or 0), the true r, the reliability, the r as measured}.

## The numbers

- The shots and the people are drawn so that the numbers on the page are exact. The middle of the 20 shots is exactly as far from the bullseye as the first slider says, and their standard deviation is exactly the spread. The r of the true scores is exactly the true r, and the r as measured is exactly the true r times the reliability.
- Reliability here is the share of the variance of a measured score that is true score.
- The program calls the shots reliable when the spread is 0.5 rings or less, and valid when the aim is 0.3 rings or less off. **These two limits are my choice**, made so that the four cases can be shown, and help page 2 says so. Roger may want other limits.

## The source

Spearman, C. (1904). The proof and measurement of association between two things. *American Journal of Psychology, 15*(1), 72–101. The citation is from the Wikipedia article "Regression dilution"; I did not read the paper. The rule on the page is derived in the program's header and checked exactly by the verify script (`verify/round53/source_facts_MeasureLab.json`).

The picture of a target for reliability and validity is common in research methods textbooks. I did not check which of Roger's textbooks use it, and the program names no textbook for it.

## Credits

Written new. The helpers are FishLab's, and the normal numbers, the frame, the dots and the sliders' tracks are ConfoundLab's, each word for word except for the prefix.

## Checks

- **The gate**: PASS (`verify/round53/gate_MeasureLab_beta_ver01.txt`). `case_scan_v3 --strict`, `fleet_names_v2` and `screen_text_v1` find nothing. A first draft had a variable `zqRt` beside the helper routine `zqRt`; `case_scan_v3` found it.
- **`verify/verify_MeasureLab_beta_ver01.py`**: 38 checks, 0 failed.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Checked ("No errors in the program") and toured, 16 captures (`verify/round53/vc_record_MeasureLab.txt`). Read off the captures, the shots' middle is 30.0 pixels from the bullseye for an aim of 1.5 rings, their spread is 9.9 pixels for 0.5 rings, and the r's of the dots are 0.600, 0.358, 0.056, 0.597 and 0.898 beside 0.60, 0.36, 0.06, 0.60 and 0.90 on the pages. No fault was found.

## Device checklist

1. **Drag each slider on the target with a finger**, and reach each of the four cases.
2. Tap New.
3. Noise; Seen and True; drag the reliability from 0.10 to 1.00.
4. The four help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2. Whether a drag feels smooth on a G1 is not known.
- The two limits for "reliable" and "valid" are mine (see above).
