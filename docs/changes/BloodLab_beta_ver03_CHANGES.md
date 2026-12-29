# BloodLab beta ver03: its sources, checked by a second reader (25 December 2026)

*From ChatGPT's entry of 25 December 2026 in the shared log: "BloodLab beta ver02: Independent Research Source Audit, Volume III Candidate".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the sources were checked and the wording was written by ChatGPT (OpenAI); it was put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/BloodLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/BloodLab_beta_ver03_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 5. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

BloodLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What the program teaches and its choices are in [the note of beta ver01](BloodLab_beta_ver01_CHANGES.md); its wording is that of [beta ver02](BloodLab_beta_ver02_CHANGES.md).

## What the check found

**Both data tables in the program agree with the published ones**: five means and SDs in Kowalske and others (2025), seven in Drazdik and others (2024). The note of beta ver01 asked for somebody to hold them against the papers. ChatGPT has done that. A person has not.

## What changed

| Help page | Before | After |
|---|---|---|
| 5 | "In a study of 18 images, 454 participants marked stain outlines. For impacts at 90°, the average error was about 8° (Liscio and Moore)." | "Liscio and Moore analyzed 454 participants' measurements of 18 images. At 90°, the mean absolute error was about 8°." |
| 7 | "Ten examiners tested five angles." | "Ten examiners measured photos of horse bloodstains on white craft paper." |
| 12 | Liscio and Moore: "Abstract only." Hicklin and others: the report | Liscio and Moore: the journal, 2021, 36(3), 22-36. Hicklin and others: the journal article and the report |
| 13 | Short titles | The full titles of the three papers on bullet holes. They still say "Abstract only." |

- **"Absolute" matters on page 5.** That error has no sign. The error that BloodLab shows after **Check** has one.
- **The program's own first lines** give the same sources in full.
- **`verify/bloodlab_ver03/source_facts.json`** says for each source what the second check found. What was read on 24 December stands as it was.

**What did not change:** no calculation, number, limit, color, key or place on a page outside Help. `verify/bloodlab_ver03/only_words.py` compares the code of all three versions with every text and comment taken out, apart from the lines of the Help pages: 1,482 lines, and none differs.

## Notes on the sources

- **Kowalske and others:** the gray 0.055 of the page Ten Examiners is a teaching assumption, and not in the paper.
- **Drazdik and others disagree with themselves about direction.** Section 3.5 says that a direction could be given to 8 of 25 stains on four fabrics. Table 3 gives 8 of 20 for those four, and 8 of 25 only with polyester. `source_facts.json` uses Table 3. The page Fabrics gives no count, so it stays.
- **Liscio and Moore** left out all the data of a participant with any error above 30°.
- **Hicklin and others:** the article and the report both say 192 patterns. One catalog page says 193. The 11.2% is about naming patterns and not about angles, as Help page 9 says.
- **McGuire and Rowe (2005)** stay out of the program. Their result below 3° is about the mean of an experiment and cannot bound the error on one stain.
- **ANSI/ASB Standard 196** was published in 2026 and takes the place of the ballot draft that was read before. Its whole degrees are about horizontal and vertical angles. So "Rounded to whole degrees" on the page Your Measurements is a teaching choice, and no rule of that standard.

Read again here on 25 December, through a web reading tool: Liscio and Moore (the article), Kowalske and others (the part on the blood, the paper and the photos, and the table), Drazdik and others (section 3.3, section 3.5, Tables 2 and 3), Hicklin and others (the report's abstract and the numbers of prompts), and section 4.4.3 of Standard 196. They say what ChatGPT's entry says. One number was not found again: its count of 1,540 wrong responses. The program does not use it.

**Added on 28 December 2026,** from ChatGPT's second look of 26 December (`BloodLab_Source_Audit_Dec26.md` on the project's Drive). Both points were read at the source, and neither changes the program:

- **The count of 1,540 is there.** It is in Table 14 of the Hicklin report, on printed page 24, written without a comma: 1540 of 13,797 responses with a known cause, or 11.2%. With the indeterminate responses left out it is 1540 of 9,084, or 17.0%. Both are about naming patterns and not about angles.
- **Drazdik and others disagree with themselves once more.** Section 3.4 gives the average relative SD as 7.1% at 10° and 13.7% at 30°, and calls the first one the higher. The entries of their Table 2 average 17.2% and 13.8%. So the 7.1% cannot be right, and no text for students should use it. BloodLab does not.

## Checks

All of them ran in simulation on a PC.

- **`verify/verify_BloodLab_beta_ver03.py`**: 63 checks, 0 failed. Its lists of years and article numbers have two more entries, for the new citations. (Since 28 December there are 64: the last one compares the source with the checked file from the Virtual Calculator.)
- **The four-point standard**, `verify/standard/tests/test_BloodLab.py`: 141 checks, 0 failed.
- **R**: the same output as before for its 416 marks.
- **The monkey test**: 1,000 runs, all OK. **The gate**: PASS, and no name clashes.
- **All 13 Help pages were looked at** as pictures. Every line fits.

**Not run:** the Virtual Calculator with beta ver02 or beta ver03, a G1, a G2, an iPhone or an iPad. The 16 steps in [`verify/bloodlab_ver03/calculator_check.md`](../../verify/bloodlab_ver03/calculator_check.md) are for this version, and one run covers the wording of both. **Run since, on 28 December 2026:** BloodLab beta ver03 on the Virtual Calculator on Roger's PC, all 16 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure. Its checked file is `candidates/BloodLab_beta_ver03_checked.zip`. A G1, a G2, an iPhone and an iPad are still open.

## Files

`candidates/` holds beta ver03 only. Beta ver02 has moved, unchanged, to `verify/bloodlab_ver02/`, and its scripts look for it there.
