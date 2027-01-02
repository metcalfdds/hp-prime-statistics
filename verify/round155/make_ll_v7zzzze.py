#!/usr/bin/env python3
"""make_ll_v7zzzze.py -- builds Lessons Learned v7zzzze from v7zzzzd (as main held it when the round began, git a47c1c24) by exact replacements,
each of which must match exactly once, and puts the same facts into the short rules.  2 January 2027, round 155.

v7zzzze has two facts that HP's Virtual Calculator showed while five new programs were checked (a variable of the file that is declared twice, and the
width of a soft key's word), two rules that the same five programs taught, and the two new tools in the steps of section 17.

    python3 verify/round155/make_ll_v7zzzze.py           writes docs/lessons-learned_v7zzzze.md and the other files
    python3 verify/round155/make_ll_v7zzzze.py --check   compares, and checks that nothing old was lost
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
BASE = 'a47c1c24'; OLDNAME, NEWNAME = 'lessons-learned_v7zzzzd', 'lessons-learned_v7zzzze'; gone = []
def show(path): return subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + path], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')


def rep(s, a, b):
    n = s.count(a); assert n == 1, (n, a[:100])
    if a not in b: gone.append(a)
    return s.replace(a, b)


old = s = show('docs/%s.md' % OLDNAME); L = s.split('\n'); head = '*Roger Metcalf & Claude · '
assert L[1].startswith(head + 'v7zzzzd · 31 December 2026') and L[1].endswith(')*')
L[1] = head + 'v7zzzze · 2 January 2027: a variable is declared once, and a soft key has room for 50 pixels (' + L[1][len(head):-1] + ')*'; s = '\n'.join(L)
a = '**What changed in v7zzzzd** (31 Dec 2026;'
s = rep(s, a, '''\
**What changed in v7zzzze** (2 Jan 2027; `verify/round155/README.md`). Five new programs were written from ideas in the old statistics programs of Roger's collection: LaunchLab, SlopeLab, SkewLab, AlarmLab, and BoneLab. HP's Virtual Calculator found two faults that every one of our PC tools had passed, the tours of the five programs taught two more rules, and the automatic review of the pull request taught a fifth.

- **A variable of the file is declared once** (§5; §14 rule 200; `tools/declared_twice_v1.py`; `tools/prime_facts_v1.py` fact 31). A name that is declared twice outside the routines is "Syntax Error" at Check.
- **A correction: a soft key's word has room for 50 pixels, not 53** (§6; §14 rule 201; `tools/softkey_fit_v1.py`; fact 32).
- **A count that grows with every tap is tried at its largest** (§14 rule 202).
- **A comparison on a page compares like with like** (§14 rule 203).
- **A check starts from the definition, and not from the program's own comparison** (§14 rule 204).

''' + a)
i = s.index('- **A variable of the file and a routine spelled exactly alike** (v7zzo; `tools/prime_facts_v1.py`, fact 13).'); j = s.index('\n', i)
s = s[:j] + '''
- **A variable of the file that is declared twice** (v7zzzze; `tools/prime_facts_v1.py`, fact 31). AlarmLab's first file had `LOCAL awMn;` among its colors (the minus sign) and `LOCAL awMn, ...;` again among its numbers, and Check said "Syntax Error". The harness ran the file, and the gate and `case_scan_v3.py --strict` passed it. Five small files tried on the Virtual Calculator on 2 January 2027 gave the whole rule: `LOCAL` twice, in two statements or in one, `EXPORT` and `LOCAL`, and `EXPORT` twice are each "Syntax Error"; the same letters in another case pass. `tools/declared_twice_v1.py` finds the names, and the harness refuses such a file now.''' + s[j:]
s = rep(s, '- **A soft key\'s label has about 53 pixels** (v7zzl). `DRAWMENU` cuts a label at the edge of its slot, a sixth of the screen: "Chances" showed as "Chance:" on the Virtual Calculator (ProfileLab\'s second file), and "Chance" fits. Measure a label at the glyph widths of `verify/round11/glyph_widths_vc.json` before it goes in.',
        '- **A soft key\'s label has about 50 pixels** (v7zzl; the number corrected in v7zzzze, which had 53, the width of the slot). `DRAWMENU` cuts a label at the edge of its button: "Chances" (52 pixels) showed as "Chance:" on the Virtual Calculator (ProfileLab\'s second file), "Headline" (57) as "Headlin" (AlarmLab\'s first file), and "Chance" (46) fits. `diagnostics/SoftProbe_beta1.txt` tried words of 48 to 57 pixels on 2 January 2027: up to 50 they stand whole, and from 52 on they lose a part of their last letter. The label is drawn in the largest of the three measured fonts, font 3. `python3 tools/softkey_fit_v1.py NEW.txt` measures every label with the glyph widths of `verify/round11/glyph_widths_vc.json`.')
a = '199. **A first activity names the button to tap or the line of the menu to choose, in the words that are on it** (v7zzzzc).'
i = s.index(a); assert s.count(a) == 1; j = s.index('\n', i)
s = s[:j] + '''
200. **Every variable of a file is declared once** (v7zzzze). Run `python3 tools/declared_twice_v1.py NEW.txt` before a file goes to the calculator. A program that is put together from parts (colors, helpers, the numbers of each page) gets a name twice easily, and only Check says so.
201. **A soft key's word is measured, not counted** (v7zzzze). "About eight letters" is not enough: "Settings" has 50 pixels and fits, and "Examples" has 60 and does not. `tools/softkey_fit_v1.py` measures the words in the source, and the harness puts a warning into its list for a word that a program puts together while it runs (`tools/prime_facts_v1.py`, fact 32). The layout check of round 154 measured the words in font 2, which is smaller than the font of the button.
202. **A count that grows with every tap is tried at its largest** (v7zzzze). LaunchLab adds 200 shuffles at each tap. Its sentence "In 1 of 200 shuffles, the 7 flights were 8.4 degrees colder or more." was whole, and the same sentence lost its last letter at 1,000 shuffles on the Virtual Calculator. The verify script now puts a large count into the program, draws the page, and looks at every text (`verify/round155/more_checks.py`, `big()`, with 99,800).
203. **A comparison on a page compares like with like** (v7zzzze). BoneLab's page of two bones set the mistakes of the line through two bones beside the mistakes of the line with one bone, which still had the undecided zone that the student had given it. So one bone looked better than two, because its hard cases had no answer. Count both in the same way, and ask of each comparison on a screen what else differs between its two numbers.
204. **A check starts from the definition, and not from the program's own comparison** (v7zzzze). The automatic review of pull request 202 found a fault in three of the five new programs after every check of ours had passed. LaunchLab took two groups of flights for separate when the warmest flight with damage was at or below the temperature of the coldest flight without damage. Its verify script sorted the flights with the same "at or below", so both were wrong in the same way when flights of both kinds were at one temperature. Find the answer in another way than the program does: fit the curve with a very steep slope and see whether it is better, or take numpy's median of all the changed numbers. Give each border a test of its own, too: a tie, a count of 0 after a count of 0, an even number of values, and values that are all the same. Then run each new check on the version with the fault, where it must fail (`verify/verify_LaunchLab_beta_ver02.py`, A3b and B11; `verify/verify_SkewLab_beta_ver02.py`, A7 and B11; `verify/verify_AlarmLab_beta_ver02.py`, B12).''' + s[j:]
s = rep(s, 'Then run four checks that the gate does not run:', 'Then run six checks that the gate does not run:')
a = '- `python3 tools/clear_words_v1.py NEW.txt` finds an instruction in the short form ("Ent = menu"); each is written as a whole sentence (rule 194).'
s = rep(s, a, a + '''
- `python3 tools/declared_twice_v1.py NEW.txt` finds a name that the file declares twice outside its routines, which is "Syntax Error" at Check (rule 200).
- `python3 tools/softkey_fit_v1.py NEW.txt` finds a soft key whose word is too wide for its button (rule 201).''')
s = rep(s, '`tools/prime_facts_v1.py` holds 23 numbered entries (24 Dec 2026), nearly all of them', '`tools/prime_facts_v1.py` holds 32 numbered entries (2 Jan 2027), nearly all of them')
s = rep(s, 'The 38 small programs in `diagnostics/` are ours: probes, and seeds', 'The small programs in `diagnostics/` are ours: probes, and seeds')
a = '- [ ] `clear_words_v1.py` finds no text in the short form, and a person has read every instruction on the screens.'
s = rep(s, a, a + '\n- [ ] `declared_twice_v1.py` finds no name declared twice, and `softkey_fit_v1.py` no word that is too wide for its button.')
a = '- [ ] The verify script ends with 0 failures, and its output is saved beside it.'
s = rep(s, a, a + ' It has a test for each border: a tie, two counts of 0 in a row, an even number of values, and values that are all the same (rule 204).')
ro = r = show('docs/ppl-rules-for-any-assistant.md')
a = '- These pass a casual reading and are "Syntax Error" at Check: a file-level variable spelled exactly like a routine of the same file (`LOCAL tpCm;` beside a routine `tpCm`),'
r = rep(r, a, a + ' a file-level variable that is declared twice (`LOCAL awMn;` in two places),')
a = '   2. **The names**: `python3 tools/case_scan_v3.py --strict Program.txt` reports no errors, and `python3 tools/fleet_names_v2.py programs/*.txt Program.txt` reports 0 collisions with every other program.'
r = rep(r, a, a + ' `python3 tools/declared_twice_v1.py Program.txt` finds no name declared twice, and `python3 tools/softkey_fit_v1.py Program.txt` no soft key whose word is wider than its button (50 pixels of the largest font, about seven letters).')
r = rep(r, 'corrected on 24 December 2026 and one on the words of an instruction added on 29 December 2026: a distillation', 'corrected on 24 December 2026, one on the words of an instruction added on 29 December 2026, and one on a name declared twice added on 2 January 2027: a distillation')
a = 'compares it with SciPy or an exact answer, and drives every Esc, every Cancel, and every refusal.'
r = rep(r, a, a + ' Find the right answer in another way than the program does, and give each border a test of its own: a tie, two counts of 0 in a row, an even number of values, and values that are all the same.')
LINKS = ['CLAUDE.md', 'START_HERE.md', 'docs/README.md', 'docs/README-history.md', 'docs/programmer-notes/README.md']
OUT = {'docs/%s.md' % NEWNAME: s, 'docs/ppl-rules-for-any-assistant.md': r}

if __name__ == '__main__':
    rd = lambda f: open(os.path.join(REPO, f), encoding='utf-8', newline='').read()
    if '--check' in sys.argv:
        ok = all(rd(f).replace('\r\n', '\n') == t for f, t in OUT.items()); bad = not ok
        print('PASS' if ok else 'FAIL', ' the %d files are what this script writes' % len(OUT))
        kept = [l for l in old.split('\n') if l.strip() and l not in s]; cut = [l for l in kept if not any(g in l for g in gone) and not l.startswith(head)]
        print('PASS' if not cut else 'FAIL', ' every line of v7zzzzd is still there, but for the %d lines that were changed' % (len(kept) - len(cut))); bad |= bool(cut)
        files = sorted(set(re.findall(r'`(?:python3 )?((?:verify|docs|tools|diagnostics)/[\w./-]+?)[ `]', '\n'.join(l for l in s.split('\n') if l not in old))))
        miss = [f for f in files if not os.path.exists(os.path.join(REPO, f))]; print('PASS' if not miss else 'FAIL', ' the %d files that the new text names are in the repository' % len(files), miss or ''); bad |= bool(miss)
        left = subprocess.run(['git', '-C', REPO, 'grep', '-l', OLDNAME, '--', '.', ':!verify'], capture_output=True, text=True).stdout.split(); g = not os.path.exists(os.path.join(REPO, 'docs', OLDNAME + '.md'))
        print('PASS' if g and not left else 'FAIL', ' the old file is gone, and no file outside verify/ names it', left or ''); sys.exit(1 if bad or left or not g else 0)
    for f in LINKS:                                                # the files that link to it are changed where they stand now
        t = rd(f); assert OLDNAME in t or NEWNAME in t, f
        if OLDNAME in t: open(os.path.join(REPO, f), 'w', encoding='utf-8', newline='').write(t.replace(OLDNAME, NEWNAME)); print('written:', f)
    for f, t in OUT.items(): open(os.path.join(REPO, f), 'w', encoding='utf-8', newline='\n').write(t); print('written:', f, len(t.split('\n')), 'lines')
    o = os.path.join(REPO, 'docs', OLDNAME + '.md')
    if os.path.exists(o): os.remove(o); print('removed: docs/%s.md' % OLDNAME)
