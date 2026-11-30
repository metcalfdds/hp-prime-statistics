#!/usr/bin/env python3
"""Build candidates/TippettLab_beta_ver01.txt from TippettLab_template.txt (round 36).

TippettLab needs no table: its practice sets are worked out on the calculator from the quantiles of the normal
curve.  What this script puts in is @@HELPERS@@: the small routines that write numbers as text and wait for a key,
taken word for word from GlassLab beta ver01 (verify/round35/GlassLab_template.txt, the routines that the
calculator has run in GlassLab's tour), with their prefix gl changed to tp, the routines TippettLab does not use
left out, and three comments that named GlassLab's own pages made general.  The verify script checks that each
helper is GlassLab's but for those changes.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'candidates', 'TippettLab_beta_ver01.txt')
GLASS = os.path.join(REPO, 'verify', 'round35', 'GlassLab_template.txt')

KEEP = ['glCm', 'glF', 'glK', 'glEV', 'glT', 'glTW', 'glEF', 'glEL', 'glSig', 'glLg', 'glLRs', 'glPct', 'glNice',
        'glPl', 'glDrain', 'glAfter', 'glWaitAny', 'glMsg']
COMMENTS = [
    ('// A share as a percent with one decimal, "85.6%", for the page of\n// errors.',
     '// A share as a percent with one decimal, "85.6%", for the panel and\n// the pages of every number.'),
    ('// A count\'s noun is singular for 1: "1 element", "3 elements".',
     '// A count\'s noun is singular for 1: "1 LR", "3 LRs".'),
]


def units(text):
    """the helper section split into (name, text) units: a routine with the comment lines just above it, or a
    banner of section; name is None for a banner"""
    lines = text.split('\n')
    out, cur, i = [], [], 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r'^(gl[A-Za-z0-9]*)\(', l)
        if m:
            body = [l]; i += 1
            while lines[i] != 'END;':
                body.append(lines[i]); i += 1
            body.append('END;'); i += 1
            out.append((m.group(1), '\n'.join(cur + body))); cur = []
            continue
        if l.strip() == '':
            if cur and all(c.startswith('// ----') or c.startswith('// SMALL') or c.startswith('// WAITING') for c in cur):
                out.append((None, '\n'.join(cur))); cur = []
            elif cur:
                cur.append(l)
            i += 1
            continue
        cur.append(l); i += 1
    return out


def helpers():
    g = open(GLASS, encoding='utf-8').read().split('\n')
    start = g.index('// SMALL HELPERS: numbers as text') - 1
    end = start + g[start:].index('glMsg(msS)')
    end = end + g[end:].index('END;') + 1
    us = units('\n'.join(g[start:end]))
    names = [n for n, _ in us if n]
    missing = [k for k in KEEP if k not in names]
    if missing:
        raise SystemExit('not in GlassLab: %s' % missing)
    parts = []
    for n, u in us:
        if n is None or n in KEEP:
            parts.append(u)
    t = '\n\n'.join(parts)
    t = re.sub(r'\bgl([A-Z])', r'tp\1', t)
    for old, new in COMMENTS:
        if t.count(old) != 1:
            raise SystemExit('comment not found once: %r' % old[:50])
        t = t.replace(old, new)
    if re.search(r'\bgl[A-Z]', t):
        raise SystemExit('a gl name is left')
    return t


def build():
    t = open(os.path.join(HERE, 'TippettLab_template.txt'), encoding='utf-8').read()
    key = '// ------------------------------------------------------------\n@@HELPERS@@'
    if t.count(key) != 1:
        raise SystemExit('@@HELPERS@@ appears %d times' % t.count(key))
    t = t.replace(key, helpers())
    if '@@' in t:
        raise SystemExit('a placeholder is left: ' + t[t.index('@@') - 40:t.index('@@') + 40])
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    return OUT


if __name__ == '__main__':
    p = build()
    print('wrote', os.path.relpath(p, REPO), sum(1 for _ in open(p, encoding='utf-8')), 'lines')
