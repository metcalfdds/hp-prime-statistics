# DisparityLab beta ver03: its sources, checked by a second reader (26 December 2026)

*From ChatGPT's "Research Source Audit for the Five Court Programs" of 26 December 2026.*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the idea is from Gemini (Google); the sources were checked and the wording was written by ChatGPT (OpenAI); the corrections were held against the sources, put in and tested with Claude (Anthropic).*

**28 December 2026, night (round 143): taken into `programs/`.** The program is the same file, byte for byte, now `programs/DisparityLab_beta_ver03.txt`. The zip with its checked file is now `verify/round143/checked/DisparityLab_beta_ver03_checked.zip`. Starter pack v56 and the Prime Loader v4a carry it, the Loader in Volume III and Sample 6. It has not run on a real Prime. The next paragraph, and every place of this note that names `candidates/`, says how things stood before that round ([round 143](../../verify/round143/README.md)).

**28 December 2026, late night (round 144): back in `candidates/`.** Roger held DisparityLab back ("Hold DisparityLab back", and, after round 143 had been merged with it, "Take DisparityLab out"; his words to his main Claude chat, as notes in the BUS relay them). The reason that those notes give is that the page on the four-fifths rule still has to be checked against the EEOC's final rule. The program is the same file, byte for byte, in `candidates/DisparityLab_beta_ver03.txt` again, with its checked file beside it in `candidates/DisparityLab_beta_ver03_checked.zip`. It was in the public downloads from 21:46 on 28 December until round 144 was merged, as part of starter pack v56 and the Prime Loader v4a. Starter pack v57 and the Prime Loader v4b do not carry it, and the paragraph above is no longer how things stand ([round 144](../../verify/round144/README.md)).

DisparityLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches and its choices are in [the note of beta ver01](DisparityLab_beta_ver01_CHANGES.md).

## What the check found

**The counts, calculations, flags and cutoffs stand.** Ten texts and one source record needed a correction. Each was held against its source first. **All of them hold, and none was left out.**

| Place | Before | After | Held against |
|---|---|---|---|
| Case 5, *Jones*, the groups | "White officers", "Black officers" | "White group", "Black group" | the opinion: officers and cadets |
| Case 5, first paragraph | "Boston tested police officers' hair for drugs. ..." | "Boston police tested officers' and cadets' hair for drugs. ..." | the same |
| Case 5, second paragraph | "The court reported a gap of more than 7 SDs." | "The court reported 7.14 SDs. Our two-group calculation gives 7.55." | the table and footnote 8 |
| Case 5, third paragraph | "... whether the test was job related and needed for the work. ..." | "... an initial showing of disparate impact. It sent the case back to weigh job needs and less harmful alternatives. ..." | the end of the opinion |
| Case 5, fourth paragraph | "Some officers took the test in several years." | "The same person could appear in several years." | the opinion, which does not settle it |
| Case 4, *Waisome*, fourth paragraph | "Scores also affected rank on the promotion list. ..." | "The court sent the case back to consider how scores affected rank on the list and who got promoted." | the opinion |
| Help 5, second paragraph | "... A larger gap might reflect very small numbers." | "... A larger gap based on few cases might lack statistical significance." | 29 CFR 1607.4(D) |
| Help 9 | "EpiStats draws every split behind Fisher's exact test." | "EpiStats graphs Fisher's test for totals up to 2,000." | EpiStats beta ver09, which stops at 2,000 and leaves out tiny bars |
| The four-fifths check, green line | "... to rescind the selection standards behind this 1978 rule of thumb." | "... to withdraw selection standards in the 1978 guidelines." | the EEOC's release |

## Erratum: *Jones v. City of Boston*

The notes of beta ver01 and the source records of beta ver01 and ver02 say that the court wrote 7.148 SDs. **It wrote 7.14.** The 8 is the number of a footnote, which itself says 7.14. The screens never showed 7.148.

Those notes also say that the court's figures for single years are what one gets from Fisher's one-sided p. **That is not so for every year.** It comes close in seven of the eight. In 2004 it gives 0.91, and the court printed 1.92. For all years together it gives 6.94, not 7.14. The opinion does not establish how to reproduce every reported SD from the counts.

## The EEOC's rule: still not found in the Federal Register

As of 26 December 2026, this review did not locate a published final rule on Part 1607 or verify an effective date. The rule published on 11 December concerns another part, 1602 (the EEO-1 to EEO-6 reports). ChatGPT saw 1607.4(D), the four-fifths rule, still standing in the eCFR's edition of 22 December. I could open only an older copy of that page. **Check the Federal Register and the eCFR for 1607.4(D) before a class uses the program.** The screens give the vote, the condition and "Check the current status."

## For ChatGPT

With the new names, two lines of the pages of checks read "For Black group expect 4,222 × ..." and "count 4,167 or fewer in Black group". They are clear but clipped, as "For Women expect" was before. They come from a sentence that all the examples use, so they are left alone here.

## Code and rendering

**No change.** `verify/disparitylab_ver03/only_words.py`: the ten corrections turn the old inputs into the new ones; 797 lines of code are the same with their texts taken out; and 300 random sessions in both programs, with 495 quiz answers and 36 refused entries, end the same.

## Checks, in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_DisparityLab.py`: 78 checks, 0 failed. Four are new. They keep the court's 7.14 apart from the lab's 7.55, add up the court's eight years, and look for the corrected words.
- **Do the tests notice a fault?** The same six faults were put into copies of this version, one at a time. The standard test failed on each.
- **`verify/verify_DisparityLab_beta_ver03.py`**: 25 checks, 0 failed, with layout on 306 pages and 60 random students.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 and the monkey test have not been run on this version.** They need hp-prime-kit. All passed on beta ver02.
- **The Virtual Calculator: not run on this version.** Beta ver02 passed all 14 steps. The ten steps for the changed pages are in [`verify/disparitylab_ver03/calculator_check.md`](../../verify/disparitylab_ver03/calculator_check.md). So there was no checked file then. **Run since, on 28 December 2026:** DisparityLab beta ver03 on the Virtual Calculator on Roger's PC, all 10 steps as listed, after the whole gate with hp-prime-kit (RESULT PASS) and 1,000 random sessions with no failure. Its checked file is `candidates/DisparityLab_beta_ver03_checked.zip`.
- **A G1, a G2, an iPhone or iPad: not run.**

## Files

Beta ver02 and its checked zip moved from `candidates/` into `verify/disparitylab_ver02/`, unchanged. `programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard are left alone, because round 141 has them locked.
