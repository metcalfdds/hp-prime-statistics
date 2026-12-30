#!/usr/bin/env python3
"""build.py [--dry] [--quiet] [Name ...]: round 150, the serial comma (the Oxford comma) on every screen. In a list of three or more things a
comma stands before the last "and" or "or". Roger, 30 December 2026: "House style is to use the Oxford comma--sweep everything for that".

commas.json has each place: the line and the column in the file that main held when the round began (BASE), with the text before and after it,
and the build stops when a text there is another one. head() puts the comma into the lines that every program's head shares (the credit and
the disclaimer). EXTRA has the texts that needed more than a comma. The script also writes the number of the version and the note at the head of
the file.

Each changed text is measured before the file is written, with round 148's measure(): it must fit the room that the program gives it."""
import glob, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
R148 = os.path.join(REPO, 'verify', 'round148'); sys.path.insert(1, R148); _s = importlib.util.spec_from_file_location('build148', os.path.join(R148, 'build.py'))
b148 = importlib.util.module_from_spec(_s); _s.loader.exec_module(b148)      # round 148's build: its measure() and its helpers
BASE = '1adc5e2c'; DAY = '30 Dec 2026'                                       # main after pull request 195
git, cut = b148.git, b148.cut
TREE = [p for d in ('programs/', 'candidates/', 'extras/showcase/', 'extras/games/', 'extras/sudoku/', 'extras/retro/', 'math-theory-claude/', 'cipherlab/')
        for p in git('ls-tree', '--name-only', BASE, d).split()]
OLD = {re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(p)): p for p in TREE if re.search(r'^\w+_beta_ver\d\d\.txt$', os.path.basename(p))}
MAIN = [n for n, p in OLD.items() if p.startswith('programs/')]
OLD.update({re.sub(r'\.txt$', '', os.path.basename(p)): p for p in TREE if re.search(r'Lab\d?_Claude\.txt$', p)})
C = json.load(open(os.path.join(HERE, 'commas.json'), encoding='utf-8'))
OLD = {n: p for n, p in OLD.items() if n in C}                                # three programs have no such list and keep their files
b148.BASE, b148.OLD, b148.MAIN = BASE, OLD, MAIN                              # measure() reads the old file through these
# texts that needed more than a comma
EXTRA = {'EpiStats': [("kappa, McNemar (b vs c only), Yule's Q and Y.", "kappa, McNemar (b vs c only), and Yule's Q and Y.")],
         'RankLab': [('its value, group, and midrank, and for a"', 'its value, group, and midrank, and for"'), ('"*tie which ranks were averaged.', '"*a tie which ranks were averaged.')],
         'CipherLab4_Claude': [('+C4Fmt(C4Count(3))+".  Orange: 2^b', '+C4Fmt(C4Count(3))+". Orange: 2^b')],
         'GaltonBoard': [('gbLn("Teaching aid only. Not validated for clinical, forensic, or legal use.", 136, gbRED);',
                          'TEXTOUT_P("Teaching aid only. Not validated for clinical, forensic, or legal use.", G1, 10, 136, 1, gbRED, 304);')]}
# the warning on the first screen is 303 pixels wide with its comma, and the frame of the page stands at 315: where it began at 12 or 14 it begins at 10
WARN = re.compile(r'(TEXTOUT_P\("Teaching aid only\. Not validated for clinical, forensic, or legal use\.", ?G1, ?)1[24](, ?)')
# texts that measure() cannot place, because the program breaks them into lines itself or puts them into a message box: looked at one by one
WRAPPED = {('AgreeLab', 'Fleiss, Cohen, & Everitt (1969). A'), ('AgreeLab', 'Byrt, Bishop, & Carlin (1993): po'), ('BurrLab', 'Rossi, Berk, & Lenihan (1980) via'), ('CheckLab', 'must be 2, 3, or 4'),
           ('FitCheck', '1, 2, or 5 times'), ('FitCheck', 'Days in 1991'), ('FitCheck', 'Rossi, Berk, & Lenihan'), ('FitCheck', 'Illustrative numbers: 100 groups'), ('SampDist', 'is too small next to')}
FRNOTE = 'Teaching aid only. Not validated for clinical, forensic, or legal use.'        # in a call of FrNote, which draws it at 10 with room for 304
HEAD = [(r'direction, decisions( and all)', 2), (r'code, drafting( and source)', 2), (r'forensic, clinical( or legal)', 2), (r'clinical, forensic( or legal)', 2)]
NOTE_ = ('THE OXFORD COMMA.  Roger, 30 Dec 2026: "House style is to use the Oxford comma--sweep everything for that".  In a list of three or more '
        'things on a screen a comma now stands before the last "and" or "or".  No calculation and no key changed.')


MOVED = set()


def head(L):
    "the credit and the disclaimer at the head of a file, where the words may run over two lines: gives the number of commas"
    e = next(i for i, l in enumerate(L) if l.strip() and not l.startswith(('//', '#pragma'))); t = ''; pos = []
    for i, l in enumerate(L[:e]):
        m = re.match(r'//\s*', l); k = m.end() if m else len(l)
        for j in range(k, len(l)): t += l[j]; pos.append((i, j))
        t += ' '; pos.append((i, len(l)))
    t2 = re.sub(r'\s', ' ', t); at = set()
    for p, _ in HEAD:
        for m in re.finditer(p.replace(' ', ' +'), t2, re.I): at.add(pos[m.start(1)])
    for i, j in sorted(at, reverse=True): L[i] = L[i][:j] + ',' + L[i][j:]
    return len(at)


def reword(name, L):
    ch = set(); miss = []
    for i, c, a, z in sorted(C[name], key=lambda x: (x[0], x[1]), reverse=True):
        l = L[i - 1]
        if l[max(0, c - 24):c] != a or l[c:c + 16] != z: miss.append((i, c, a, z)); continue
        L[i - 1] = l[:c] + ',' + l[c:]; ch.add(i - 1)
    for o, n in EXTRA.get(name, []):
        k = [i for i, l in enumerate(L) if o in cut(l)[0]]
        if len(k) != 1: miss.append((o, len(k))); continue
        L[k[0]] = L[k[0]].replace(o, n); ch.add(k[0])
    for i, l in enumerate(L):
        L[i], c = WARN.subn(r'\g<1>10\2', l)
        if c: ch.add(i); MOVED.add(name)
    if name == 'GaltonBoard': MOVED.add(name)
    return ch, miss


def bump(name, path, L):
    NOTE = NOTE_ + ('  The line of warning on the first screen begins a few pixels farther left, so that it fits its frame.' if name in MOVED else '')
    if path.endswith('_Claude.txt'):                                         # a lab keeps its file name: the version stands in its head and on its first page
        k = [i for i, l in enumerate(L) if l.startswith('// Version ')][0]; m = re.match(r'// Version (\d)\.(\d+), ', L[k]); assert len(m[2]) == 2, (name, L[k])
        o = m[1] + '.' + m[2]; nw = '%s.%02d' % (m[1], int(m[2]) + 1); c = 0
        L[k:k] = b148.wrap_note(NOTE, '// Version %s, %s, Roger D. Metcalf and Claude, round 150:' % (nw, DAY))
        for i, l in enumerate(L):
            code, com = cut(l)
            if 'ersion %s, December 2026' % o in code: L[i] = code.replace('ersion %s, ' % o, 'ersion %s, ' % nw) + com; c += 1
        assert c == 1, (name, 'version on the page', c); return nw, c
    old = int(re.search(r'_beta_ver(\d\d)\.txt$', path)[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (name, 'head', k)
    L[k[0]:k[0]] = b148.wrap_note(NOTE, '// %s (%s): Round 150:' % (nw, DAY))
    for i, l in enumerate(L[:45]):
        m = re.match(r'^(// [A-Z0-9 ]+ - )beta ver\d\d(\s+\(\d\d \w+ \d{4}\))?(.*)$', l)
        if m: L[i] = m[1] + nw + ('  (%s)' % DAY if m[2] else '') + m[3]; break
    c = 0
    for i, l in enumerate(L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue
        code, com = cut(l)
        if o in code: L[i] = code.replace(o, nw) + com; c += 1
        elif '"ver%02d, ' % old in code: L[i] = code.replace('"ver%02d, ' % old, '"ver%02d, ' % (old + 1)) + com; c += 1      # DisparityLab's last page breaks its line inside the label
    return old + 1, c


def build(name, dry):
    path = OLD[name]; raw = git('show', BASE + ':' + path); nl = '\r\n' if '\r\n' in raw else '\n'; L = raw.replace('\r\n', '\n').split('\n')
    H = b148.helpers(L); ch, miss = reword(name, L); texts, bad = b148.measure(name, L, sorted(ch), H); bad = [b for b in bad if not any(n == name and t in b[3] for n, t in WRAPPED) and not (b[3] == FRNOTE and '"Press any key' in L[b[0] - 1])]
    hd = head(L); v, shown = bump(name, path, L)
    out = path if path.endswith('_Claude.txt') else '%s/%s_beta_ver%02d.txt' % (os.path.dirname(path), name, v)
    if not dry and not miss and not bad:
        for f in glob.glob(os.path.join(REPO, os.path.dirname(path), name + '_beta_ver??.txt')): os.remove(f)
        open(os.path.join(REPO, out), 'w', encoding='utf-8', newline='').write('\n'.join(L).replace('\n', nl))
    return dict(old=path, file=out, commas=len(C[name]), head=hd, lines=len(ch), version_shown_in_code=shown, miss=miss, bad=bad, texts=texts, L=L)


if __name__ == '__main__':
    dry = '--dry' in sys.argv; names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(OLD); fail = 0; tot = [0, 0]
    for n in names:
        r = build(n, dry); tot[0] += r['commas']; tot[1] += r['head']
        if '--quiet' not in sys.argv or r['miss'] or r['bad']: print('%-18s %3d commas on its screens, %d in its head, version shown %d' % (n, r['commas'], r['head'], r['version_shown_in_code']))
        for m in r['miss']: print('   MISS', m); fail += 1
        for b in r['bad']: print('   WIDE line %d: %d px, room %d: %s' % b); fail += 1
    print('%d programs, %d commas on screens, %d in heads, %d to mend' % (len(names), tot[0], tot[1], fail)); sys.exit(1 if fail else 0)
