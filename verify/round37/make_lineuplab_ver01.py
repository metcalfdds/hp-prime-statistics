#!/usr/bin/env python3
"""Build candidates/LineupLab_beta_ver01.txt from LineupLab_template.txt (round 37).

Two places of the template are filled here:
  @@HELPERS@@  the small routines that write numbers as text and wait for a key, taken word for word from GlassLab
               beta ver01 (verify/round35/GlassLab_template.txt, the routines that the calculator has run in GlassLab's
               tour, and that TippettLab took too), with their prefix gl changed to lu, the routines LineupLab does not
               use left out, and one comment that named GlassLab's own page made general.  The verify script checks
               that each helper is GlassLab's but for those changes.
  @@STUDIES@@  luStudy(n), which sets the counts of the two studies, written from the records that read_sources.py
               made from the sources (scm2016_table1.json and mfw2012_exp2.json), so that no count is typed by hand.
"""
import os, re, json

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(REPO, 'candidates', 'LineupLab_beta_ver01.txt')
GLASS = os.path.join(REPO, 'verify', 'round35', 'GlassLab_template.txt')

KEEP = ['glCm', 'glF', 'glK', 'glEV', 'glT', 'glTW', 'glSig', 'glPct', 'glNice', 'glPl', 'glDrain', 'glAfter',
        'glWaitAny', 'glMsg']
COMMENTS = [
    ('// A share as a percent with one decimal, "85.6%", for the page of\n// errors.',
     '// A share as a percent with one decimal, "85.6%", for the panels and\n// the pages of every number.'),
    ('// A count\'s noun is singular for 1: "1 element", "3 elements".',
     '// A count\'s noun is singular for 1: "1 lineup", "3 lineups".'),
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
    t = re.sub(r'\bgl([A-Z])', r'lu\1', t)
    for old, new in COMMENTS:
        if t.count(old) != 1:
            raise SystemExit('comment not found once: %r' % old[:50])
        t = t.replace(old, new)
    if re.search(r'\bgl[A-Z]', t):
        raise SystemExit('a gl name is left')
    return t


def plist(v):
    return '{' + ', '.join(str(x) for x in v) + '}'


def studies():
    a = json.load(open(os.path.join(HERE, 'scm2016_table1.json')))
    b = json.load(open(os.path.join(HERE, 'mfw2012_exp2.json')))
    us, uk = a['pooled']['US'], a['pooled']['UK']
    si, se = b['counts']['Simultaneous'], b['counts']['Sequential']
    na, nb = a['n_lineups'], b['n_lineups']
    L = []
    L.append('// luStudy(1): Seale-Carlisle and Mickes (2016), Table 1, Experiments 1a and')
    L.append('// 1b added together: at each level of confidence, low to high, the')
    L.append('// suspect IDs in target-present line-ups (the culprit chosen) and the')
    L.append('// filler IDs in target-absent ones (anyone chosen), which are divided by')
    L.append('// the line-up\'s size, 6 for the US line-ups and 9 for the UK ones.')
    L.append('// luStudy(2): Mickes, Flowe and Wixted (2012), Experiment 2: the culprit')
    L.append('// and the named innocent suspect chosen at each level, the only whole')
    L.append('// numbers that give back the 40 rates of the article\'s Table 3 and add')
    L.append('// up to its 556 witnesses (135 + 141 + 132 + 148).')
    L.append('luStudy(stN)')
    L.append('BEGIN')
    L.append('  IF stN == 1 THEN')
    L.append('    luLv := %s;' % plist(a['levels']))
    L.append('    luCa := %s;' % plist(us['TP']['SID']))
    L.append('    luFa := %s;' % plist(us['TA']['FID']))
    L.append('    luPa := %d; luAa := %d; luMa := %d; luNa := "US lineups";' % (na['US']['TP'], na['US']['TA'], a['lineup_size']['US']))
    L.append('    luCb := %s;' % plist(uk['TP']['SID']))
    L.append('    luFb := %s;' % plist(uk['TA']['FID']))
    L.append('    luPb := %d; luAb := %d; luMb := %d; luNb := "UK lineups";' % (na['UK']['TP'], na['UK']['TA'], a['lineup_size']['UK']))
    L.append('    luSrc := "Seale-Carlisle and Mickes (2016): US and UK lineups";')
    L.append('  END;')
    L.append('  IF stN == 2 THEN')
    L.append('    luLv := %s;' % plist(b['levels']))
    L.append('    luCa := %s;' % plist(si['TP_suspect']))
    L.append('    luFa := %s;' % plist(si['TA_suspect']))
    L.append('    luPa := %d; luAa := %d; luMa := 1; luNa := "Simultaneous";' % (nb['Simultaneous']['TP'], nb['Simultaneous']['TA']))
    L.append('    luCb := %s;' % plist(se['TP_suspect']))
    L.append('    luFb := %s;' % plist(se['TA_suspect']))
    L.append('    luPb := %d; luAb := %d; luMb := 1; luNb := "Sequential";' % (nb['Sequential']['TP'], nb['Sequential']['TA']))
    L.append('    luSrc := "Mickes, Flowe and Wixted (2012): a look-alike suspect";')
    L.append('  END;')
    L.append('  luNP := 2; luSt := stN;')
    L.append('  luNew();')
    L.append('END;')
    return '\n'.join(L)


def build():
    t = open(os.path.join(HERE, 'LineupLab_template.txt'), encoding='utf-8').read()
    for key, val in (('// ------------------------------------------------------------\n@@HELPERS@@', helpers()),
                     ('@@STUDIES@@', studies())):
        if t.count(key) != 1:
            raise SystemExit('%s appears %d times' % (key.split('\n')[-1], t.count(key)))
        t = t.replace(key, val)
    if '@@' in t:
        raise SystemExit('a placeholder is left: ' + t[t.index('@@') - 40:t.index('@@') + 40])
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    return OUT


if __name__ == '__main__':
    p = build()
    print('wrote', os.path.relpath(p, REPO), sum(1 for _ in open(p, encoding='utf-8')), 'lines')
