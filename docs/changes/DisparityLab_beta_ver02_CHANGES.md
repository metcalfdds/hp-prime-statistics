# DisparityLab beta ver02: ChatGPT's wording (25 December 2026)

*From ChatGPT's entry of 25 December 2026 in the shared log: "Volume III Court Statistics: Screen and Help Copy".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the direction and the decisions are the author's; the idea is from Gemini (Google); the wording is by ChatGPT (OpenAI); the program and the checks were done with Claude (Anthropic).*

DisparityLab is still a candidate for Volume III (`candidates/README.md`). It is in no starter pack, in no Sample of the Prime Loader, and not on the website. What it teaches, its choices and its sources are in [the note of beta ver01](DisparityLab_beta_ver01_CHANGES.md).

## The wording

**All 138 replacements are in, and none was left out.** 68 are on the screens and 70 in Help, the examples and the quiz. Each was read for truth and measured for its place. These carry the most weight:

| Place | Before | After |
|---|---|---|
| First page, below the checks | "They disagree: 1 of 3 flags this gap." | "Only one check flags this gap." |
| First page, in red | "No flag does not prove that the process was fair." | "A process can be unfair even without a flag." |
| The check of SDs | "Castaneda's SDs: how far from expected?" | "How many SDs from the expected count?" |
| The line of a check | "Line: 80%." | "Flag below 80%." |
| Fisher's page | "p is not the probability that the process was fair. ..." | "The test assumes equal selection probabilities. It cannot measure the probability of fairness. We chose 0.05 as a cutoff." |
| The page of sizes | "Same Rates, Other Sizes" | "Same Rates, Different Sizes" |

*Castaneda* is no longer named on the first page. It is still on the page of that check and on page 6 of Help.

## ChatGPT's note on the program

There was one, on Help page 5: keep the date of the EEOC's vote apart from the date when the rule takes effect, and look again whether it was published before a class uses the program. **It holds**, and the new wording does it: "On Dec. 8, 2026, the Equal Employment Opportunity Commission (EEOC) voted to rescind its selection standards, effective 30 days after publication in the Federal Register. Check the current status."

**Was the rule published since? I found no sign of it on 25 December 2026.** A page of DCI Consulting, updated on 23 December, says that it "has not yet been published in the Federal Register", and a search of the Register's own sites found only a different EEOC rule of 11 December, on EEO-1 reports.

**A correction to the note of beta ver01.** It says that the four-fifths rule is "among" the standards that the EEOC voted to rescind. The EEOC says that it rescinds the "selection standards" and keeps the recordkeeping provisions and some definitions. Neither its release nor DCI's page says by number whether section 4(D), which holds the four-fifths rule, goes. The screens claim no more than "the selection standards behind this 1978 rule of thumb". **Read the published rule before a class uses this page.**

## Code and rendering

**No change.** ChatGPT reported no fault in this program's code, and the checks found none. `verify/disparitylab_ver02/only_words.py` shows it in three ways: the 138 replacements turn the old inputs into the new ones; 797 lines of code are the same with their texts taken out; and 300 random sessions in both programs, with 495 quiz answers and 36 refused entries, end the same.

## Checks, all in simulation on a PC

- **The four-point standard**, `verify/standard/tests/test_DisparityLab.py`: 74 checks, 0 failed. The checks of the numbers are those of beta ver01; the texts that they look for are the new ones. It runs on this version now.
- **Do the tests notice a fault?** The same six faults were put into copies of this version, one at a time. The standard test failed on each.
- **`verify/verify_DisparityLab_beta_ver02.py`**: 25 checks, 0 failed. Names, layout at the calculator's measured letter widths on 306 pages, message boxes, contrast, and 60 random students with 24,060 taps, keys and typed numbers.
- **The gate**: steps 2, 3 and 5 pass. **Steps 1 and 4 have not been run**, and neither has the usual monkey test of 1,000 runs. They need hp-prime-kit, which was not on the computer.
- **The Virtual Calculator, a G1, a G2, an iPhone or iPad: not run.** The steps are in [`verify/disparitylab_ver02/calculator_check.md`](../../verify/disparitylab_ver02/calculator_check.md). One run covers this version, and beta ver01 needs none. So there is no checked file yet.

## Files

Beta ver01 moved from `candidates/` into `verify/disparitylab_ver01/`, unchanged. Its two scripts now look for it there.

`programs/`, the starter pack, the Prime Loader, `candidates/README.md`, the front README, `verify/README.md` and the results table of the standard are left alone, because round 141 has them locked. They need a line for DisparityLab later.
