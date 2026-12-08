#!/usr/bin/env python3
"""caps_speed_survey_v1.py -- which typed values set how much work a program does (round 68, 7 Dec 2026).

Roger, 7 Dec 2026, 18:14: "keep in mind for all our programs that these are demos for students and we can limit the values
accepted because we are not producing these to calculate every real-world problem---you may need yo go back and apply some
caps if it will make calculations run faster".

For every program in programs/ and candidates/ (and the showcase), each INPUT field's variable is followed one step (a
variable assigned from it, `X := field`, or a list element set from it) to the bounds of FOR loops, MAKELIST counts, and the
count of a REPEAT or WHILE that compares with it; the field's help line (which states its range) and the refusal sentences
that name it are printed beside the loops it bounds.  This lists the fields to look at; it does not judge them.

    python3 verify/round68/caps_speed_survey_v1.py [FILES...]        (default: programs/*.txt candidates/*.txt extras/showcase/*.txt)
"""
import re, sys, glob, io, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
files = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, 'programs', '*.txt')) + glob.glob(os.path.join(ROOT, 'candidates', '*.txt'))
                               + glob.glob(os.path.join(ROOT, 'extras', 'showcase', '*.txt')))
INP = re.compile(r'INPUT\(\s*\{((?:\s*\{\s*\w+\s*,\s*\[[^\]]*\]\s*\}\s*,?)+)\}\s*,\s*(.*?),\s*\{(.*?)\}\s*,\s*\{(.*?)\}\s*\)', re.S)
FOR = re.compile(r'FOR\s+\w+\s+FROM\s+(.+?)\s+(?:TO|DOWNTO)\s+(.+?)\s+(?:STEP\s+.+?\s+)?DO', re.S)
MK = re.compile(r'MAKELIST\((.*)\)')
total = 0
for f in files:
    src = io.open(f, encoding='utf-8', errors='ignore').read()
    code = '\n'.join(l.split('//')[0] for l in src.split('\n'))
    out = []
    for m in INP.finditer(code):
        vars_ = re.findall(r'\{\s*(\w+)\s*,', m.group(1))
        helps = re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(4))
        for k, v in enumerate(vars_):
            # one step: names assigned from the field
            names = {v}
            for a in re.finditer(r'(\w+)(?:\([^)]*\))?\s*:=\s*' + re.escape(v) + r'\s*;', code):
                names.add(a.group(1))
            hits = []
            for fm in FOR.finditer(code):
                bound = fm.group(2)
                if any(re.search(r'\b' + re.escape(n) + r'\b', bound) for n in names):
                    hits.append('FOR ... TO ' + ' '.join(bound.split())[:50])
            for line in code.split('\n'):
                if 'MAKELIST(' in line and any(re.search(r'\b' + re.escape(n) + r'\b', line.split('MAKELIST(', 1)[1]) for n in names):
                    hits.append('MAKELIST ' + ' '.join(line.split())[:60])
                if re.search(r'\bUNTIL\b|\bWHILE\b', line) and any(re.search(r'\b' + re.escape(n) + r'\b', line) for n in names - {v}):
                    hits.append('LOOP ' + ' '.join(line.split())[:60])
            if hits:
                out.append((v, helps[k] if k < len(helps) else '', sorted(set(hits))))
    if out:
        print('== %s' % os.path.relpath(f, ROOT))
        for v, h, hits in out:
            total += 1
            print('   %-8s help: %s' % (v, h[:80]))
            for x in hits[:4]: print('            ' + x)
print('\n%d fields bound a loop' % total)
