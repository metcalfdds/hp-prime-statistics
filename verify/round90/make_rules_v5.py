#!/usr/bin/env python3
"""make_rules_v5.py -- builds version 5 of docs/ppl-rules-for-any-assistant.md from version 4 (git 97a2683) by exact
replacements, each of which must match exactly once.  Round 90, 16 Dec 2026.

Version 5 adds what the Lessons Learned found from v7zy to v7zzzw about writing PPL, corrects the one piece of advice
that round 88 showed to be wrong (writing a program as an app), brings section 12 up to our testing steps (Lessons
Learned section 17 in full), and makes the example program version 3 (the first line, the four Home settings, commas
in big numbers, a returned line, and an interval on two lines).  The example is checked by check_steps.py.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'docs', 'ppl-rules-for-any-assistant.md')
src = subprocess.run(['git', '-C', REPO, 'show', '97a2683:docs/ppl-rules-for-any-assistant.md'],
                     capture_output=True, text=True, check=True).stdout
s = src


def rep(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:90])
    s = s.replace(old, new)


# ---- the top note and how to use the file
i = s.index('*Version 4, 17 November 2026')
j = s.index('\n', i)
rep(s[i:j], "*Version 5, 16 December 2026: a distillation of the Lessons Learned (`docs/lessons-learned_v7zzzw.md`) for a "
    "model with a small context window: about 6,200 words of rules and of the steps by which we test a program, and a "
    "example program of about 150 lines. Flat rules, no history, no evidence; the long document has both. Every rule here was found on an HP "
    "Prime G1 or G2 running the 2026-09-09 firmware, or on HP's Virtual Calculator of the same build. Version 1 (5 "
    "November 2026) was made from v7q; version 2 added number-only input fields, the limits of `STRING` and "
    "`STUDENT_CDF`, the second-pass standard deviation, the built-in apps' lists, more on touch and on the Python bridge; "
    "version 3 added a menu's eight items and 31-character title and the box of a returned line; version 4 (17 November "
    "2026, from v7zx) added how a statistic's letter is written on the screen and the change-sign key in a form. Version 5 "
    "adds what the Lessons Learned found from v7zy to v7zzzw: the first line and the four Home settings that every "
    "program sets, the syntax that Check refuses (`MOD(a, b)`, `STEP -1`, a parameter named after a command, a variable "
    "spelled like a routine), lists (`SIZE`, arithmetic element by element, `DIFFERENCE`, `EQ`), how many of the 12 "
    "digits a screen may show, how a message box and `TEXTOUT_P` cut text, pictures inside a program, ordinary programs "
    "rather than apps, and the steps by which we test a program (section 12; Lessons Learned section 17 has them in "
    "full); its example is version 3. Roger Metcalf, 2026; written with AI assistance (Anthropic Claude).*")
rep("Ask for one small program at a time. Run `tools/ppl_gate_v1e.py` on what comes back and paste the error lines into "
    "the next turn. The example at the end passes the gate; ask the model to imitate it.",
    "Ask for one small program at a time. Run the checks of section 12 on what comes back (at the least the gate and the "
    "case scan) and paste their error lines into the next turn. The example at the end passes all of them; ask the model "
    "to imitate it. A program that passes every check on a PC can still fail on the calculator, so call it tested only "
    "after it has been Checked and run on HP's Virtual Calculator or on a calculator.")

# ---- 1. What PPL is
rep("prefix them (`tbCalc`, `tbShow`).\n",
    "prefix them (`tbCalc`, `tbShow`).\n"
    "- **Every program's first line is `#pragma mode( separator(.,;) integer(h32) )`**, which fixes the decimal point and "
    "the separators for that program whatever Home's settings are (a program without it stopped the Virtual Calculator at "
    "Run). **Every `EXPORT` routine then sets Home's four settings as its first statement after its `LOCAL` lines:** "
    "`HSeparator := 0; HFormat := 0; HAngle := 0; Entry := 0;` (digit grouping 123,456.789, Standard number format, "
    "Radians, Textbook entry). With a comma as Home's decimal mark, `STRING` writes a comma inside a running program too, "
    "and a routine that puts commas into big numbers then puts them into the decimals as well: 0.9772 came out as "
    "0,9,772.\n"
    "- **A program that students load is an ordinary program, not an app.** An app that arrives as files (dragged by the "
    "Connectivity Kit, or copied into the Virtual Calculator's folder) brings its program uncompiled, so the app opens on "
    "a view of its own until its program is pasted in again; an ordinary program is compiled the first time it runs.\n")
rep("Strings are `\"…\"`, `DIM(s)` is the length, `+` concatenates, `MID`, `LEFT`, `RIGHT`, `INSTRING` are the tools.",
    "`SIZE(L)` is a list's length (`DIM` of a list gives a list of 1s), and `L(0)` is its last element. Strings are "
    "`\"…\"`, `DIM(s)` is a string's length, `+` concatenates, `MID`, `LEFT`, `RIGHT`, `INSTRING` are the tools.")

# ---- 2. Structure and syntax
rep("- `LOCAL` lines carry at most **6 names**. Split longer lists across several `LOCAL` lines.",
    "- `LOCAL` lines carry at most **6 names**, our rule (the calculator takes 8 and refuses 9). Split longer lists across "
    "several `LOCAL` lines.")
rep("`STEP` is a keyword, so `FOR … STEP 4` is the only place it may appear.\n",
    "`STEP` is a keyword, so `FOR … STEP 4` is the only place it may appear.\n"
    "- **Count down with `DOWNTO`**: `FOR i FROM 10 DOWNTO 1 DO … END;`. `FOR i FROM 10 TO 1 STEP -1` runs no times at "
    "all, and Check does not say so.\n"
    "- **`MOD` goes between its two numbers**: `17 MOD 5` is 2. `MOD(17, 5)` is \"Syntax Error\" at Check.\n"
    "- **Define a helper above the first routine that calls it.** Our programs keep to this order, which needs no forward "
    "declaration. (A build of ours that called a routine defined further down the file was Checked and ran on the "
    "Virtual Calculator, so this is our habit rather than a limit that we have seen the calculator enforce.)\n"
    "- These pass a casual reading and are \"Syntax Error\" at Check: a file-level variable spelled exactly like a routine "
    "of the same file (`LOCAL tpCm;` beside a routine `tpCm`), a parameter named after a built-in command "
    "(`MAX` as a parameter), and `EXPORT` of one of Home's letters A to Z (`EXPORT G;`).\n")

# ---- 3. Names
rep("- Never use `K`, `X`, `A` to `Z` as loop or `MAKELIST` counters;",
    "- **No two names of one program may differ only in case** (`glOd` and `glOD`): the calculator matches names ignoring "
    "case and takes one for the other. Check a new name against the CAS's commands too, some of which the built-in list "
    "lacks (`idn`).\n"
    "- Never use `K`, `X`, `A` to `Z` as loop or `MAKELIST` counters;")

# ---- 4. Numbers and built-ins
rep("- `AND` and `OR` stop evaluating once the left side decides, so `DIM(s) > 0 AND INSTRING(s, \"a\") > 0` is safe.",
    "- `AND` stopped at a false left side when tried in Home, but nothing should depend on it inside a program: guard with "
    "a nested `IF`, `IF DIM(s) > 0 THEN IF INSTRING(s, \"a\") > 0 THEN … END; END;`.")
rep("- A trailing-zero stripper must check that the string contains a `.` first; `STRING(140000000000, 2, 1)` has none.\n",
    "- A trailing-zero stripper must check that the string contains a `.` first; `STRING(140000000000, 2, 1)` has none.\n"
    "- **Arithmetic on lists is element by element**: `+`, `-`, `*`, `/` and `^` work between two lists of one length and "
    "between a list and a number, and `MAX(L)` is the largest element. One statement then moves every element, which is "
    "far quicker than a loop. `DIFFERENCE(a, b)` is the symmetric difference: the elements of `a` that are not in `b` are "
    "`DIFFERENCE(a, INTERSECT(a, b))`. Compare two lists as sets with `EQ(SORT(a), SORT(b))`; `==` between two lists "
    "gives a list, not a yes or no.\n"
    "- **Show no more digits than the 12 keep.** A result worked out over many steps keeps about 10 of its 12 digits (one "
    "of our programs wrote 9,405,207,084 where the exact number is 9,405,207,088), so write a large result with three "
    "significant digits and a power of ten from the size at which a model of 12-digit arithmetic (Python's `decimal` "
    "module, each step in the program's order) finds its last digit going wrong. Set a value that is exactly 0 or 1 by the "
    "logic of the problem instead of working it out (an upper limit for k successes in k trials came out a hair below 1). "
    "A probability that is not certain stays below 1 on the screen (0.99999999999, never 100%).\n"
    "- **Keep a power of ten from 10^-499 to 10^499**: `FLOOR(LOG(x))` is 500 for the largest number the Prime holds, and "
    "10^500 is beyond its range. Read a number's digits by dividing it by that power, never from the fraction of its `LOG` "
    "(the fraction of `LOG(200)` can call 200 a 1). Where a small number is a difference from 1, use `EXPM1` and `LNP1`; "
    "where a small number stands by itself, work it out by itself, not as 1 plus something.\n"
    "- **`HAngle := 0` does not make `SIN` and `ASIN` work in radians when the current app has an Angle Measure of its "
    "own** (the Solve app set to Degrees). A program that uses trigonometry measures the unit, "
    "`ASIN(1) / 1.5707963267949`, and scales by it, and never reads `HAngle`.\n"
    "- **A command's name in HP's User Guide may not be the firmware's**: the 2025 guide names `CalcPMT`, which the "
    "2026-09-09 firmware refuses, because it knows the function as `TvmPMT`. Try an uncertain name through `EXPR` inside "
    "`IFERR` in a small test program first, with each value of any optional argument (the seventh argument of the Finance "
    "functions works the other way from the guide).\n"
    "- Check a value's `TYPE` before using it wherever a student could have put text or a list in its place.\n")

# ---- 5. Input and dialogs
rep("- `MSGBOX(text)` shows **5 lines**; the rest is lost. Longer output goes on a screen of your own.",
    "- `MSGBOX(text)` wraps its own words, at about 225 pixels of its 14-pixel font, and shows **5 lines**; a sixth line is "
    "lost without a mark, even from one sentence with no line break in it. Measure a long sentence with the glyph widths "
    "(section 6) before trusting it to a box. Longer output goes on a screen of your own.")
rep("- A guard message should teach: say what was wrong with the value and what would be right.",
    "- A guard message should teach: say what was wrong with the value and what would be right. A message box opens over "
    "the screen from which the program was started, not over the program's page, so the sentence names what it is about "
    "(the field, or the study) and gives the one rule that was broken, not every rule at once.\n"
    "- An `INPUT` form shows its numbers with Home's digit grouping, so a year 2020 shows as \"2,020\" there. In a form of "
    "several fields, Enter moves to the next field and OK closes the form.")

# ---- 6. Screens and graphics
rep("it returns the x just past the text.",
    "it returns the x just past the text. Its optional width argument, `TEXTOUT_P(text, G, x, y, font, colour, width)`, "
    "must be a whole number of 0 or more (\"Invalid input\" otherwise), and text past that width is dropped without a "
    "sign.")
rep("- Soft keys: `DRAWMENU({\"Edit\", \"Run\", \"\", \"\", \"\", \"Quit\"})` after the blit; it paints the bottom strip itself, "
    "so repeat it after every blit.",
    "- Soft keys: `DRAWMENU({\"Edit\", \"Run\", \"\", \"\", \"\", \"Quit\"})` after the blit; it paints the bottom strip itself, "
    "so repeat it after every blit (a `BLIT_P` of a whole page afterwards paints over the keys).")
rep("Keep text lines 14 pixels apart at font 2, and keep a statistic's name (\"t crit\") on one line.\n",
    "Keep text lines 14 pixels apart at font 2, and keep a statistic's name (\"t crit\") on one line. Lay out every text "
    "whose length depends on what a student types at its widest, size a table's columns for their widest number (often a "
    "small negative one), and where a label stands beside a mark whose place depends on the data, try the whole range of "
    "the data and keep the two apart.\n"
    "- **A picture inside a program**: a line `ICON name <the PNG file in hexadecimal>;` before the first routine holds it, "
    "and `BLIT_P(G0, x, y, \"name\")` draws it. **The Prime draws a pixel only where the PNG's alpha is 0**, the opposite "
    "of the PNG standard, so save the picture with alpha 0 (a tRNS chunk of zeros for a palette image, or an alpha channel "
    "of zeros); an ordinary PNG passes Check and draws nothing. A picture of 72 × 54 pixels in 64 colours takes about "
    "5,700 characters; keep pictures small.\n"
    "- `RECT()` with no arguments clears the screen to white, not black.\n")

# ---- 7. Waiting for a key or a touch
rep("- The footer must say only what the keys really do on that screen.",
    "- **A long job is counted before it is written.** A G1 takes about 0.17 ms for a PPL statement, so 26 statements for "
    "each of 1,000 points take about 4.4 seconds and 6 statements about 1 second. Aim for about 10 seconds or less at a "
    "program's usual size and a minute or less at its largest; show a box that says the job is running, read Esc every "
    "few seconds, and remember an Esc that comes before the job may stop, instead of dropping it.\n"
    "- On HP's Virtual Calculator about one key press in eight does nothing on a page that waits by polling `GETKEY`; "
    "`WAIT(-1)` loses none. Whether a G1 or G2 loses presses is not known.\n"
    "- The footer must say only what the keys really do on that screen.")
rep("Keep that string to about 100 characters: after a run from the Program Catalog the calculator shows it in a box of "
    "five lines of about 26 characters and drops the rest.",
    "After a run from the Program Catalog the calculator shows that string in a box of five lines, after the program's "
    "name, wrapped at spaces at about 180 pixels, and drops the rest. Set the longest string the program can return and "
    "keep it within five lines, end no line with a sign (write \"over 99.9%\", not \"> 99.9%\"), and write \"at time "
    "10.0\" rather than \"t = 10.0\" where the box might break the line at the `=`.\n"
    "- **To run a program from the Program Catalog, move the highlight to it with the up and down arrow keys and tap "
    "Run.** A tap on a program's name opens its text in the editor, where the key in Run's place is Check; press Esc to "
    "go back. Write a student's instructions that way.")

# ---- 10. The built-in apps
rep("Tell the student the setting instead, or write the program as an app.",
    "Tell the student the setting instead. Do not make the program an app for this: students cannot load an app simply "
    "(section 1).")
rep("- The matrices `M0` to `M9` can be read",
    "- **With a copy of Statistics 1Var as the current app, a program's `D1` is that copy's `D1`.** Read the student's "
    "lists only where the student asks for them, copy them, and keep a program's own lists in file-level variables, not "
    "in `D1` to `D9`, where students keep their data.\n"
    "- The matrices `M0` to `M9` can be read")
rep("reset that at the start of the main routine.\n",
    "reset that at the start of the main routine. A full calculator has little room, so set a large file-level list to "
    "`{0}` at Quit when the next run makes it again anyway.\n")

# ---- 11. Style
rep("- Version by letter (`beta 3e` to `beta 3f`); never change a file silently.",
    "- On the screen, write \"probability\" and \"proportion\", never \"chance\" or \"share\" (our book's rule): say what "
    "is random where chance did something.\n"
    "- Give every version the next number (our programs are labeled `Name_beta_verNN`); never change a file silently.")

# ---- 12. Before delivering a program, and how we test it
rep("## 12. Before delivering a program\n", "## 12. Before delivering a program, and how we test it\n")
rep("3. No comment inside a bracket; no lowercase `e` exponent; code ASCII; `<>`, never `!=`.",
    "3. No comment inside a bracket; no lowercase `e` exponent; code ASCII; `<>`, never `!=`; `a MOD b`; `DOWNTO` to count "
    "down; the first line and the four Home settings in place.")
rep("8. `python3 ppl_gate_v1e.py Program.txt` passes. If you can, run the monkey test too (`tools/monkey_v1b.py`): random "
    "keys, taps and odd typed values, a thousand times.",
    "8. Test it, in this order. The tools are in the repository https://github.com/metcalfdds/hp-prime-statistics, free "
    "for teaching and personal use and not to be sold, and the Lessons Learned, section 17, gives each step in full with "
    "its setup, what a pass looks like, and what the step cannot show.\n"
    "   1. **The gate**: `python3 ppl_gate_v1e.py Program.txt` ends `RESULT: PASS` (a \"PARSE FAIL\" at the √ sign, a "
    "`#RRGGBB:24h` colour, a forward declaration or a file-level variable after an `EXPORT` list is the checking kit's "
    "limit, not an error).\n"
    "   2. **The names**: `python3 tools/case_scan_v3.py --strict Program.txt` reports no errors, and "
    "`python3 tools/fleet_names_v2.py programs/*.txt Program.txt` reports 0 collisions with every other program.\n"
    "   3. **The PC harness**: `python3 tools/ppl_run_v3e.py Program.txt --call \"Name()\" --idle-key 4` runs it with no "
    "warning and no error, and a verify script calls each formula's routine through the harness "
    "(`h.execute('tbPVal(3.84)')`), compares it with SciPy or an exact answer, and drives every Esc, every Cancel and "
    "every refusal.\n"
    "   4. **The monkey test**: `python3 tools/monkey_v1b.py Program.txt \"Name()\" --runs 1000 --lists` ends with 1,000 "
    "of 1,000 runs OK: random keys, taps, drags, menu picks and odd typed values (0, negatives, 1E300, a list where a "
    "number belongs).\n"
    "   5. **HP's Virtual Calculator**: Check says \"No errors in the program\", and a run through every page shows what "
    "the harness showed, number for number.\n"
    "   6. **A person at a G1 or a G2** runs it. Only that person can say that it ran.\n"
    "\n"
    "   None of the PC checks is the calculator: they count in 16 digits where the Prime keeps 12, they have no Home "
    "settings, and their statistics commands are SciPy's, so agreement with SciPy there shows that a formula is right, "
    "not that the Prime's command agrees.")

# ---- 13. The example, version 3
i = s.index('## 13. A complete example that passes the gate')
s = s[:i] + open(os.path.join(HERE, 'example13_v3.md'), encoding='utf-8').read()

open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s.split()), 'words')
