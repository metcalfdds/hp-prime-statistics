#!/usr/bin/env python3
"""make_ll_v7zzzza.py -- builds Lessons Learned v7zzzza from v7zzzz (git b69f8fe) by exact replacements, each of which
must match exactly once.  24 Dec 2026.

v7zzzza adds what the check of every program from 21 to 24 December 2026 taught: rules 175 to 193 in section 14, the
four-point standard in section 17, and facts about the calculator in sections 3, 4, 6, 8, 9, 11 and 16.  It corrects one
wrong line: the 0 key is GETKEY 47, not 42.

    python3 verify/notes_2026-12-24/make_ll_v7zzzza.py           writes docs/lessons-learned_v7zzzza.md
    python3 verify/notes_2026-12-24/make_ll_v7zzzza.py --check   compares, and checks that nothing old was lost
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'docs', 'lessons-learned_v7zzzza.md')
old = s = subprocess.run(['git', '-C', REPO, 'show', 'b69f8fe:docs/lessons-learned_v7zzzz.md'],
                         capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')
V = 'v7zzzza'
gone = []          # old text that was replaced and not kept


def rep(a, b):
    """a, which stands once in the document, becomes b"""
    global s
    n = s.count(a)
    assert n == 1, (n, a[:100])
    s = s.replace(a, b)
    if a not in b:
        gone.append(a)


def before(a, new):
    rep(a, new + a)


# ---- the version line, and what changed ----
lines = s.split('\n')
head = '*Roger Metcalf & Claude · '
assert lines[1].startswith(head + 'v7zzzz · 22 December 2026, late night:') and lines[1].endswith(')*')
lines[1] = (head + V + ' · 24 December 2026: what the check of every program taught, and one wrong key code '
            'corrected (' + lines[1][len(head):-1] + ')*')
s = '\n'.join(lines)

before('**What changed in v7zzzz** (22 Dec 2026, late night).', '''\
**What changed in v7zzzza** (24 Dec 2026; `verify/notes_2026-12-24/README.md`). No program changed. From 21 to 24 December every program was held to one written standard and played on HP's Virtual Calculator, and many faults were found that the earlier rounds had missed. Roger, 24 Dec 2026, of what that taught: "And of course we need to put info in the Vol 4 and and lessons learned". The story and the single faults are in `docs/programmer-notes/HowTheProgramsWereTested.md` and `docs/programmer-notes/FaultsThatTaughtTheMost.md`. The rules that came out of them are here. Nothing in this version has been tried on a real G1 or G2.

- **A correction: the 0 key is `GETKEY` 47, not 42** (§6). 42 is the 1 key. This document had listed 42 as "verified", twelve programs used it, and the PC runner had it too, so every test passed.
- **Rules 175 to 193** (§14): the four-point standard, what a test must look at, what a screen may say, and how several sessions work on one collection.
- **The four-point standard, as a step of our testing** (§17, after Step 5).
- **Facts from the Virtual Calculator:** `STUDENT_CDF` below 1 degree of freedom, and what `POS` takes (§3); seven boxes to a page of a form, labels of 98 pixels, and a help line that is too wide (§4); a hidden picture has no size at first (§6); `urandom` and `RANDOM` start at the same place (§8); a whole number can reach Python a hair too low (§9); the list "Choose Prog Function", and the first tap on Run (§16).

''')

# ---- section 3 ----
rep('`STUDENT(2.5, 1)` take any df, and so do `STUDENT_CDF(2.5, 1)` (0.797969486361) and `STUDENT_ICDF(2.5, 0.9)` (1.7302509288);',
    '`STUDENT(2.5, 1)` take any df, and `STUDENT_CDF(2.5, 1)` (0.797969486361) and `STUDENT_ICDF(2.5, 0.9)` (1.7302509288) take a fraction **from 1 up (corrected in v7zzzza)**;')
before('- **`BINOMIAL`, the chance of exactly k, does not overflow** (v7zzzx;', '''\
- **`STUDENT_CDF` and `STUDENT_ICDF` refuse fewer than 1 degree of freedom** (v7zzzza; the Virtual Calculator, 22 Dec 2026, rounds 126 and 126b): "Error: Invalid input", and the program stops. TDist3D and StatDist both took 0.5 in their forms. Below 1 they now work out the tail with an incomplete beta function of their own.
- **`POS` takes a list, and nothing else** (v7zzzza; 18 calls on the Virtual Calculator, 23 Dec 2026, `verify/round138/probe/`). It gives the place of the first element that is equal, counted from 1, or 0. `POS({2,4,7,8,12,30,45,50},45)` = 7, and with 5 it is 0. A list inside a list is found; a part of an element is not. A string never equals a number: `POS({1,2},"1")` = 0. A string, a vector, a matrix or a number in the first place is an error; `INSTRING` searches a string. The harness used to search the text of the list and answered 17 where the calculator gives 0; a saved test holds it to the 18 answers now.
''')

# ---- section 4 ----
rep(' What the form does with a line wider than the screen was not looked at.',
    ' **A wider line is cut at the edge of the screen, with no "…"** (v7zzzza; round 100): lines of 299 and 317 pixels showed whole, and lines of 353 and 387 were cut. EpiStats lost the end of a number there: "0 to 10" for 0 to 100,000. **A label shows about 100 pixels** (the same round): keep it to 98.')
before('- **A negative number takes the change-sign key** (v7zx;', '''\
- **A form shows seven boxes to a page** (v7zzzza; DNAMixLR, round 124). The seventh Enter goes back to the first box, so an eighth number typed one after the other replaced the first, without a word. Ask for eight things in two forms of four.
- **The divide key makes a fraction in a form** (v7zzzza; CipherLab1, round 127). Typed into a text box, "15 03 / 24" came in as "15 (03/24)". Take what a student types apart yourself, and let a dot or a / end a word.
''')

# ---- section 6 ----
rep('Enter=30, +=50, −=45, 0=42. Route',
    'Enter=30, +=50, −=45, **0=47 (corrected in v7zzzza; it said 42, which is the 1 key)**. Route')
before('- **`BLIT_P(G0, G1)` with two arguments**', '''\
- **`G1` to `G9` have no size until a program gives them one** (v7zzzza; DNAMixLR, round 107). On a calculator that was just started, a page drawn into `G1` never came to the screen; after any other page had been open it did. Call `DIMGROB_P(G1, 320, 240, color)` on the way to every page. The small runner stops now when a program draws into a picture without a size.
''')

# ---- sections 8 and 9 ----
before('- **`math` extras:**', '''\
- **`urandom` starts at the same place each time the calculator is started** (v7zzzza; the Virtual Calculator, rounds 126 and 126b), so the first sample of the day was the same in StudRange, ErrorRate, NormExplorer and GaltonBoard. PPL's `RANDOM` goes on from where it was, but starts at the same place on a calculator that is new or was reset. Without a seed from the student, start both from `RANDOM` and the clock together: `RANDSEED(IP(900000*RANDOM)+TICKS MOD 100000+1)` in PPL (BloodLab, PhotoGramLab), and in Python `seed()` with a number made of the same two, read over the bridge (StudRange's Python block has the line).
''')
before('**`PYTHON(name, a, b, …)` passes values in `sys.argv`,', '''\
**A whole number can reach Python a hair too low** (v7zzzza; StudRange, round 107). 2,000 arrived a little below 2,000, `int()` cut it to 1,999, and the simulation never ran where MicroPython answers. MandelLab and ErrorRate had the same fault. Round it first: `int(x + 0.5)` for a number of 0 or more.

''')

# ---- section 11 ----
rep('- **Secant beats bisection when each evaluation is expensive.** 60 bisection steps versus ~9 secant iterations, with a warm start worth the two lines it costs.',
    '- **Secant beats bisection when each evaluation is expensive.** 60 bisection steps versus ~9 secant iterations, with a warm start worth the two lines it costs. **Keep it between two bounds, and say so when it did not finish** (v7zzzza; StudRange, round 126b). With 36 means or more at α = 0.01 the secant left the curve, gave up after 30 rounds and handed back its last guess: 7.0748 for 6.3156. A step that would leave the two bounds goes to the middle between them (BetaDistLab\'s `bdBQ` does this too).')
before('- **Guard moment existence** (Burr XII:', '''\
- **A curve drawn at fixed points misses what is narrower than the gap between them** (v7zzzza; GlassLab, rounds 124 and 125; BayesLab). Give each pixel column the lowest and the highest value inside it. With the tops alone, the valleys between the spikes were lost.
''')

# ---- section 14 ----
rules = '''\
175. **A program passes four points, in one version, on one date** (v7zzzza; Roger, 21 Dec 2026: "Yes, use that standard"; `verify/standard/README.md`): unusual entries were tried; the screen matches the math; each choice is explained on the screen; every fault found has a saved test. "Not checked" stands wherever nothing was run, and a new version starts again there. The earlier rounds had mostly asked whether a program runs, whether its screens fit, and whether ordinary examples agree with R, and a reading by hand still found a wrong number or a false statement in 26 of 96 programs (round 105).
176. **Test to the end of what the form takes, not to the end of the textbook's table** (v7zzzza). StudRange was tested with up to 20 means and takes 100; its critical values were wrong from about 36 on. This is rule 174 for the program's own arithmetic.
177. **A test ends on the page that the student sees** (v7zzzza). AnovaLab worked out Tukey's p for a pair rightly, 0.8985, and the page came back with Holm's, 0.6601. The test had looked at the first and never at the second. Follow every menu item to the page after it.
178. **A number that a program and its test both take from one note is not tested, and a doubt about a rule goes to the rule** (v7zzzza). §6 of this document said that the 0 key is 42. The programs and the runner both believed it. Sudoku's change note of 26 November 2026 had already written down that HP's key table says 47, and the line here stayed as it was for four weeks. Write the doubt into the rule itself on the day it comes up, and ask the calculator (rule 173).
179. **When the calculator stops where the runner went on, mend the runner first** (v7zzzza). See the old version fail in it, then mend the program, then run every other program. Taught to refuse an empty text in `INSTRING` and fewer than 1 df in `STUDENT_CDF`, the runner failed the old ResampLab, FinanceLab, TDist3D and StatDist at once.
180. **Open every page as the first page after a fresh start, and look for randomness on two calculators** (v7zzzza). DNAMixLR's plot came only after some other page had been open (§6). A random start that is always the same cannot be seen on one calculator; it takes two that are factory-clean.
181. **A fixed sentence is a claim about every result that can bring it up** (v7zzzza). Most of the false statements of rounds 105 to 122 were true for the example. "The risk falls" stood where BurrLab's curve only rises. Give each sentence its condition, and bring up a result on each side of the condition in the test.
182. **The page's own arithmetic chooses the decimals** (v7zzzza). A fixed number of them wrote b = 0.000 in BetaDistLab, a factor of 0.000 for 0.000157 in DNAMixLR and R² = 1.0000 for a fit that misses. Add decimals until two digits that count show, and until each line comes out as it is printed; BetaDistLab's `bdSh` and `bdMDig` are the models. Beside a word such as "reject", show enough of p to see why.
183. **Refuse, or say what was changed; never change a typed number without a word** (v7zzzza). DNAMixLR used 2.7 alleles as 2, BayesTree a count of 8.7 as 8, and StatDist answered 25 to 30 successes in 20 trials as exactly 20. A refusal names the numbers that are allowed.
184. **No number stands for "there is none"** (v7zzzza). EpiStats kept 999 for "undefined", so a real odds ratio of 999 read "undefined" and a missing one read 999.000. An SD of one value is not 0, and an LR from no locus at all is not 1. Keep a separate flag.
185. **Ask whether values are equal of the values, not of their SD** (v7zzzza). Seven values of 1/3 can differ in the twelfth digit of their sum and gave a t of about 400,000,000,000. TTestLab now asks whether `MIN` and `MAX` of the list are the same number.
186. **In a game with a seed, each round sets the random numbers from the seed and the number of the round** (v7zzzza; CoinLab, FishLab, CorrLab, MontyLab). With one stream for everything, a look at the page Many changed the rounds that followed, and two students with one seed no longer had the same game.
187. **Test a margin of error where it is hardest** (v7zzzza; PhotoGramLab, round 132). Its 95% ellipse passed 400 random markers, all of them near the baseline. Far out it held the right place 69% to 85% of the time.
188. **Measure a line with its final text, and lines drawn across a text too** (v7zzzza). A cut word looks cut; a cut number looks like another number. PowerViz wrote "^2/2" for "^2/22" because the width was taken before the commas went in, DNAMixLR "3.177" for 3.178E-4, and a red line through the first digit of 124.67 in NormExplorer left 24.67.
189. **Look at a mend as hard as at the fault** (v7zzzza). GlassLab's first mend brought back the tops of its curve and lost the valleys. BetaDistLab's longer number pushed a line to 316 pixels of 310. The mended page goes through the same checks, on the calculator too.
190. **A tool that stops must not read as a tool that found nothing** (v7zzzza; round 138). The gate printed "tally: clean" when its checker had crashed, because it only looked for error codes in what was printed. It says "DID NOT RUN" and fails now. Two runs at once must not share a temporary file. And a stop that comes from the runner itself is mended, not passed over: its wrong `POS` stopped PrimeRaceLab in 44 of 60 sessions of random use, so that use had tested little.
191. **A fault found in one program is looked for in all, the same day** (v7zzzza). `verify/standard/tests/test_AllPrograms.py` uses every program at random, and `test_VCCheck.py` looks in every program's text for the faults that only the Virtual Calculator had shown. The wrong 0 key was in twelve.
192. **Read a program's own notes before mending it, and leave its choices to the author** (v7zzzza). Three of the first five "faults" of round 105 were decisions with a reason, such as BayesTree's limit of 0.999. What was missing was the sentence on the screen. Eleven real choices went to Roger, who answered "Make all 11" (round 123).
193. **One session for one program, and one number for one file** (v7zzzza). On 22 December two sessions mended the same nine programs, and until one pull request was renumbered two different files could carry one name; on 24 December BetaDistLab was built twice. Look at the open pull requests and the shared log before the first line is changed. A version that is on the main branch never changes under its number.
'''
before('\n## 15 · Current fleet', rules)

# ---- section 16 ----
before('- **A file put into the calculator\'s folder is listed last in the Program Catalog, and the list wraps** (v7zzzk). The catalog lists', '''\
- **The first tap on Run may not start a file that was never checked** (v7zzzza; rounds 138 and 140). In round 138 such a file opened in the editor and did not run. In round 140, on a factory-clean calculator, the first tap on Run did nothing and the second ran it. The checked file ran at the first tap. So what goes to students is the checked file.
- **A program that exports more than one routine opens on a list, "Choose Prog Function"** (v7zzzza; round 100; EpiStats, CipherLab Parts 2 to 5). Enter takes the first, which is the right one, but the other name means nothing to a student. Export one routine where you can.
- **A program that opens one of HP's apps ends as it does so** (v7zzzza; NormExplorer, round 126b). While it was still running, its own menu came back over the Statistics app and took every key.
''')

# ---- section 17 ----
rep('`tools/prime_facts_v1.py` holds 18 facts that were seen on the calculator and that the harness had wrong,',
    '`tools/prime_facts_v1.py` holds 23 numbered entries (24 Dec 2026), nearly all of them things that were seen on the calculator and that the harness had wrong,')
before('**Step 6. Ask the calculator: a probe program.**', '''\
**Then the four-point standard** (v7zzzza; §14 rule 175; `verify/standard/README.md`). `python3 verify/standard/run_all.py` runs the saved tests of all programs, and `python3 verify/standard/run_all.py BayesTree` those of one. They use a second, smaller runner (`verify/round105/test/ppl.py` and `ppl2.py`) that shares no code with the harness. Beside the setup above they need R (`apt-get install -y r-base-core` on Ubuntu gives `Rscript`); without R, SciPy or hp-prime-kit 16 of the 127 stopped in a fresh workspace on 24 Dec 2026, and `run_all.py` counted each as failed, as it should. For a new program, copy `verify/standard/tests/test_BetaDistLab.py`: it works each page out again from the numbers that the page shows. The README of the standard lists the unusual entries for each kind of program. The result goes into `verify/standard/results.json` and nowhere else; `make_table.py` writes the table from it. This runner has no CAS and no MicroPython, and a pass in it is not a run on the calculator: after all programs had passed, the Virtual Calculator still showed eleven with a fault that mattered.

''')
before('- [ ] The Virtual Calculator says "No errors in the program", the checked file is kept,', '''\
- [ ] The four points of `verify/standard/README.md` pass, and `run_all.py` ends with 0 failed.
''')

if __name__ == '__main__':
    if '--check' in sys.argv:
        ok = open(OUT, encoding='utf-8').read() == s
        print('PASS' if ok else 'FAIL', ' the file is what this script writes')
        kept = [l for l in old.split('\n') if l.strip() and l not in s]
        cut = [l for l in kept if not any(g in l for g in gone) and not l.startswith(head)]
        print('PASS' if not cut else 'FAIL', ' every line of v7zzzz is still there, but for the %d lines with a correction' % (len(kept) - len(cut)))
        nums = [int(n) for n in re.findall(r'^(\d+)\. \*\*', s[s.index('\n## 14 '):s.index('\n## 15 ')], re.M)]
        good = nums[-19:] == list(range(175, 194)) and len(set(nums)) == len(nums)
        print('PASS' if good else 'FAIL', ' section 14 ends with rules 175 to 193, and no number is used twice')
        files = sorted(set(re.findall(r'`((?:verify|docs|tools|diagnostics)/[\w./-]+?)`', '\n'.join(l for l in s.split('\n') if l not in old))))
        miss = [f for f in files if not os.path.exists(os.path.join(REPO, f)) and '_v7zzz' not in f]
        print('PASS' if not miss else 'FAIL', ' the %d files that the new text names are in the repository' % len(files), miss or '')
        sys.exit(0 if ok and not cut and good and not miss else 1)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(s)
    print('written:', os.path.relpath(OUT, REPO), len(s.split('\n')), 'lines')
