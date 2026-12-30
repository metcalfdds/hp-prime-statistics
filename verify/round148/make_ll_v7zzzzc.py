#!/usr/bin/env python3
"""make_ll_v7zzzzc.py -- builds Lessons Learned v7zzzzc from v7zzzzb (as main held it when the round began, git 7b773119) by exact replacements,
each of which must match exactly once, and puts the same rule on the page of PPL rules.  29 Dec 2026, round 148.

v7zzzzc has the rule for the words of a screen (an instruction is a whole sentence), which takes the place of the old short footer, the same
rule for forms, refusals and first activities, and the rules that the round's own slips taught.  The links to the document in the other files take the new name.

    python3 verify/round148/make_ll_v7zzzzc.py           writes docs/lessons-learned_v7zzzzc.md and the other files
    python3 verify/round148/make_ll_v7zzzzc.py --check   compares, and checks that nothing old was lost
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
BASE = '7b773119'; OLDNAME, NEWNAME = 'lessons-learned_v7zzzzb', 'lessons-learned_v7zzzzc'; gone = []
def show(path): return subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + path], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')


def rep(s, a, b):
    n = s.count(a); assert n == 1, (n, a[:100])
    if a not in b: gone.append(a)
    return s.replace(a, b)


old = s = show('docs/%s.md' % OLDNAME); L = s.split('\n'); head = '*Roger Metcalf & Claude · '
assert L[1].startswith(head + 'v7zzzzb · 24 December 2026') and L[1].endswith(')*')
L[1] = head + 'v7zzzzc · 29 December 2026: an instruction on a screen is a whole sentence (' + L[1][len(head):-1] + ')*'; s = '\n'.join(L)
a = '**What changed in v7zzzzb** (24 Dec 2026, night;'
s = rep(s, a, '''\
**What changed in v7zzzzc** (29 Dec 2026; `verify/round148/README.md`). Roger read the chart of TippettLab, whose two lines said "Drag the red line or press Left and Right. Tap LR= to type an LR", and wrote: "this is too cryptic--"Press Left or Right" WHAT? hands? buttons? arrows? and "Tap LR = " needs more explanaition--is there a "LR = " button? Does the student enter a number? What? ... you need to fix ALL the ... screens so it is CLEAR what to do". Round 148 wrote every instruction again in 100 programs.

- **An instruction on a screen is a whole sentence** (§13; §14 rule 194; `tools/clear_words_v1.py`). It takes the place of the short footer of 16 October 2026, `+/- = n, tap top = redraw, Ent = menu, Esc = quit`, which every program had.
- **What a finger can tap looks like a button and is named by the word on it** (§14 rule 195).
- **A routine's name is looked for in every folder, and in the tools, before it is given** (§14 rules 196 and 197).
- **The line at the bottom of a form, a refusal and the first activity of a program say what to do as well** (§14 rules 198 and 199).

''' + a)
s = rep(s, '**The canonical footer is CentralLimit\'s**: comma-separated, spaces round `=`, dodger blue — `+/- = n, tap top = redraw, Ent = menu, Esc = quit`. Four other forms were in use on 16 Oct 2026 (colons, no spaces, space-separated, grey); the fix versions adopt this one.',
        '**The footer is a sentence, or two short ones, in dodger blue (since v7zzzzc)**: "Drag the red line to move it.  Press Enter for the menu." It names the arrow keys, the Enter and Esc keys and the buttons as a student sees them, and it says what happens (§14 rule 194). Until 29 December 2026 it was CentralLimit\'s short form, `+/- = n, tap top = redraw, Ent = menu, Esc = quit`, which Roger found too cryptic for a student. A screen of 320 pixels has room for about 65 letters of font 1, so a footer names the one or two things that a student does there, and the menu and Help have the rest.')
a = '193. **One session for one program, and one number for one file** (v7zzzza).'
i = s.index(a); assert s.count(a) == 1; j = s.index('\n', i)
s = s[:j] + '''
194. **An instruction on a screen is a whole sentence** (v7zzzzc; round 148; Roger, 29 Dec 2026: "it is CLEAR what to do"). It begins with what to do (Press, Tap, Drag, Type), names the thing as a student sees it, and says what happens. Write "Press the left or right arrow key to move the line", not "Left/Right = move"; "Press any key or tap the screen to go back", not "any key or tap = back"; "Press Enter for the menu", not "Ent = menu"; "Tap a bar to read it", not "tap bar = info"; "button", not "soft key", which is HP's word. Where a number is typed, the screen says so: "Tap Type an LR to type your own LR." `python3 tools/clear_words_v1.py FILE` finds the short forms, and `--list` prints every text that names a key, a touch or a button, for a person to read: the tool cannot tell whether a sentence is a clear one.
195. **What a finger can tap looks like a button, and the text calls it by the word on it** (v7zzzzc). TippettLab said "Tap LR = to type an LR" of a red number at the right of the chart, which did not look like something to tap. It has a button now, Type an LR.
196. **Look for a routine's name in every folder before giving it** (v7zzzzc). All programs on a calculator share one pool of names, matched ignoring case, and `fleet_names_v2.py programs/*.txt` does not see the Math Labs: TippettLab's `tpFrHelp` was TwinPrimeLab_Claude's `TPFrHelp`. Run it over `programs/`, `candidates/`, `extras/`, `math-theory-claude/` and `cipherlab/` together.
197. **A name may be read by a tool** (v7zzzzc). The runner of the saved tests knows a program's page "try this first" by a routine whose name ends in `FrNote`. The first new name, `tpFmNote`, passed the gate and stopped two tests; `tpLrFrNote` keeps the ending. Search `tools/` and `verify/` for the end of a name before changing it.
198. **The line at the bottom of a form says what to type, and a refusal says what to type instead** (v7zzzzc). The fourth part of an `INPUT` is the only place where a form can say it. Write "From 0 to 10,000", "People with the disease who test positive" and "Error df, 1 to 1,000, or type 0 for infinity", never "0 < p < 1", "TP: Disease+ & Test+" or "0 = ∞; PPL: 3+". Write "p must be between 0 and 1.", never "Error: 0 < p < 1". The calculator shows the line in font 3 across the screen, so keep it under 314 pixels (`forms` in `verify/round148/build.py` measures it).
199. **A first activity names the button to tap or the line of the menu to choose, in the words that are on it** (v7zzzzc). "Change the correlation" does not say how. "Tap the ρ− or the ρ+ button to change the correlation" does. `verify/standard/tests/test_FirstRun.py` looks for each of these names in the program's other texts, so that a button that takes a new name does not leave the first page behind.''' + s[j:]
a = '- `python3 tools/screen_text_v1.py NEW.txt` reads every quoted string for the book\'s rules on a statistic\'s letter (p-value, t-test, (n - 1) in parentheses of its own).'
s = rep(s, a, a + '\n- `python3 tools/clear_words_v1.py NEW.txt` finds an instruction in the short form ("Ent = menu"); each is written as a whole sentence (rule 194).')
s = rep(s, 'Then run three checks that the gate does not run:', 'Then run four checks that the gate does not run:')
a = '- [ ] `screen_text_v1.py` finds no places against the rules.'
s = rep(s, a, a + '\n- [ ] `clear_words_v1.py` finds no text in the short form, and a person has read every instruction on the screens.')
ro = r = show('docs/ppl-rules-for-any-assistant.md')
a = '- On the screen, write "probability" and "proportion", never "chance" or "share" (our book\'s rule): say what is random where chance did something.'
r = rep(r, a, a + '\n- **An instruction on the screen is a whole sentence**: it begins with what to do, names the thing as a student sees it, and says what happens. "Press the left or right arrow key to move the line", never "Left/Right = move"; "Press Enter for the menu", never "Ent = menu"; "button", never "soft key". Where a number is typed, the screen says so.')
r = rep(r, 'with two rules about `LOCAL` corrected on 24 December 2026: a distillation', 'with two rules about `LOCAL` corrected on 24 December 2026 and one on the words of an instruction added on 29 December 2026: a distillation')
r = rep(r, 'TEXTOUT_P("Any key or a tap: quit", G1', 'TEXTOUT_P("Press any key or tap the screen to quit.", G1')
r = rep(r, '// TBL2X2 - version 3\n', '// TBL2X2 - version 4\n')
LINKS = ['CLAUDE.md', 'START_HERE.md', 'docs/README.md', 'docs/README-history.md', 'docs/programmer-notes/README.md']
OUT = {'docs/%s.md' % NEWNAME: s, 'docs/ppl-rules-for-any-assistant.md': r}

if __name__ == '__main__':
    rd = lambda f: open(os.path.join(REPO, f), encoding='utf-8', newline='').read()
    if '--check' in sys.argv:
        ok = all(rd(f).replace('\r\n', '\n') == t for f, t in OUT.items()); bad = not ok
        print('PASS' if ok else 'FAIL', ' the %d files are what this script writes' % len(OUT))
        kept = [l for l in old.split('\n') if l.strip() and l not in s]; cut = [l for l in kept if not any(g in l for g in gone) and not l.startswith(head)]
        print('PASS' if not cut else 'FAIL', ' every line of v7zzzzb is still there, but for the %d lines that were changed' % (len(kept) - len(cut))); bad |= bool(cut)
        files = sorted(set(re.findall(r'`(?:python3 )?((?:verify|docs|tools|diagnostics)/[\w./-]+?)[ `]', '\n'.join(l for l in s.split('\n') if l not in old))))
        miss = [f for f in files if not os.path.exists(os.path.join(REPO, f))]; print('PASS' if not miss else 'FAIL', ' the %d files that the new text names are in the repository' % len(files), miss or ''); bad |= bool(miss)
        left = subprocess.run(['git', '-C', REPO, 'grep', '-l', OLDNAME, '--', '.', ':!verify'], capture_output=True, text=True).stdout.split(); g = not os.path.exists(os.path.join(REPO, 'docs', OLDNAME + '.md'))
        print('PASS' if g and not left else 'FAIL', ' the old file is gone, and no file outside verify/ names it', left or ''); sys.exit(1 if bad or left or not g else 0)
    for f in LINKS:                                                # the files that link to it are changed where they stand now
        t = rd(f); assert OLDNAME in t or NEWNAME in t, f; open(os.path.join(REPO, f), 'w', encoding='utf-8', newline='').write(t.replace(OLDNAME, NEWNAME)); print('written:', f)
    for f, t in OUT.items(): open(os.path.join(REPO, f), 'w', encoding='utf-8', newline='\n').write(t); print('written:', f, len(t.split('\n')), 'lines')
    o = os.path.join(REPO, 'docs', OLDNAME + '.md')
    if os.path.exists(o): os.remove(o); print('removed: docs/%s.md' % OLDNAME)
