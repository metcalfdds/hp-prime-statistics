#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzzp.py -- round 81 (13 Dec 2026): Lessons Learned v7zzzp, written from v7zzzo.

It adds the block "What changed in v7zzzp" at the top, a rule to section 12 (the words on a screen are the book's),
a note to section 4 (what the Virtual Calculator showed of a form's help line) and to section 6 (a soft key named for
its page), rules 152 to 157 to section 14, and the round to section 15; and it points the links of README.md,
docs/README.md, START_HERE.md and CLAUDE.md at the new file.  v7zzzo leaves docs/ (git keeps it).

    python3 verify/round81/make_ll_v7zzzp.py
"""
import io, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, HERE)
import make_round81 as B
FACTS = json.load(open(os.path.join(HERE, 'facts.json')))          # what the Virtual Calculator showed, from vc_record.txt


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_ll_v7zzzp: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:80]))
    return s.replace(a, b)


s = io.open('docs/lessons-learned_v7zzzo.md', encoding='utf-8').read()

# ---- the header line ----
s = rep(s, '*Roger Metcalf & Claude · v7zzzo · 10 December 2026, round 80: what a printed manual\'s programs did on the Virtual Calculator (',
        '*Roger Metcalf & Claude · v7zzzp · 13 December 2026, round 81: the book\'s words on the screens of 48 programs, and how two runs are compared when only words change '
        '(v7zzzo · 10 December 2026, round 80: what a printed manual\'s programs did on the Virtual Calculator (', 'header')
# close the new parenthesis at the end of the header line
i = s.index('\n', s.index('*Roger Metcalf & Claude'))
assert s[:i].rstrip().endswith(')*') or s[:i].rstrip().endswith('*'), s[i - 40:i]
line = s[:i].rstrip()
s = (line[:-1] + ')*' if line.endswith('*') else line) + s[i:]

NEWV = ', '.join('%s %s' % (n, B.PROGRAMS[n][1].split('_beta_')[1].replace('ver', 'beta ver')) for n in sorted(B.PROGRAMS))
BLOCK = '''**What changed in v7zzzp** (13 Dec 2026; round 81, `verify/round81/README.md`). The words on the screens of 48 programs changed, and nothing else. Roger, of the book and then of the programs, 12 and 13 December 2026: "I don't like the use of the word "share" instead of "proportion"", "I don't like the reference to "chances" instead of probability", "Well,change the wording in the programs". Six rules came out of the round.

- **The words on a screen are the book's** (§12; §14 rule 152). A program says "probability" for the chance of something and "proportion" for a share of a whole. Where a sentence had chance do something, it says what is random: a random draw decides, picks or puts; counts and groups differ at random; dots fall at random, and "random scatter" makes a busy square; a test "cannot rule out random variation"; the dotted diagonal of a ROC square is "random guessing"; a database's "chance match" is a "random match", the word that RMP already has; two raters agree "by coincidence", and kappa's pe is the "expected agreement". The verb stays ("the two groups share one survival curve"), and so does a name (the magazine *Chance*). `verify/verify_round81_v1.py` (T2) reads every program of `programs/` for the two words, with a table of the texts that stay.
- **"Probability" is five letters longer than "chance"** (§13; §14 rule 153). On a help page whose lines already filled their 296 pixels, the new word pushed the last words of a line onto the next line, and so on to the end of the paragraph. `verify/round81/draft.py` moves the words down and stops when a paragraph would need one more line; in those few paragraphs the sentence was turned by hand (NetLab's "which are the same in every city"). A paragraph keeps its number of lines, because each line has its own place in the code, and a line is never broken inside an expression ("0.7 / 0.2 = 3.5" moved whole).
- **Where a label has no room, it is named for what it opens, or cut short honestly** (§6; §14 rule 154). A soft key has about 53 pixels: "Chance" fit and "Probability" does not, so RateLab's key is "Towns" (it opens the page of the 40 towns; the key back is "Cities") and ProfileLab's is "Father" (it opens "The probability that he is the father"). A column heading with 40 pixels reads "prob." under a line that says "probability" whole. A CHOOSE item of more than 30 characters is turned ("Right-bounce probability p"; "My counts D1, equally likely").
- **Two runs are compared by reading the NEW file back, one way** (§14 rule 155). To show that only words changed, the same random keys run on the old file and on the new one, and each new text is read back as its old text. The first script read both runs back, and a new line that was the beginning of its old line ("...and the" for "...and the share") turned the old run's line into "...and the share share". Read only the new run back. A text that equals a new text whole becomes its old text; a piece is read back inside a longer text only where the program glues it (a "+" stands beside it in the source, a variable holds it, or the routine that it is handed to glues it, as RiskLab's `rl_FairTop("...")` draws "Fairness: " and the text), because a menu's new item ("40 towns, one true rate") can stand inside a title that did not change. A soft key's label is not a drawn text: the rows of keys are compared in their own record. A heading that the program sets against its right edge starts at another x when its word changes, so compare where it ends.
- **The header's entry quotes the new words** (§14 rule 156). "Read back, the new file is the old file" failed for three programs because the entry that the build adds to the header quoted a new menu item, so the item stood twice in the file. Take the entry out first, then undo the replacements, the last one first.
- **A page that a program breaks into lines itself is built, not walked** (§14 rule 157). FitCheck's `fc_TL` breaks a paragraph at 46 characters and puts 14 lines on a page, so a longer word can add a line and push a page's last line onto a new page (round 17's thirteenth page of one word). `verify/round81/reflow_check.py` builds each such text in the harness from the old file and from the new one (`fc_Help()`, then the list `fcTL`) and compares the words, the lines, the pages and the first page of every section; the run of the same keys compares such a page word for word, with the spaces taken out.
- **What the Virtual Calculator showed** (§4, §6, §16). %(vc)s

''' % {'vc': FACTS['ll_vc']}
s = rep(s, '**What changed in v7zzzo** (10 Dec 2026; round 80).', BLOCK + '**What changed in v7zzzo** (10 Dec 2026; round 80).', 'what changed')

# ---- section 4: the help line ----
s = rep(s, 'Keep labels short ("Scores:") and put the detail in the help line and the form\'s title (v7zc).',
        'Keep labels short ("Scores:") and put the detail in the help line and the form\'s title (v7zc). ' + FACTS['ll_s4'], 'section 4')

# ---- section 12: the words ----
s = rep(s, '## 12 · Statistical wording\n\n',
        '## 12 · Statistical wording\n\n'
        '- **Probability and proportion, never chance and share** (v7zzzp; Roger, 12 and 13 Dec 2026, of the book and then of the programs). On a screen, the chance of something is its '
        '"probability", and a share of a whole is a "proportion". A sentence in which chance did something says what is random instead: "a random draw decides who gets the treatment", '
        '"the groups differ only at random", "random scatter alone reached 9 or more", "cannot rule out random variation", "dotted = random guessing", "a random match", "agreement beyond '
        'coincidence", "the expected agreement pe". Where the program has a word of its own for the random part, that word serves (RTMLab: "Every count is part level and part luck", so its '
        'slider is "Proportion that is luck"). The verb "to share" stays, and so does the name of the magazine *Chance* in a reference. The older entries of this section, written before the '
        'rule, keep their words.\n', 'section 12')

# ---- section 14: rules 152 to 157 ----
s = rep(s, '151. **`SIZE` for the length of a list, `DIM` only for a string** (v7zzzo).\n',
        '151. **`SIZE` for the length of a list, `DIM` only for a string** (v7zzzo).\n'
        '152. **"Probability" and "proportion" on a screen, never "chance" and "share"** (v7zzzp; §12): say what is random where chance did something; the verb "to share" and a name stay.\n'
        '153. **A longer word moves the end of its line down, and the paragraph keeps its number of lines** (v7zzzp): measure every new line at its widest, and never break a line inside an expression.\n'
        '154. **A label with no room is named for what it opens, or cut short honestly** (v7zzzp): a soft key "Towns" or "Father", a heading "prob." under a line that says the word whole.\n'
        '155. **To compare two runs when only words changed, read the new run back, one way** (v7zzzp): whole texts by equality, pieces only where the program glues them, soft keys in their own record, a right-aligned text by where it ends.\n'
        '156. **Take the header\'s new entry out before undoing a build\'s replacements** (v7zzzp): the entry quotes the new words.\n'
        '157. **Build a self-wrapped page in the harness from both files and count its lines and pages** (v7zzzp; `verify/round81/reflow_check.py`).\n', 'section 14')

# ---- section 15: the round ----
s = rep(s, '## 15 · Current fleet\n\n',
        '## 15 · Current fleet\n\n'
        '**Round 81, 13 December 2026 (v7zzzp): 48 programs of the main set have the next version, with the book\'s words on their screens** (`verify/round81/README.md`; starter pack v38, the '
        'Prime Loader v3e): ' + NEWV + '. The other 16 programs are as they were, and the entries below give each program\'s history.\n\n', 'section 15')

io.open('docs/lessons-learned_v7zzzp.md', 'w', encoding='utf-8').write(s)
os.remove('docs/lessons-learned_v7zzzo.md')
n = 0
for p in ('README.md', 'docs/README.md', 'START_HERE.md', 'CLAUDE.md'):
    t = io.open(p, encoding='utf-8', newline='').read()
    c = t.count('lessons-learned_v7zzzo.md')
    assert c >= 1, p
    io.open(p, 'w', encoding='utf-8', newline='').write(t.replace('lessons-learned_v7zzzo.md', 'lessons-learned_v7zzzp.md')); n += c
print('docs/lessons-learned_v7zzzp.md written (%d lines); %d links moved to it' % (s.count('\n'), n))
