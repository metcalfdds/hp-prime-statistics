#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""places.py [NAME...] -- round 81: every text on a screen that says "chance" or "share", with the room of its place.

For each program of programs/ that the build (make_round81.py) does not hold yet, or for the programs named, it lists
each quoted text outside the comments that holds "chance", "chances", "share" or "shares", with
  - the line number, and the call that the text stands in (TEXTOUT_P, MSGBOX, CHOOSE, INPUT, DRAWMENU, RETURN, a helper
    of the program, or the variable that the text is given to);
  - the text's width in pixels at the glyph widths of the Virtual Calculator (font 1 unless the call names another);
  - the room: for TEXTOUT_P its width argument (and 320 - x); for a helper or a variable, the widest text that the
    same helper or variable is given anywhere in the file; for a message box, its count of lines in the box.
The table is for the person who writes the new words: a new line that is no wider than the room fits where the old
lines of that place fit.  It decides nothing by itself.
    python3 verify/round81/places.py                 (a count for every program still to do)
    python3 verify/round81/places.py NetLab          (the table of one program)
"""
import io, os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from fit import width
import msgbox_fit_v1
WORD = re.compile(r'\bchances?\b|\bshares?\b', re.I)
BUILT = {'TEXTOUT_P', 'MSGBOX', 'CHOOSE', 'INPUT', 'DRAWMENU', 'RETURN', 'PRINT', 'IF', 'THEN', 'CHAR', 'STRING'}

def strings(line):
    out = []; i = 0
    while i < len(line):
        if line[i] == '/' and line[i:i + 2] == '//': break
        if line[i] == '"':
            j = line.find('"', i + 1)
            if j < 0: break
            out.append((i, line[i + 1:j])); i = j + 1
        else: i += 1
    return out

def call_of(lines, k, pos):
    """the name before the innermost open bracket in which the text at (line k, column pos) stands, or the variable it is given to"""
    depth = 0
    for kk in range(k, max(-1, k - 40), -1):
        seg = lines[kk][:pos] if kk == k else lines[kk].split('//')[0]
        seg = re.sub(r'"[^"]*"', '""', seg)
        for i in range(len(seg) - 1, -1, -1):
            c = seg[i]
            if c in ')}': depth += 1
            elif c in '({':
                if depth == 0:
                    if c == '{':
                        continue
                    m = re.search(r'([A-Za-z_][A-Za-z0-9_]*)\s*$', seg[:i])
                    return m.group(1) if m else '?'
                depth -= 1
        m = re.search(r'([A-Za-z_][A-Za-z0-9_]*)\s*:=\s*[^;]*$', seg) if kk == k else None
        if m and depth == 0: return m.group(1) + ':='
    return '?'

def table(name):
    path = sorted(glob.glob(os.path.join(ROOT, 'programs', name + '_beta_ver*.txt')))[-1]
    src = io.open(path, encoding='utf-8').read(); lines = src.split('\n')
    alls = []                                                   # every text of the file with its call
    for k, l in enumerate(lines):
        if l.lstrip().startswith('//'): continue
        for pos, t in strings(l):
            alls.append((k, pos, t, call_of(lines, k, pos)))
    room = {}
    for k, pos, t, c in alls:
        room[c] = max(room.get(c, 0), width(t))
    rows = []
    for k, pos, t, c in alls:
        if not WORD.search(t): continue
        l = lines[k]; extra = ''
        m = re.match(r'\s*,\s*G\d\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d)\s*,\s*[^,]+,\s*(\d+)\s*\)', l[pos + len(t) + 2:]) if c == 'TEXTOUT_P' else None
        if m:
            x, y, f, w = map(int, m.groups()); extra = 'x%d f%d room %d' % (x, f, min(w, 320 - x)); wd = width(t, f)
        else:
            wd = width(t)
            if c in ('MSGBOX',) or 'Msg' in c: extra = 'box lines %d' % len(msgbox_fit_v1.box_lines(t))
            elif c in ('CHOOSE', 'INPUT', 'DRAWMENU'): extra = '%d chars' % len(t)
            else: extra = 'widest here %d' % room[c]
        whole = l.count('"') == 2 and ' + ' not in l.split('//')[0]
        rows.append((k + 1, c, int(wd), extra, '' if whole else '+', t))
    return os.path.basename(path), rows

if __name__ == '__main__':
    sys.path.insert(0, HERE)
    import make_round81 as B
    names = sys.argv[1:]
    if names:
        for n in names:
            f, rows = table(n)
            print('== %s: %d texts' % (f, len(rows)))
            for r in rows: print('%5d %-12s %4d %-16s %s|%s' % r)
    else:
        tot = 0
        for p in sorted(glob.glob(os.path.join(ROOT, 'programs', '*_beta_ver*.txt'))):
            n = os.path.basename(p).split('_beta_')[0]
            if n in B.PROGRAMS: continue
            f, rows = table(n)
            if rows:
                tot += len(rows); print('%-16s %3d texts' % (n, len(rows)), end='   ')
        print('\n%d texts in all' % tot)
