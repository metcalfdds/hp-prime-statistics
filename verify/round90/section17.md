## 17 · Testing a program with our tools: steps for any AI assistant (v7zzzw)

*This section is written to be handed to an AI assistant (Claude, ChatGPT, Codex, Copilot or any other), either with this whole document or by itself, together with `docs/ppl-rules-for-any-assistant.md`, which holds the rules for writing PPL in about 6,200 words, with an example program. It says how we test an HP Prime program before it goes onto a calculator: the steps in the order we take them, the command for each step, what a pass looks like, and what each step cannot show. Every command below was run as it is printed here on 16 December 2026, by `verify/round90/check_steps.py`, whose output is saved beside it.*

**What the tools are, and the terms for using them.** The tools are plain Python 3 programs in the `tools/` folder, and the checks of each program version are in the `verify/` folder, both in the repository at https://github.com/metcalfdds/hp-prime-statistics. They are free for teaching, study and personal use under `LICENSE.txt`: keep the author's notice with the files, credit Roger Metcalf when you pass them on or build on them, and do not sell them or put them into a commercial product or service. Two things that the tools need belong to others and are not in the repository. One is hp-prime-kit, Jordi Rigau's kit for checking and running PPL on a PC (MIT License, https://github.com/JordiRigau/hp-prime-kit), whose linter and interpreter our gate and our harness use. The other is HP's Virtual Calculator, which comes from HP.

**Five rules that govern everything below.**
1. **Nothing is called tested on an AI's word.** A check is a script that ran, with its output kept, or a calculator's screen that someone read.
2. **The calculator wins.** When HP's Virtual Calculator, a G1 or a G2 disagrees with one of our tools, the tool is wrong. Write the fact into `tools/prime_facts_v1.py` (when the harness gets it wrong) and into this document on the same day, with the date and where it was seen.
3. **The PC harness is a model of the calculator, not the calculator.** Say where each thing ran: "ran in the harness", "Checked on the Virtual Calculator", "ran on a G1". Use the word "tested" only together with one of those.
4. **What Roger reports from his calculators is a test result.** Record it with the date and his words, and do not ask him again for something that he has already reported.
5. **Let scripts do the checking.** A script that checks every case is better than a person or an AI reading a sample by eye, and every number that a page or a help text shows is worked out again by the script.

**Setting up** (about five minutes on Linux; these commands are Ubuntu's):

```
git clone https://github.com/metcalfdds/hp-prime-statistics
cd hp-prime-statistics
pip install scipy statsmodels sympy
apt-get install -y xcas      # gives icas, the Giac computer algebra system that answers the harness's CAS calls
git clone --depth 1 https://github.com/JordiRigau/hp-prime-kit /tmp/kit/hp-prime-kit-HEAD
export HPKIT=/tmp/kit/hp-prime-kit-HEAD
```

The gate finds hp-prime-kit only as a zip file named `Community_Library/github/JordiRigau__hp-prime-kit.zip`, beside the `tools` folder or one folder above it. Do not put the kit inside the repository. Make a copy of `tools/` for the gate instead:

```
mkdir -p ~/gate/Community_Library/github
cp -r tools ~/gate/tools
(cd /tmp/kit && zip -qr ~/gate/Community_Library/github/JordiRigau__hp-prime-kit.zip hp-prime-kit-HEAD)
```

**Step 1. The gate: read the program before anything runs it.** `python3 ~/gate/tools/ppl_gate_v1e.py NEW.txt [OLD.txt]` runs five checks and ends with `RESULT: PASS`, or with the lines to look at:
1. hp-prime-kit's linter. "0 error(s)" is the line that matters.
2. `ppl_check_v5.py`, a tally of numbered findings. Its hard errors must be "none": E2 (a block that is not closed), E3 (more than six names on one `LOCAL` line), E6 (a `LOCAL` after other statements, or inside `IF` or `FOR`), E8 (a lowercase exponent, or `=` where `==` was meant), E10 (an `INPUT` into something that is not a variable), E11 (a name of yours that matches a built-in command, ignoring case) and E12 (a `//` comment inside an open bracket). The other codes are counts to read, not faults.
3. `lint_ppl.py`: block balance, the sizes of `LOCAL` lines, `INPUT` counts and the `CHOOSE` pattern. Its "problems" do not stop the gate; read them.
4. A full parse with the kit's interpreter. A "PARSE FAIL" at the root sign √, at a `#RRGGBB:24h` color, at a forward declaration, or at a file-level variable after an `EXPORT` list is a limit of the kit, not an error in the program.
5. `fleet_names_v2.py` over the program's folder: 0 collisions, 0 untagged names and 0 built-in matches. Every program on a Prime shares one pool of routine names, matched ignoring case, so two programs that both define a helper called `NiceNum` can run each other's code.

Then run three checks that the gate does not run:
- `python3 tools/case_scan_v3.py --strict NEW.txt` finds two names of the program that differ only in case, a name spelled like a built-in or like the program's own entry point, and a file-level variable spelled exactly like a routine. That last one is "Syntax Error" at the calculator's Check, although the harness runs the file and the gate passes it (TippettLab's first file had a variable `tpCm` beside a routine `tpCm`). Thirteen older programs of the main set carry two names that differ only in case (TestChooser's file-level variable `tcHATCH` beside its routine `tcHatch`, for one). They were written before this rule, they pass Check and they run on the calculator, because only an exact match is refused there, so the case scan's report on an older program is read rather than obeyed blindly. A new program has no such pair.
- `python3 tools/fleet_names_v2.py programs/*.txt NEW.txt` checks the new program's routine names against every program of the fleet, not only the ones in its own folder.
- `python3 tools/screen_text_v1.py NEW.txt` reads every quoted string for the book's rules on a statistic's letter (p-value, t-test, (n - 1) in parentheses of its own).

**Step 2. The PC harness: run the program the way a student would.** `tools/ppl_run_v3e.py` (its README is beside it) runs a program's real source on the PC, on hp-prime-kit's interpreter. A script supplies the key presses, taps, drags, menu picks and form entries, and the harness records everything that a student would see: every `TEXTOUT_P` with its position, font and color, every screen, and every message box, menu and form. The statistics commands (`NORMALD_CDF`, `STUDENT_ICDF` and the rest) are SciPy's own functions, and `CAS("...")` is answered by Giac's `icas`.

The first run is a smoke test: `python3 tools/ppl_run_v3e.py NEW.txt --call "Name()" --idle-key 4`. Key 4 is Esc, which the harness presses whenever the program waits and the script has nothing left to give it. A pass is no warnings and no `PPLError`. In a script:

```python
import sys; sys.path.insert(0, 'tools')
import prime_facts_v1; prime_facts_v1.apply()     # first: the device facts that the harness does not model on its own
from ppl_run_v3e import Harness, CANCEL
h = Harness('NEW.txt', strict=True)
# queue what the student will do, then run the program
h.choose('Lower tail')                      # the next CHOOSE menu: an item by its words or its number; 0 is Cancel
h.answer({'mean': 100, 'stdev': 15})        # the next INPUT form; h.answer(CANCEL) presses Cancel
h.press('Enter')                            # a key; h.tap(x, y) a tap; h.drag([(x1, y1), (x2, y2)]) a drag
h.execute('Name()')                         # or one routine by itself: h.execute('xxMean({2,4,9})')
page = h.pages[-1]                          # what the last screen showed
```

`tools/prime_facts_v1.py` holds 18 facts that were seen on the calculator and that the harness had wrong, each with where and when it was seen. For example: `STRING(x, 2, d)` refuses d of 13 or more; a message box wraps its own words and shows five lines; `TEXTOUT_P`'s width argument must be a whole number of 0 or more; `!=` is a factorial and a test on the Prime (write `<>`); and a file-level variable spelled like a routine is a syntax error. Apply it before the first `Harness`.

What the harness cannot show: it counts in 16 digits where the Prime keeps 12; it has no Home settings (on the Prime, `STRING` follows Home's decimal mark); it draws no pictures; its random numbers are Python's, not HP's; and its numbers stop near 1.8E308, where the Prime's go to 9.99999999999E499. Agreement with SciPy inside the harness shows that a formula is right. It does not show that the Prime's own command gives the same number, because inside the harness that command is SciPy.

**Step 3. The verify script: one for each version of each program.** It is named `verify/verify_<Name>_beta_verNN.py`, its output is saved beside it as `verify_<Name>_beta_verNN_output.txt`, it prints PASS or FAIL for each check, and it ends with a count of failures, which must be 0. It checks:
1. **Every formula, against a reference that shares no code with the program**: SciPy, statsmodels, SymPy, mpmath, exact fractions (`fractions.Fraction`) or counting every case. Call the program's own routine through the harness (`h.execute('xxWilsonCI(5,20)')`) and compare. Where an exact answer is cheap, make the reference exact. A reference that gives no number is counted and printed, never skipped in silence (SciPy's noncentral t gave "nan" at a tenth of one program's grid). Check a reference's own rule against its source before trusting its numbers (statsmodels leaves a negative τ² that its source sets to 0).
2. **Every path a careful student can take, and every way out**: Esc at each menu, Cancel on each form, each refusal of a typed value, and each refused read of a list. TTestLab's 59 arithmetic checks all passed while a reviewer found ten faults in what happened after Esc, Cancel and a refused read.
3. **The screens.** `tools/text_overlap_v1.py --run verify/verify_<Name>_beta_verNN.py` (a text on top of another text, or past the edge of the screen). Its widths are a first look that counts font 1 about 40% wider than the calculator draws it, so a firm finding on a help page is measured again with the glyph widths measured on the Virtual Calculator (`verify/round11/glyph_widths_vc.json`) before anything is changed. `tools/label_fit_v1.py` (a number cut short by `TEXTOUT_P`'s width argument, which drops what does not fit without a sign). `tools/msgbox_fit_v1.py` (a message box wraps its words at 225 pixels of its 14-pixel font and shows five lines, and a sixth line is lost without a mark; its `returned_lines()` sets the line that a program returns as the Program Catalog's box sets it, five lines of about 180 pixels). `tools/comma_check_v1.py` (commas in every number of 1,000 or more on the screen, never in a year). And the words: no "chance" or "share" on a screen, but "probability" and "proportion".
4. **Each number that grows with what a student types, laid out at its widest**, and each label that stands beside a mark whose place depends on the data, swept over the data so that the two keep apart.
5. **The long jobs, counted at their largest numbers**, in PPL statements at about 0.17 ms each on a G1 (`verify/round68/run_cost_v1.py`): about 10 seconds or less at a program's usual size, and about a minute or less at the largest size that it accepts.
6. **For a new version, the same keys on the old file and the new one**, with every difference explained (`verify/verify_round81_v1.py`, part T4, is the model).
7. **A check that can fail.** Run a check once on a copy of the page with one digit changed and see it report the change, so that a check that reads nothing cannot pass in silence.

Scripts to copy from: `verify/verify_CentralLimit_beta_ver05.py`, `verify/verify_TestChooser_beta_ver02.py` and `verify/verify_FinanceLab_beta_ver11.py`. The smallest example is `verify/round90/example/verify_MeanDemo.py`, which checks the one routine of `verify/round90/example/MeanDemo.txt` against Python's own mean.

**Step 4. A model of the Prime's 12 digits, wherever numbers pass through many steps.** Python's `decimal` module set to 12 significant digits, taking each step in the program's own order (`verify/round33/digits12_sweep.py`, `verify/round56/digits12_model_v1.py`). The harness's 16 digits wrote ProfileLab's number as 9,405,207,088, which is the exact number; the calculator wrote 9,405,207,084, and so did the model. Use the model to decide how many digits a page may show; set a value that is 0 or 1 by the logic of the problem instead of working it out (Wilson's upper limit for k successes in k trials came out a hair below 1 on the calculator); keep a power of ten from 10^-499 to 10^499; and try each rewrite that looks more stable in the model before keeping it.

**Step 5. The monkey test: careless and random use.** `python3 tools/monkey_v1b.py NEW.txt "Name()" --runs 1000 --lists [--writes D,C]`. Each run loads the program, with `--lists` sometimes with odd Statistics lists (empty, one value, all equal, enormous, unequal lengths). It answers every menu at random (an item or Cancel) and every form at random (Cancel, OK as shown, or odd entries: 0, negatives, fractions, 1E300, 1E-300, a 13-digit number, a list where a number belongs), queues random keys, taps and drags, and then presses Esc whenever the program waits. Each run gets one verdict: OK, CRASH (a calculator error), GUARD (a built-in given a value whose answer on the device was never seen), FREEZE (it did not finish in time), STALL (Esc did not end it), STATE (it changed one of Home's variables; `--writes` names the lists that the program is meant to fill) or HARNESS (something the harness cannot model, which is not the program's fault). The pass is 1,000 of 1,000 OK. A broken run's seed replays it: `--replay SEED`. A long job runs in chunks with `tools/monkey_chunks_v1.py`. A page that random keys seldom reach gets directed runs, which start on that page and then hand over to the monkey: of 300 random sessions, 3 saw AnovaLab's Dunnett table and none saw CICatcher's tolerance interval. `tools/monkey_reach_v1.py` counts the sessions that showed a page, and `tools/monkey_directed_v1.py` starts each session there (`verify/round16/directed_r16.py` is the model). `tools/monkey_labels_v1.py` checks every label under random use.

**Step 6. Ask the calculator: a probe program.** When the manual does not answer a question, or when the harness and the calculator might differ, write a probe: a small program that asks the calculator one question and shows or stores its answer. The 38 small programs in `diagnostics/` are ours: probes, and seeds that put test data into the calculator's lists before a tour. `KeyProbe_beta1.txt` counted the key presses that a waiting loop loses on the Virtual Calculator; `IconProbe_beta1.txt` found that the Prime draws a picture's pixel only where its alpha is 0; and `FinProbe_beta1.txt` found that the Finance functions are `TvmPMT` and its siblings on this firmware, not the names in HP's User Guide. Call a name that you are not sure of through `EXPR` inside `IFERR`, try an optional argument with each of its values, and write what the probe found into `tools/prime_facts_v1.py` and into this document.

**Step 7. HP's Virtual Calculator: the calculators' own firmware.** HP's Virtual Calculator 2.4.2 (build 2026-09-09) runs the same firmware as the G1 and the G2. For each new file:
1. **Check it.** In the Program Catalog (Shift, then Program), tap the program's name, which opens its text in the editor, and tap Check. "No errors in the program" is the pass.
2. **Keep the checked file before anything runs**, because a program's file keeps the values of its last run.
3. **Run it and tour it.** In the Program Catalog, move the highlight to the program with the up and down arrow keys and tap Run (a tap on the name would open the editor again). Go through every page, menu, form, refusal and help page, capture each screen, and read every number on it beside the harness's number for the same keys (`verify/round24/vc_numbers.py` and the later rounds' scripts of that name). Where the program draws at random, the calculator's random numbers are HP's own, so check each screen against itself: what it lists against what it draws.
4. **In a cloud workspace with no screen**, `tools/vc_cloud_v2/README.md` stands the calculator up under Wine in about ten minutes, and `VC=/tmp/vc python3 tools/vc_cloud_v2/check_all.py <Name>_beta_verNN ...` Checks programs one after another. HP's installer comes from HP: never commit it, or the patched program, to a repository.

Four cautions. About one key press in eight does nothing on the Virtual Calculator on a page that waits with `GETKEY` in a loop (`WAIT(-1)` loses none), so send a key again only after seeing that the screen did not change. Read the screen's title before pressing Shift and then Esc: in the Program Catalog those two keys delete every program with its file. Leave the calculator by Calculator, then Exit, which writes its files back. And the Virtual Calculator cannot settle a G1's speed, a key held down, two fingers or a real finger.

**Step 8. The real calculators.** Only a person at a calculator can say that a program ran on it. Every version gets a device checklist in its change note, ordered from the least risky step to the most. Roger runs them on his G1, his G2 and the HP Prime app on his iPad, and what he reports is recorded as tested by Roger, with the date and his words.

**Step 9. A second reader.** Before a new program is called finished, a reader who did not write it reviews it: an AI or a person who has not seen it being written. Codex's reviews of our pull requests found real faults in FishLab and FinanceLab. Each finding came with an example, and each example was run in the harness, or in the 12-digit model, before anything changed.

**Step 10. The record.** For each version: a change note, `docs/changes/<Name>_beta_verNN_CHANGES.md`, which says why the version was made, what changed with line numbers, how it was verified, what the gate said, what still needs checking on a calculator (the device checklist) and what is unresolved; the verify script and its saved output; a line in `verify/README.md`; and, when the calculator taught us something new, a new letter of this document. Say exactly where a thing was seen: "needs six lines" for what a model sets, and "showed" only for what a screen showed.

**A pass, as a checklist.**
- [ ] The gate ends `RESULT: PASS`, with 0 errors from the kit's linter.
- [ ] `case_scan_v3.py --strict` reports no errors, and `fleet_names_v2.py` over the fleet and the new file reports 0 collisions.
- [ ] `screen_text_v1.py` finds no places against the rules.
- [ ] The harness's smoke test gives no warnings and no `PPLError`.
- [ ] The verify script ends with 0 failures, and its output is saved beside it.
- [ ] The 12-digit model agrees, wherever numbers pass through many steps.
- [ ] The monkey test gives 1,000 of 1,000 OK, with directed runs for the pages that random keys seldom reach.
- [ ] The Virtual Calculator says "No errors in the program", the checked file is kept, and a tour has read the numbers on the screens.
- [ ] A change note with a device checklist is written.
- [ ] A person at a G1 or a G2 has run it, recorded as tested only when that person reports it.

**What these steps cannot tell you.** Whether a program is fast enough on a G1, how it feels under a finger, or whether a student understands what it shows. And none of it is the validation that software for real forensic, clinical or legal work needs, in which a program is tested on known samples under a laboratory's quality system and its limits are documented and certified. Ours are teaching programs.
