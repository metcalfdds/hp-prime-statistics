#!/usr/bin/env python3
"""make_ll_v7zzzzb.py -- builds Lessons Learned v7zzzzb from v7zzzza (git 05e9281) by exact replacements, each of which
must match exactly once, and mends the same two rules on the page of PPL rules.  24 Dec 2026.

v7zzzzb corrects two lines about LOCAL that said more than the calculator does (local_probe/results.md).  The rules
themselves stay, as house rules.  The links to the document in five other files take the new name.

    python3 verify/round141/make_ll_v7zzzzb.py           writes docs/lessons-learned_v7zzzzb.md and the other files
    python3 verify/round141/make_ll_v7zzzzb.py --check   compares, and checks that nothing old was lost
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
BASE = '05e9281'
OLDNAME, NEWNAME = 'lessons-learned_v7zzzza', 'lessons-learned_v7zzzzb'
V = 'v7zzzzb'
gone = []          # old text that was replaced and not kept


def show(path):
    return subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + path], capture_output=True, check=True).stdout.decode('utf-8').replace('\r\n', '\n')


def rep(s, a, b):
    """a, which stands once in the text s, becomes b"""
    n = s.count(a)
    assert n == 1, (n, a[:100])
    if a not in b:
        gone.append(a)
    return s.replace(a, b)


# ---- Lessons Learned ----
old = s = show('docs/%s.md' % OLDNAME)
lines = s.split('\n')
head = '*Roger Metcalf & Claude · '
assert lines[1].startswith(head + 'v7zzzza · 24 December 2026:') and lines[1].endswith(')*')
lines[1] = (head + V + ' · 24 December 2026, night: two lines about `LOCAL` corrected after tests on the Virtual Calculator ('
            + lines[1][len(head):-1] + ')*')
s = '\n'.join(lines)

a = '**What changed in v7zzzza** (24 Dec 2026; `verify/notes_2026-12-24/README.md`).'
s = rep(s, a, '''\
**What changed in v7zzzzb** (24 Dec 2026, night; `verify/round141/local_probe/results.md`). Two lines of this document said more than the calculator does. The check of Volume IV against the calculator tried them with eleven small programs on the Virtual Calculator (software revision 15751). Both rules stay as house rules, and the checkers report them as before.

- **A correction: a `LOCAL` inside `IF`, `CASE` or `FOR` is not rejected** (§2). All four tests passed Check and ran with the right answers.
- **A correction: `LOCAL csC` is a syntax error at the top of a file, and passes inside a routine** (§5).

''' + a)

s = rep(s, '- **`LOCAL` inside `IF`/`CASE` is genuinely rejected.** Hoist it to the top of the function, splitting across several lines.',
        '- **`LOCAL` goes at the top of the function: a house rule, not a limit of the calculator (corrected in v7zzzzb).** This line said that a `LOCAL` inside `IF`/`CASE` "is genuinely rejected". On the Virtual Calculator (software revision 15751, 24 Dec 2026) a `LOCAL` inside `IF`, inside `CASE`, inside `FOR`, and inside `IF` and `ELSE` after another statement and with a value given, each passed Check and ran, with the right answers 1, 3, 6 and 7 (`verify/round141/local_probe/results.md`; ZT7, ZT13, ZT14, ZT15). No G1 or G2 was asked, and the old line names no calculator, date or test. The rule stays: hoist every `LOCAL` to the top of the function, splitting across several lines; `ppl_check_v5.py` reports any other place (E6).')

s = rep(s, 'This applies to LOCALs at file level and in functions, to EXPORT variables and to function names.',
        'This applies to LOCALs at file level and in functions, to EXPORT variables and to function names, **as a house rule (corrected in v7zzzzb): what the calculator rejects is the `LOCAL` at file level.** On the Virtual Calculator (software revision 15751, 24 Dec 2026) `LOCAL csC;` and `LOCAL csR, csC;` above `EXPORT` were "Syntax Error" again, while `LOCAL csR;` and `LOCAL zqR, zqC;` in the same place passed; inside a routine `LOCAL csC`, `LOCAL csR, csC, csX` and even `LOCAL CSC` passed Check and ran (`verify/round141/local_probe/results.md`). No program of ours uses such a name in either place, and the lint tools make no difference between the two.')

# ---- the page of PPL rules ----
ro = r = show('docs/ppl-rules-for-any-assistant.md')
r = rep(r, '- `LOCAL` is **only allowed at the top of a routine**, before any statement. A `LOCAL` inside `IF`, `FOR` or `CASE` is a syntax error. Declare at the top, assign later.',
        '- Put every `LOCAL` **at the top of its routine**, before any statement: our rule, and our checker reports any other place. (The Virtual Calculator accepted a `LOCAL` inside `IF`, `FOR` and `CASE` on 24 December 2026.) Declare at the top, assign later.')
r = rep(r, '`csC` is a syntax error because `CSC` is the cosecant;',
        '`LOCAL csC` at the top of a file is a syntax error because `CSC` is the cosecant (inside a routine the Virtual Calculator let it pass on 24 December 2026; do not rely on that);')
r = rep(r, '*Version 5, 16 December 2026: a distillation', '*Version 5, 16 December 2026, with two rules about `LOCAL` corrected on 24 December 2026: a distillation')

# ---- the links ----
LINKS = ['CLAUDE.md', 'START_HERE.md', 'docs/README.md', 'docs/README-history.md', 'docs/programmer-notes/README.md']
links = {}
for f in LINKS:
    t = show(f); assert OLDNAME in t, f
    links[f] = t.replace(OLDNAME, NEWNAME)

OUT = {'docs/%s.md' % NEWNAME: s, 'docs/ppl-rules-for-any-assistant.md': r}
OUT.update(links)

if __name__ == '__main__':
    if '--check' in sys.argv:
        ok = all(open(os.path.join(REPO, f), encoding='utf-8', newline='').read().replace('\r\n', '\n') == t for f, t in OUT.items())
        print('PASS' if ok else 'FAIL', ' the %d files are what this script writes' % len(OUT))
        kept = [l for l in old.split('\n') if l.strip() and l not in s]
        cut = [l for l in kept if not any(g in l for g in gone) and not l.startswith(head)]
        print('PASS' if not cut else 'FAIL', ' every line of v7zzzza is still there, but for the %d lines with a correction' % (len(kept) - len(cut)))
        rk = [l for l in ro.split('\n') if l.strip() and l not in r]
        print('PASS' if len(rk) == 3 else 'FAIL', ' the page of PPL rules: three lines changed, every other line is still there', len(rk))
        files = sorted(set(re.findall(r'`((?:verify|docs|tools|diagnostics)/[\w./-]+?)`', '\n'.join(l for l in s.split('\n') if l not in old))))
        miss = [f for f in files if not os.path.exists(os.path.join(REPO, f))]
        print('PASS' if not miss else 'FAIL', ' the %d files that the new text names are in the repository' % len(files), miss or '')
        gone_old = not os.path.exists(os.path.join(REPO, 'docs', OLDNAME + '.md'))
        left = subprocess.run(['git', '-C', REPO, 'grep', '-l', OLDNAME, '--', '.', ':!verify'], capture_output=True, text=True).stdout.split()
        print('PASS' if gone_old and not left else 'FAIL', ' the old file is gone, and no file outside verify/ names it', left or '')
        sys.exit(0 if ok and not cut and len(rk) == 3 and not miss and gone_old and not left else 1)
    for f, t in OUT.items():
        p = os.path.join(REPO, f); nl = '\n'
        if os.path.exists(p) and b'\r\n' in open(p, 'rb').read(): nl = '\r\n'
        open(p, 'w', encoding='utf-8', newline='').write(t.replace('\n', nl))
        print('written:', f, len(t.split('\n')), 'lines')
    o = os.path.join(REPO, 'docs', OLDNAME + '.md')
    if os.path.exists(o): os.remove(o); print('removed: docs/%s.md' % OLDNAME)
