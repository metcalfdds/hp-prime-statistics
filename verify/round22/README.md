# Round 22: the loader pages name the Virtual Calculator's button as it reads (28 November 2026, evening)

The Prime Loader v2t and the Data Loader v8. Roger, 28 Nov 2026, 14:25, after the book's Draft 134: "Fix the loader pages--why don't you go ahead and do that? Fix everything that's needs to be fixed".

## What was wrong

The Prime Loader's button for the Virtual Calculator reads "Load onto the Virtual Calculator" (`id="load"`). Seven of the page's sentences called it "Load": "The first time you click Load" (step 3), the fold "What Load does" and its first sentence, two sentences of the help's answer "A program I had is gone, or I want an old one back" ("Load never deletes a program", "click Load again"), and the two error messages that send the student back to it. The Data Loader's steps for a data file said "click Load" too, on the page and in the note that goes into the zip. The book's Draft 134 names the button as it reads, so the pages now do as well. A student who looks for a button named "Load" finds one whose words begin that way, so nothing failed, but a page that names a control should name it by the words on it.

## What changed

- **The Prime Loader v2t** (`../../prime-loader/README.md`): the seven sentences give the button's whole name, or no name where none is needed ("The page checks that the calculator is closed ...", "loading never deletes a program"). Step 3's heading stays "Load". Built from starter pack v29 as before, with the Data Loader's v8 link.
- **The Data Loader v8** (`../../data-loader/README.md`): step 3 of the Virtual Calculator's steps, on the page and in the zip's note, says "click Load onto the Virtual Calculator". Nothing it computes or writes into the `.hpmat` file changed: the core is still v2.
- No program changed. The two spaces in CentralLimit's menu item "n = 1  (no averaging at all)", which the book's Draft 134 notes listed for a later version, are the fleet's own style for a gap before a gloss (NormExplorer's "Auto:  μ ± 4σ  (default)" and "P(X < x)    left tail", SampDist's "Left tail  P(", DNAMixLR's "Hypotheses:  "), so CentralLimit was left as it is.

## The files here

| File | What it is |
| --- | --- |
| `make_round22.py` | Makes the Prime Loader's v2t build, template and test from v2s's, and the Data Loader's v8 build, template and page check from v7's, by exact replacements, each one asserted; removes the files they replace (git keeps them). |
| `pages_a11y_r22_output.txt` | `tools/pages_a11y_v1.js` on the two pages (v2t and v8): 32 PASS, 0 FAIL. |

## What passed

- `prime-loader/tests/test_loader_v2t.js`: **174 PASS, 0 FAIL** (`../../prime-loader/tests/test_loader_v2t_output.txt`): v2s's 173 checks, the help's new sentence among them, and one more: wherever the page tells the student to click the Virtual Calculator's button, it names the button as the button reads (five places, and no bare "click Load").
- `data-loader/tests/test_core_v2.js`: 34 PASS, 0 FAIL. `data-loader/tests/page_check_v8.js`: **47 PASS, 0 FAIL** (`../../data-loader/tests/page_check_v8_output.txt`): v7's 44 and three more: the steps on the page and in the zip's note name the button as it reads, and the current Prime Loader (the page that `prime-loader/index.html` sends a browser to) has that button and, in its step 2, "Add a data file you were given".
- `tools/pages_a11y_v1.js`: 32 PASS, 0 FAIL, light and dark, every state.

Not run: a G1 or a G2, and the Virtual Calculator (nothing either page writes or sends changed).
