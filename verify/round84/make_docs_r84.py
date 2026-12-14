"""make_docs_r84.py : the documents of round 84 (14 December 2026).  No program changed.

Roger put CentralLimit on a calculator by hand, and two things came out of the afternoon:
  - a copy of the wrong app (Solve) holds the program's text and fails Check at line 1963, `Hwidth := cltMW;`;
  - he reported that a reset removed the app, so the README's reset now comes before the app is made.

Every replacement is exact and counted.  Run it once, from the repository's root, on a tree that has v7zzzq.
"""
import os, sys, subprocess

OLD, NEW = 'v7zzzq', 'v7zzzr'


def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:60], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


# ---- 1. Lessons Learned, the next letter
src, dst = 'docs/lessons-learned_%s.md' % OLD, 'docs/lessons-learned_%s.md' % NEW
assert os.path.exists(src) and not os.path.exists(dst)
subprocess.run(['git', 'mv', src, dst], check=True)

sub(dst, "*Roger Metcalf & Claude · v7zzzq · 13 December 2026, round 83: a label and a mark that must not meet (",
    "*Roger Metcalf & Claude · v7zzzr · 14 December 2026, round 84: an app's program in a copy of the wrong app (v7zzzq · 13 December 2026, round 83: a label and a mark that must not meet (")

BLOCK = '''**What changed in v7zzzr** (14 Dec 2026; round 84, `verify/round84/README.md`). No program changed. Roger put CentralLimit, the book's one app, on a calculator by hand with the Connectivity Kit, and three things were learned.

- **An app's program passes Check only in a copy of its own base app, and the line of the error tells that the copy is of another app** (§16; §14 rule 159). Roger, 14 Dec 2026, on his Virtual Calculator: "when I load it this way, I start on SYmbolic VIew", then "I get Syntax Error:  line 1963,   Blinking Cursor at start of line Hwidth := cltMW;", and then "I think I saved it from Solve". On the cloud Virtual Calculator (2.4.2) the text of CentralLimit beta ver02, unchanged, was put into four copies made with Apps → Save, and each was started and Checked (`verify/round84/captures/`):
  - a copy of **Statistics 1Var** opened on its Numeric view, and Check said "No errors in the program";
  - a copy of **Solve** opened on its Symbolic view, and Check said "Error: Syntax Error", with the cursor at the start of `Hwidth` on line 1963: both things that Roger saw;
  - a copy of **Statistics 2Var** opened on its Numeric view and gave the same error at the same place;
  - a copy of **Inference** opened on its Symbolic view and gave "Error: Syntax Error" with the editor's last line at 1960, `UNCHECK(1); CHECK(2);` (the cursor's place was not read).
  So in a copy of Solve or of Statistics 2Var the lines `H1 := {...}`, `H2 := {...}`, `Xmin`, `Xmax`, `Xtick`, `UNCHECK(1); CHECK(2);`, `Hmin` and `Hmax` passed, and `Hwidth` was the first name refused. (Checked as a plain program in the Program Catalog, v7zq, the same text stopped at `H1 := {...}`.) The Save box names the base on its second line, "Base App:", and it is filled from the app that is highlighted when Save is tapped; the copy keeps its base app's icon (Statistics 1Var's is a bar chart). Read the line before typing the name.
- **In the Application Library the second soft key reads Delete for a saved app that is not the current app, and Reset for the current app and for HP's own apps** (§16; the cloud Virtual Calculator, 14 Dec 2026). With the saved app CentralLimit_beta_ver02 current and highlighted the keys were Save, Reset, Sort, Start; with a saved app highlighted while another app was current they were Save, Delete, Sort, Start. What Reset does to a saved app's program was not tried.
- **Roger, 14 Dec 2026: "Why click reset? THat removes the Central Limit app"**, of the step that told him to reset the calculator after the text was pasted. Which reset, and on which calculator, he did not say. The rule of 27 Oct 2026 stands for its one case (an ordinary program called CentralLimit was on the calculator and was deleted: its routines stay in memory until a soft reset), and that reset is now made **before** the app is made, never after. No reset belongs in the steps for a calculator that never held the plain program.

'''
sub(dst, "**What changed in v7zzzq** (13 Dec 2026; round 83,", BLOCK + "**What changed in v7zzzq** (13 Dec 2026; round 83,")

R158 = "158. **Where a label stands beside a mark whose place depends on the data, sweep the data and ask that the two keep apart** (v7zzzq; ChaosLab beta ver03): the layout check compares texts with texts and does not see a line through a text.\n"
R159 = "159. **Before an app's program is pasted, read \"Base App:\" in the Save box; a syntax error at an app's own variable means that the copy was saved from another app** (v7zzzr; CentralLimit beta ver02): in copies of Solve and of Statistics 2Var, Check stopped at `Hwidth` on line 1963, and in a copy of Statistics 1Var it said \"No errors in the program\". A reset that the steps need is made before the app is made.\n"
sub(dst, R158, R158 + R159)

# ---- 2. the links to it
sub('README.md', 'docs/lessons-learned_v7zzzq.md', 'docs/lessons-learned_v7zzzr.md', 3)
sub('docs/README.md', '`lessons-learned_v7zzzq.md`', '`lessons-learned_v7zzzr.md`')
sub('START_HERE.md', 'docs/lessons-learned_v7zzzq.md', 'docs/lessons-learned_v7zzzr.md', 2)
sub('CLAUDE.md', 'then `docs/lessons-learned_v7zzzq.md` (or the newest letter)', 'then `docs/lessons-learned_v7zzzr.md` (or the newest letter)')
sub('CLAUDE.md', "Lessons Learned v7zzzq with rule 158) is the newest, round 82's",
    "Lessons Learned v7zzzq with rule 158) the one before it, round 82's")
sub('CLAUDE.md', "round 83's (13 Dec 2026: ChaosLab beta ver03,",
    "round 84's (14 Dec 2026: no program changed; Roger put CentralLimit on a calculator by hand, a copy that he had saved from Solve failed Check at line 1963, `Hwidth := cltMW;`, and the same text was Checked on the Virtual Calculator in copies of Statistics 1Var, Solve, Statistics 2Var and Inference, `verify/round84/README.md`; the README's steps for the app, written again by `verify/round84/make_docs_r84.py`; Lessons Learned v7zzzr with rule 159) is the newest, round 83's (13 Dec 2026: ChaosLab beta ver03,")

# ---- 3. the README's steps for the app
A1 = "> 1. **Delete any ordinary program called CentralLimit** from the calculator (Program Catalog → highlight it → Delete). It may be there from an earlier version, or from pasting it as a plain program by mistake.\n"
s = open('README.md', encoding='utf-8').read()
i = s.index(A1); j = s.index("> *Found the hard way on 27 October 2026, on the Virtual Calculator and then a G1.*\n")
j2 = j + len("> *Found the hard way on 27 October 2026, on the Virtual Calculator and then a G1.*\n")
assert s.count(A1) == 1 and 0 < j - i < 3000
STEPS = '''> 1. **If an ordinary program called CentralLimit is on the calculator, delete it, and then reset the calculator, before you make the app.** (Program Catalog → move the highlight to it with the up and down arrow keys → **More** → **Delete**. Then a soft reset: on the Virtual Calculator, its **Calculator menu → Reset**; on a G1 or G2, the reset button in the small hole on the back, with a straightened paper clip.) The plain program may be there from an earlier version, or from pasting the text as a plain program by mistake, and until the reset its routines stay in memory and the app keeps opening on its spreadsheet. **Make this reset before the app is made and not after it:** Roger reported on 14 December 2026 that a reset removed the app. A calculator that never held the plain program needs no reset at all.
> 2. **Make the app from Statistics 1Var, and from no other app:** Apps → move the highlight to **Statistics 1Var** with the arrow keys, *without opening it* → **Save**. The box that opens has two lines, and the second must read **Base App: Statistics 1Var**; if it names another app, tap Cancel and move the highlight again. Type the name `CentralLimit_beta_ver02` → **OK** twice. The copy has Statistics 1Var's icon, a bar chart.
> 3. **Paste the program into the app:** in the Connectivity Kit, Application Library → double-click CentralLimit_beta_ver02 → **Program** tab → select all → paste the whole of `programs/CentralLimit_beta_ver02.txt` → save.
> 4. **Check it on the calculator:** Apps → move the highlight to CentralLimit_beta_ver02 → **Start** (until its program has been Checked, the app opens on Statistics 1Var's own Numeric view). Press **Shift**, then **Program**: the first row of the Program Catalog reads `CentralLimit_beta_ver02 (App)`. Tap that row, which opens the program's text, and tap **Check**. It should say "No errors in the program"; tap OK and press Esc.
>    **"Syntax Error" at line 1963, `Hwidth := cltMW;`, means that the copy was saved from another app.** A copy of Solve gave exactly that on the Virtual Calculator, and so did a copy of Statistics 2Var (14 December 2026; a copy of Solve also opens on a Symbolic view). Delete the copy (Apps → start any other app → move the highlight to the copy → **Delete**) and begin again at step 2.
> 5. **Start it:** Apps → move the highlight to CentralLimit_beta_ver02 with the arrow keys → tap **Start**. You should see a welcome page and then its menu. If you see the spreadsheet instead, press the **View** key, which opens CentralLimit's own menu.
>
> *Found the hard way on 27 October 2026, on the Virtual Calculator and then a G1, and on 14 December 2026, when a copy saved from Solve would not pass Check ([the record](verify/round84/README.md)).*
'''
s = s[:i] + STEPS + s[j2:]
open('README.md', 'w', encoding='utf-8').write(s)
print('done')
