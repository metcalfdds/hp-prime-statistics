# TestChooser_beta_ver04: changes (22 December 2026)

Round 107: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `TestChooser_beta_ver03_CHANGES.md` still holds, its calculator steps too. `verify/round107/build.py` builds this version from beta ver03 with `verify/round107/patch/TestChooser.diff`.

## What changed

1. **The reason for a second accepted answer** (`tcQuizDraw`, line 1698). Cases 1, 2 and 18 accept two tests, but the green line always gave the reason for the first: "Months = interval" over a rank test. It now says "Accepted too: skewed measurements may go to ranks." or "Accepted too: it is the same 2x2 table."
2. **Case 7** (line 707): "BAC is measured; 2 groups.  Only the t-test counts here."
3. **The quiz's marks** (line 1732): "Right test picked: n of 20 cases.", with "(18 or more)" and "(14 or more = good)" beside the word. Help page 2 (line 1885) says that three cases accept a second test and that 18 and 14 are our own marks.
4. **The rules for expected counts are named** (line 488): "Expected counts ≥ 5 (Cochran's rule); else Fisher's exact."; "Cochran's rule: expected < 5 in ≤ 20% of cells; none < 1."; "n π₀ and n(1-π₀) ≥ 10, so z is close; GOF: exp. ≥ 5." Help page 1 (line 1865) says what "Fleet" is and that such limits are rules of thumb, not laws.

Every unusual entry of `verify/standard/README.md` was tried through the screens (keys, taps, both quiz lengths, all answers of all cases), and every sentence was read for a result that would make it false. The file has 1,980 lines.

## For the book and the pages

- New captures as well: the quiz's end page, a quiz page answered with a second accepted test, help pages 1 and 2, and the pages of the chi-square and one-proportion tests.
- A figure of the table's one-sample page, of the table itself (fewer hatched cells), or of any details page named above needs a new capture.
- `docs/book/Appendix_F_For_HP_programmers_Draft105.md`, line 110: the length of the program (1,928 lines; now 1,980).
- `program-index/index.html` (line 105), `starter-pack/README.md` and the Prime Loader's pages name beta ver02.
- No guide, web page or book file in the repository repeats the old lines.

## Checks

- `verify/round105/test/test_TestChooser.py` (output beside it), a runner on a PC: 17 PASS, 0 FAIL. It reads the details pages of all 24 tests in both versions, checks that each named menu item is in the program named, that a cell is hatched exactly when its page says "Not on the Prime", and that every line fits its 296 pixels.
- `verify/standard/tests/test_TestChooser.py`: 42 PASS, 0 FAIL, 1,372 entries. On the file as it was before items 1 to 4 it gives 13 FAIL.
- `ppl2.py`, random sessions, plain and with lists typed into forms: no error, no layout fault.
- `case_scan_v3.py --strict`, `lint_ppl.py`, `screen_text_v1.py`: no new complaint against beta ver02.
- Not yet Checked or run on the Virtual Calculator, a G1 or a G2.

## On a G1 or a G2

1. Take the quiz, case 1 (sentence lengths), and answer Mann-Whitney: the green line says "Accepted too: skewed measurements may go to ranks."

## A choice for Roger

- Quiz case 7 (blood alcohol of stopped drivers) accepts only the *t*-test. Such values have many zeros and a long tail, and case 1 accepts the rank test for skewed sentence lengths, so Mann-Whitney could fairly be accepted too. What the quiz accepts was put to Roger before (D4, `TestChooser_beta2a_CHANGES.md`), so it is left as it was; the page now says that only the *t*-test counts there.

## Unresolved

- The second line of a few pages, under "Assumes:", describes the method more than an assumption (tests 9, 10, 11, 12, 14 and 15). It was not among the faults and is as it was.
