"""fr.py -- what the scripts of round 133 share: the old sources from git, the measured letter widths, word wrap, and the routines of a program."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
BASE = '3daf7c9'                                    # main on 23 December 2026, after pull request 141: the versions this round starts from
MARK = '// first-run page (round 133)'              # stands behind every line that this round put into a routine that was there before
BEG = '// --- first-run pages: begin (round 133) ---'; END = '// --- first-run pages: end ---'
GW = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))
def tw(s, f):
    "the width of a text in pixels, from the letter widths measured on the Virtual Calculator (fonts 1 to 3)"
    return sum(GW.get(str(ord(c)), GW['77'])[min(f, 3) - 1] for c in s) * {4: 1.15, 5: 1.35, 6: 1.6, 7: 1.85}.get(f, 1)
def wrap(text, font, width):
    out = []; cur = ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if cur and tw(t, font) > width: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    assert all(tw(z, font) <= width for z in out), (text, font, width)
    return out
def old(path):
    "the source of a program as it stood at BASE, and its line ending"
    b = subprocess.run(['git', '-C', REPO, 'show', '%s:%s' % (BASE, path)], capture_output=True, check=True).stdout.decode('utf-8')
    return b.replace('\r\n', '\n'), ('\r\n' if '\r\n' in b else '\n')
HEAD = re.compile(r'^(EXPORT |LOCAL )?([A-Za-z_]\w*)\(([^)]*)\)\s*(?://.*)?$')
def routines(L):
    "name -> (index of its first line, index of its END; line, parameters, 'LOCAL ' or 'EXPORT ' or '')"
    out = {}; k = 0
    while k < len(L):
        m = HEAD.match(L[k])
        if m and k + 1 < len(L) and L[k + 1].strip().startswith('BEGIN'):
            e = k + 1
            while e < len(L) and not L[e].startswith('END;'): e += 1
            out[m[2]] = (k, e, m[3].strip(), m[1] or ''); k = e
        k += 1
    return out
def lit(s):
    assert '"' not in s, s
    return '"' + s + '"'
def words():
    return json.load(open(os.path.join(HERE, 'wording.json'), encoding='utf-8'))['programs']
