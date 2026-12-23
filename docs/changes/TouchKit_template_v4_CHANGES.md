# TouchKit template v4: changes (23 December 2026)

Round 133: the first screen and Help in ChatGPT's words. `python3 verify/round133/build.py TouchKit_template_v3` builds this version from v3.

## What changed

- A page at the start gives a first activity, and a page at the end says how to read what the program returns. The wording of both is ChatGPT's (`verify/round133/wording.json`).
- A new routine, `tkFrNote`, draws such a page on the screen itself: a title, the sentences, and a last line that says how to go on. A key or a tap leaves it.
- A program started from the template takes the two pages out, or gets sentences of its own in them. The header says so.

The kit itself (drain, wait for a key or a tap, soft keys with "More" pages, hit boxes, the draggable bar chart) is as it was in v3.

## Checks

- `verify/standard/tests/test_FirstRun.py`: 6 checks of this program, 0 failed.
- `verify/standard/tests/test_Templates.py`: the kit's keys, taps, soft keys and bars, as before.
- `verify/round133/calculator_check.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
