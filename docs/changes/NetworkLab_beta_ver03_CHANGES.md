# NetworkLab_beta_ver03: changes (22 December 2026)

Round 116: the four-point standard (`verify/standard/README.md`). Unusual entries were put into every form and page, and what they showed is mended here. Everything in `NetworkLab_beta_ver02_CHANGES.md` still holds, its calculator steps too. `verify/round116/fix_NetworkLab.py` builds this version from beta ver02.

## What changed

1. **The line that goes back to Home names everyone who is level.** After Delete every tie it said "0 ties; most ties A", and for a ring "most ties A, go-between A", though in a ring nobody is more of a go-between than anybody else. It now says "nobody has a tie", or "A, B, C and others".
2. **A percent says "about" when it is rounded,** as in "between about 53% of the pairs of others" (53.33%), and "less than 1%" where it said 0% of a go-between.
3. **A tap that only picks a person answers at once.** The numbers were worked out again, about 1.7 s, at every key and tap, also at a dead key and on the way back from Help. Now they are worked out only when a tie or a person changed, and the line "Working out the numbers ..." says so while the network stays in sight.
4. **The opening page comes at once,** and says what to try first: tap E and then I.
5. **Help says that a pair with no path between the two counts 0,** names Brandes (2001), whose method the program uses, and says that the number does not show who leads or who did anything.
6. **Help opens at page 3, on tapping, when a person is picked,** and at page 1 otherwise; the left key goes back.
7. **"The others still hang together" is "are still in one piece".** A key or a tap without a job draws nothing.

No tie, percent or count of pieces is worked out in another way.

## For the book and the pages

- Where the text quotes "53%" or "11%" from the page, it now reads "about 53%" and "about 11%".
- A picture of the page or of help needs a new capture.
- The version number `beta ver02` stands in `starter-pack/README.md` and the Prime Loader page. Those files were not edited here.

## Checks

- `verify/standard/tests/test_NetworkLab.py`: 79 checks, 0 failed. Its numbers are worked out apart from the program.
- `ppl2.py` on the new file, a student who tries every key, menu and form at random: no stop and no text past an edge.
- `tools/case_scan_v3.py --strict`, `tools/lint_ppl.py`, `tools/screen_text_v1.py` and `tools/ppl_check_v5.py`: no new complaint that is a fault.
- **Not yet Checked or run on the Virtual Calculator, a G1 or a G2.** `verify/round116/calculator_check.md` has the steps.
- Limits: Freeman, Brandes and the textbook were not opened. The times were worked out from the number of steps, not measured.

## Choices that the screen explains

- The percent is of all pairs of other people, also when a pair has no path: help page 2 says so.
- A tie has no direction and all ties count the same: the page shows one line for a tie.
