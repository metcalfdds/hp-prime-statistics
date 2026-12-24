#!/usr/bin/env python3
"""build.py [--dry] [Name ...]: round 138, the short forms that round 135 found too late (five programs of Volumes I to III).

Each program named in edits.json is built from the version that main held when the round began (taken from git at BASE),
so a second run gives the same files.  One kind of change: a piece of one line replaced by another piece.  Each new text is
measured before the file is written:
  f1     a text drawn in font 1: its widest form, in pixels (verify/round11/glyph_widths_vc.json), against the room it has
  help   the help line at the foot of a form: at most 44 characters (a longer one is cut on the calculator)
  label  the label of a field of a form: at most 98 pixels in font 3 (verify/round100/README.md)
  code   a line of code that draws no new text
The new file takes the next version number and replaces the old one; the note at its head says what changed.
--dry writes nothing.  built.json: what was done to each program."""
import glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'round133'))
import fr                                               # tw: the pixel width of a text

BASE = '5a741b1'                                        # main after pull request 145: the versions this round starts from
DAY = '23 Dec 2026'
DRY = '--dry' in sys.argv
W = json.load(open(os.path.join(HERE, 'edits.json'), encoding='utf-8'))['programs']


def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, check=True).stdout.decode('utf-8')


OLD = {re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(p)): p for p in git('ls-tree', '-r', '--name-only', BASE, 'programs/').split()
       if re.search(r'_beta_ver\d\d\.txt$', p)}


def code_of(l):
    return '' if l.lstrip().startswith('//') else l


def edit(name, L, old, new, kind, limit, sample):
    k = [i for i, l in enumerate(L) if old in code_of(l)]
    assert len(k) == 1, (name, 'edit', old, k); i = k[0]
    px = None
    if kind == 'f1': px = int(fr.tw(sample, 1) + 0.999); assert px <= limit, (name, sample, px, limit)
    elif kind == 'label': px = int(fr.tw(sample, 3) + 0.999); assert px <= limit, (name, sample, px, limit)
    elif kind == 'help':
        for t in re.findall(r'"([^"]*)"', new): assert len(t) <= limit, (name, t, len(t), limit)
    else: assert kind == 'code', kind
    L[i] = L[i].replace(old, new, 1)
    return dict(line=i + 1, old=old, new=new, kind=kind, widest=sample, pixels=px, limit=limit)


def wrap_note(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 118 and cur.strip('/ '): out.append(cur); cur = '//   ' + w
        else: cur = (cur + ' ' + w) if cur.strip() else cur + w
    out.append(cur); return out


def bump(name, path, L, note):
    m = re.search(r'_beta_ver(\d\d)\.txt$', path); old = int(m[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (name, 'head', k)
    L[k[0]:k[0]] = wrap_note('A SHORT FORM SAID IN WORDS.  ' + note + '  No calculation, key or other page was changed.', '// %s (%s): Round 138:' % (nw, DAY))
    for i, l in enumerate(L[:12]):
        if re.match(r'^// .*\S.*%s' % o, l) and not l.startswith('// ' + o): L[i] = l.replace(o, nw, 1); break
    c = 0
    for i, l in enumerate(L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue          # a comment: its history stays
        code, sep, rest = l.partition('//')
        if o in code: L[i] = code.replace(o, nw) + sep + rest; c += 1
    return old + 1, c


def build(name):
    e = W[name]; path = OLD[name]; raw = git('show', BASE + ':' + path)
    nl = '\r\n' if '\r\n' in raw else '\n'; L = raw.replace('\r\n', '\n').split('\n')
    did = [edit(name, L, *x) for x in e['edits']]
    v, shown = bump(name, path, L, e['note'])
    out = 'programs/%s_beta_ver%02d.txt' % (name, v)
    if not DRY:
        for f in glob.glob(os.path.join(REPO, 'programs', name + '_beta_ver??.txt')): os.remove(f)
        open(os.path.join(REPO, out), 'w', encoding='utf-8', newline='').write('\n'.join(L).replace('\n', nl))
    return dict(old=path, file=out, version='beta ver%02d' % v, version_shown_in_code=shown, edits=did)


if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(W); done = {}; bad = []
    for n in names:
        try: done[n] = build(n)
        except (AssertionError, KeyError, ValueError, IndexError) as x: bad.append((n, type(x).__name__ + ' ' + repr(x)[:400]))
    for n, d in done.items():
        print('%-11s %s -> %s, %d edits, version on %d code line(s)' % (n, os.path.basename(d['old']), os.path.basename(d['file']), len(d['edits']), d['version_shown_in_code']))
        for x in d['edits']:
            if x['pixels'] is not None: print('    %-5s %3d of %3d pixels  %s' % (x['kind'], x['pixels'], x['limit'], x['widest']))
    for n, x in bad: print('STOPPED %s: %s' % (n, x))
    if not DRY and not bad and len(names) == len(W):
        json.dump(done, open(os.path.join(HERE, 'built.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)
