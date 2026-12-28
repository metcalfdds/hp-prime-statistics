#!/usr/bin/env python3
"""build.py [--dry] [Name ...]: round 141, the approved line on the first screen of all 65 programs, and four small mends.

Each program named in edits.json is built from the version that main held when the round began (taken from git at BASE),
so a second run gives the same files.  edits.json names every changed line by its number in the old file and a piece of
it; an op puts a piece in the place of another (rep), puts lines in the place of a line (line) or after it (after), or
takes a line out (del).  The piece must stand in the line named, or the build stops.

Each new text that a line draws with TEXTOUT_P, or with a routine listed in DRAWN, is measured before the file is written
(verify/round11/glyph_widths_vc.json, the letter widths measured on the Virtual Calculator): it must end before the
screen's right edge and inside the width that the line gives it.  The texts that a program wraps by itself, and FDAES's
list, are looked at on the screens (opening_check.py).

The new file takes the next version number and replaces the old one; the note at its head says what changed.
--dry writes nothing.  built.json: what was done to each program."""
import glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'round133'))
import fr                                               # tw: the pixel width of a text

BASE = '05e9281'                                        # main after pull request 157: the versions this round starts from
DAY = '25 Dec 2026'
DRY = '--dry' in sys.argv
E = json.load(open(os.path.join(HERE, 'edits.json'), encoding='utf-8')); W = E['programs']
CLOSE = {'SampleLab': 'Nothing else was changed.', 'FinanceLab': 'No calculation or key was changed.',
         'ResampLab': 'Nothing else was changed.'}
# routines that draw a text in font 1: name -> (the place of x among the arguments or the fixed x, the width they clip at)
DRAWN = {'ag_Tx': ('arg', lambda x: 316 - x), 'av_Tx': ('arg', lambda x: 316 - x), 'gbLn': (12, lambda x: 300)}
TO = re.compile(r'TEXTOUT_P\("([^"]*)",\s*G[01],\s*(\d+),\s*\d+,\s*(\d)(?:,\s*[^,()]+(?:\([^)]*\))?)?(?:,\s*(\d+))?\)')


def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, check=True).stdout.decode('utf-8')


OLD = {re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(p)): p for p in git('ls-tree', '-r', '--name-only', BASE, 'programs/').split()
       if re.search(r'_beta_ver\d\d\.txt$', p)}


def drawn(line):
    "the texts that a line of code draws, as (text, font, x, the width it is clipped at or None)"
    out = [(m[1], int(m[3]), int(m[2]), int(m[4]) if m[4] else None) for m in TO.finditer(line)]
    for name, (xa, clip) in DRAWN.items():
        for m in re.finditer(r'\b%s\("([^"]*)",\s*(\d+)' % name, line):
            x = int(m[2]) if xa == 'arg' else xa; out.append((m[1], 1, x, clip(x)))
    m = re.search(r'"Any key or tap = start", "([^"]+)"\);', line)           # the fourth argument of the page "try this first": font 1 at x 10, width 304
    if m: out.append((m[1], 1, 10, 304))
    return out


def measure(name, lines):
    out = []
    for l in lines:
        if l.lstrip().startswith('//'): continue
        for t, f, x, clip in drawn(l):
            px = int(fr.tw(t, f) + 0.999)
            assert x + px <= 318, (name, 'past the edge', t, x, px)
            assert clip is None or px <= clip, (name, 'wider than its room', t, px, clip)
            out.append(dict(text=t, font=f, x=x, pixels=px, ends_at=x + px, room=clip))
    return out


def apply(name, L, ops):
    new = []; did = []
    for o in sorted(ops, key=lambda o: (-o['at'], o['op'] != 'after')):          # from the end of the file, so the numbers above stay true
        i = o['at'] - 1; assert o['has'] in L[i], (name, o['at'], o['has'], L[i][:80])
        if o['op'] == 'rep':
            assert L[i].count(o['old']) == 1, (name, o['at'], o['old']); L[i] = L[i].replace(o['old'], o['new']); new.append(L[i])
        elif o['op'] == 'line': L[i:i + 1] = o['new']; new += o['new']
        elif o['op'] == 'after': L[i + 1:i + 1] = o['new']; new += o['new']
        elif o['op'] == 'del': del L[i]
        else: raise AssertionError((name, o['op']))
        did.append(o['at'])
    return new, did


def wrap_note(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 118 and cur.strip('/ '): out.append(cur); cur = '//   ' + w
        else: cur = (cur + ' ' + w) if cur.strip() else cur + w
    out.append(cur); return out


def bump(name, path, L, note):
    m = re.search(r'_beta_ver(\d\d)\.txt$', path); old = int(m[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (name, 'head', k)
    L[k[0]:k[0]] = wrap_note('THE SAME WARNING ON EVERY FIRST SCREEN.  ' + note + '  ' + CLOSE.get(name, 'No calculation, key or other page was changed.'), '// %s (%s): Round 141:' % (nw, DAY))
    for i, l in enumerate(L[:45]):                                                  # the title line: "// NAME - beta verNN", in nine files with a date after it
        m = re.match(r'^(// [A-Z0-9 ]+ - )beta ver\d\d(\s+\(\d\d \w+ \d{4}\))?(.*)$', l)
        if m: L[i] = m[1] + nw + ('  (%s)' % DAY if m[2] else '') + m[3]; break
    c = 0
    for i, l in enumerate(L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue          # a comment: its history stays
        code, sep, rest = l.partition('//')
        if o in code: L[i] = code.replace(o, nw) + sep + rest; c += 1
    return old + 1, c


def build(name):
    e = W[name]; path = OLD[name]; raw = git('show', BASE + ':' + path)
    nl = '\r\n' if '\r\n' in raw else '\n'; L = raw.replace('\r\n', '\n').split('\n')
    new, did = apply(name, L, e['ops']); texts = measure(name, new)
    v, shown = bump(name, path, L, e['note'])
    out = 'programs/%s_beta_ver%02d.txt' % (name, v)
    if not DRY:
        for f in glob.glob(os.path.join(REPO, 'programs', name + '_beta_ver??.txt')): os.remove(f)
        open(os.path.join(REPO, out), 'w', encoding='utf-8', newline='').write('\n'.join(L).replace('\n', nl))
    return dict(old=path, file=out, version='beta ver%02d' % v, version_shown_in_code=shown, first_screen=e['first_screen'], lines_changed=len(did), texts=texts)


if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(W); done = {}; bad = []
    for n in names:
        try: done[n] = build(n)
        except (AssertionError, KeyError, ValueError, IndexError) as x: bad.append((n, type(x).__name__ + ' ' + repr(x)[:400]))
    for n, d in done.items():
        print('%-13s %s -> %s, %d lines, version on %d code line(s), %d texts measured, widest ends at %s' % (n, os.path.basename(d['old']), os.path.basename(d['file']), d['lines_changed'], d['version_shown_in_code'], len(d['texts']), max([t['ends_at'] for t in d['texts']] or [0])))
    for n, x in bad: print('STOPPED %s: %s' % (n, x))
    if not DRY and not bad and len(names) == len(W):
        json.dump(done, open(os.path.join(HERE, 'built.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)
