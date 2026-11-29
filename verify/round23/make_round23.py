#!/usr/bin/env python3
"""make_round23.py -- Round 23 (28 Nov 2026): THE LABEL.  Builds each program's _beta_ver01 file from the version before it.

Roger, 28 Nov 2026, 17:45: "we need to now label our programs as '_beta' with a version number so we can start keeping up
with them ... the '_beta_ver01' name for example doesn't have to go in the manual"; 17:50: "I think we should show the
_beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the
book don't include the _beta or ver number."

Until this round the programs carried labels of three kinds (beta 1k, beta 15o, v2.7p), and the name in the Program
Catalog carried none.  From this round on every program of the book, and the bonus, is <Name>_beta_verNN: in the name of
its source file, in its header, in the line of its help or opening page that shows a version (ten programs have one), and
in the name that the Program Catalog shows (the starter pack and the Prime Loader give the file that name:
tools/make_starter_pack_v7.py, prime-loader/build_loader_v2u.py).  All 32 start at ver01, and a program's next change
makes it ver02.

WHAT THIS SCRIPT DOES TO A PROGRAM, and nothing else (every replacement is exact and is counted):
  1. the header's title line: the old label becomes "beta ver01", and a date in parentheses on that line becomes
     28 Nov 2026 (SampDist's header has no such line);
  2. a new entry at the head of the "what changed" block, which says that this is the old version under its new label;
  3. a quoted text that shows the version on the screen (SCREEN below): the old label becomes "beta ver01", and the
     date beside it, where there is one, 28 Nov 2026.  EpiStats' menu title keeps its 25 characters.  SurvLab's line
     had read "beta 1, 21 Oct 2026" since its first version, and is made right;
  4. CentralLimit, the one app: the header's install step names the copy CentralLimit_beta_ver01 (the name that the
     Application Library shows, under the icon, on two lines: seen on the Virtual Calculator, 28 Nov 2026).
The old file is read from git, at the commit before this round (BASE), so the script can be run again at any time; it
moves the file with git mv when the new one is not there yet, and stops if a replacement is not found exactly once.

RUN, from the repository's root:   python3 verify/round23/make_round23.py [--check]
  --check   builds nothing: reads the new files and says, for each, how it differs from the old one (the lines that
            changed and the lines that were put in), and stops if anything else differs.
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = '348f447ad7f015427ceda219de7e3fbada3d6a68'      # main before round 23 (pull request 40 merged)
NEW = 'beta ver01'
DATE = '28 Nov 2026'
# quoted texts that show a version on the screen: program -> [(old text, new text)]
SCREEN = {
    'AgreeLab':  [('"AgreeLab - beta 1j"', '"AgreeLab - beta ver01"')],
    'AnovaLab':  [('"AnovaLab - beta 1k"', '"AnovaLab - beta ver01"')],
    'BurrLab':   [('"BurrLab beta 1s: the long right tail"', '"BurrLab beta ver01: the long right tail"')],
    'EpiStats':  [('"EpiStats v1.7o ══════════"', '"EpiStats beta ver01 ═════"'),
                  ('{"EpiStats v1.7o",', '{"EpiStats beta ver01",')],
    'FitCheck':  [('"FitCheck - beta 1k"', '"FitCheck - beta ver01"')],
    'RankLab':   [('"RankLab - rank tests, beta 1l"', '"RankLab - rank tests, beta ver01"')],
    'ResampLab': [('"(C) 2026 Roger D. Metcalf; beta 1k 22 Nov 2026"', '"(C) 2026 Roger D. Metcalf; beta ver01 28 Nov 2026"')],
    'RiskLab':   [('"beta 1i, 22 Nov 2026.  Help is in the menu."', '"beta ver01, 28 Nov 2026.  Help is in the menu."')],
    'SurvLab':   [('"beta 1, 21 Oct 2026.  Help is in the menu."', '"beta ver01, 28 Nov 2026.  Help is in the menu."')],
}
EXTRA = {   # a comment that names the thing the label is part of
    'CentralLimit': [('//      tap Save, name the copy  CentralLimit , and tap OK twice.',
                      '//      tap Save, name the copy  CentralLimit_beta_ver01 , and tap OK twice.')],
}


def git(*a):
    return subprocess.run(['git'] + list(a), cwd=ROOT, capture_output=True, text=True)


def old_files():
    out = git('ls-tree', '-r', '--name-only', BASE, 'programs', 'extras/sudoku').stdout.split('\n')
    res = []
    for p in out:
        m = re.match(r'^(programs|extras/sudoku)/([A-Za-z0-9]+)_(beta\d+[a-z]*|v[\d.]+[a-z]*)\.txt$', p)
        if m:
            res.append((p, m.group(1), m.group(2), m.group(3)))
    return sorted(res, key=lambda t: t[2].lower())


def written(tag):
    return tag.replace('beta', 'beta ') if tag.startswith('beta') else tag


def entry(name, old_w, nscreen, app):
    code = ('no line of its code changed' if nscreen == 0 else
            'only the line that shows the version on the screen changed' if nscreen == 1 else
            'only the %d lines that show the version on the screen changed' % nscreen)
    where = ('the name that the Application Library shows under its icon (this is the book\'s one app)' if app else
             'the name that the Program Catalog shows')
    words = ('%s (%s): Round 23: THE LABEL, AND NOTHING ELSE.  Every one of the book\'s programs now carries the same '
             'kind of label, _beta_ver01, at the end of its file\'s name and of %s, so that anyone can see which version '
             'is on a calculator (Roger, 28 Nov 2026: "we need to now label our programs as \'_beta\' with a version '
             'number so we can start keeping up with them"; "show the _beta label in the catalog so they know what '
             'they\'ve got").  This program is %s %s under its new label: %s.  Its next change makes it _beta_ver02.  '
             'The entries below keep the labels that they were written under.' % (NEW, DATE, where, name, old_w, code)).split(' ')
    lines, cur = [], '//'
    for w in words:
        if len(cur) + 1 + len(w) > 112:
            lines.append(cur); cur = '//  '
        cur += ' ' + w
    lines.append(cur)
    return lines


def build(path, folder, name, tag):
    src = git('show', BASE + ':' + path).stdout
    assert src, path
    L = src.split('\n')
    old_w = written(tag)
    did = {'title': 0, 'screen': 0, 'extra': 0}
    # 3. the screen's lines, and 4. the extra comment lines
    for a, b in SCREEN.get(name, []):
        hits = [i for i, l in enumerate(L) if a in l and not l.strip().startswith('//')]
        assert len(hits) == 1 and L[hits[0]].count(a) == 1, (name, a, hits)
        L[hits[0]] = L[hits[0]].replace(a, b); did['screen'] += 1
    for a, b in EXTRA.get(name, []):
        hits = [i for i, l in enumerate(L) if l == a]
        assert len(hits) == 1, (name, a, hits)
        L[hits[0]] = b; did['extra'] += 1
    # 1. the title line
    entry_re = re.compile(r'^//\s*' + re.escape(old_w) + r'\b')
    title = [i for i, l in enumerate(L[:60]) if l.startswith('//') and old_w in l and not entry_re.match(l)]
    if name == 'SampDist':
        assert not title, title
    else:
        assert title, (name, 'no title line')
        i = title[0]
        assert L[i].count(old_w) == 1, (name, L[i])
        new = L[i].replace(old_w, NEW)
        new = re.sub(r'\(\d{1,2} [A-Z][a-z]{2} 2026\)', '(%s)' % DATE, new)
        L[i] = new; did['title'] = 1
    # 2. the new entry, before the first entry of the old label
    first = [i for i, l in enumerate(L[:400]) if entry_re.match(l)]
    assert first, (name, 'no entry of the old label')
    app = 'THIS IS AN APP' in src[:30000]
    ins = entry(name, old_w, did['screen'], app)
    assert all(ord(c) < 128 for l in ins for c in l)
    L[first[0]:first[0]] = ins
    return src, '\n'.join(L), did, len(ins), app, first[0]


def main():
    check = '--check' in sys.argv
    rows = []
    for path, folder, name, tag in old_files():
        new_path = '%s/%s_beta_ver01.txt' % (folder, name)
        old, new, did, nins, app, at = build(path, folder, name, tag)
        full = os.path.join(ROOT, new_path)
        if check:
            have = open(full, encoding='utf-8').read()
            assert have == new, (name, 'the file in the repository is not what this script builds')
        else:
            if not os.path.exists(full):
                r = git('mv', path, new_path)
                assert r.returncode == 0, r.stderr
            open(full, 'w', encoding='utf-8', newline='').write(new)
        # how the new file differs from the old one: take the lines that were put in out again, and the rest must be
        # the old file line for line, but for the lines that this script changed
        a, b = old.split('\n'), new.split('\n')
        ins = nins
        rest = b[:at] + b[at + nins:]
        assert len(rest) == len(a), (name, len(rest), len(a))
        changed = [k for k in range(len(a)) if a[k] != rest[k]]
        assert len(changed) == did['title'] + did['screen'] + did['extra'], (name, changed, did)
        rows.append((name, written(tag), 'app' if app else ('bonus' if folder != 'programs' else ''), len(b), ins, did['title'], did['screen'], did['extra']))
    print('%-13s %-9s %-5s %6s  %s' % ('program', 'was', '', 'lines', 'put in / title line / screen lines / other comment lines'))
    for r in rows:
        print('%-13s %-9s %-5s %6d  %d / %d / %d / %d' % r)
    print('%d programs %s; every other line of each is the old file\'s, character for character' % (len(rows), 'checked' if check else 'built'))


if __name__ == '__main__':
    main()
