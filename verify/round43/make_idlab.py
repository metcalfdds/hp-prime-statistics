#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_idlab.py -- round 43 (1 Dec 2026): builds candidates/IDLab_beta_ver01.txt from verify/round43/IDLab_template.txt.

Two parts of the file are written here and never typed:
  @@HELPERS@@  MetaLab beta ver01's small helpers (numbers as text, keys and pages), routine for routine, with the
               prefix mq changed to id (the comment above each routine comes with it), and mqS named idSd;
  @@TABLES@@   idTables(), the fracture samples of Table 3 and the teeth of Table 2 of Steadman, Adams and Konigsberg
               (2006), from verify/round43/source_numbers.json.
The file is written in UTF-8 with LF line ends, as the fleet's files are kept in the repository.  Run from the repository's root:
    python3 verify/round43/make_idlab.py            (writes the file)
    python3 verify/round43/make_idlab.py --check    (writes nothing; says whether the file is what the build writes)
"""
import io
import json
import os
import re
import sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
TPL = 'verify/round43/IDLab_template.txt'
OUT = 'candidates/IDLab_beta_ver01.txt'
META = 'candidates/MetaLab_beta_ver01.txt'
HELPERS = ['mqCm', 'mqF', 'mqK', 'mqTW', 'mqDrain', 'mqAfter', 'mqWaitAny', 'mqMsg', 'mqPage', 'mqLn',
           'mqCell', 'mqPgEnd', 'mqDisc', 'mqDec', 'mqS', 'mqE', 'mqNum']


def blocks(text):
    """Each routine of a PPL file: {name: its comment lines above it, its head, and its body to END;}."""
    lines = text.split('\n')
    out = {}
    for i, ln in enumerate(lines):
        m = re.match(r'^(mq\w+)\(', ln)
        if not m:
            continue
        j = i
        while j > 0 and lines[j - 1].startswith('//') and not lines[j - 1].startswith('// ------'):
            j -= 1
        k = i
        while lines[k] != 'END;':
            k += 1
        out[m.group(1)] = '\n'.join(lines[j:k + 1])
    return out


meta = io.open(META, encoding='utf-8', newline='').read().replace('\r\n', '\n')
b = blocks(meta)
missing = [h for h in HELPERS if h not in b]
if missing:
    sys.exit('STOP: not in MetaLab: %s' % missing)
helpers = '\n\n'.join(re.sub(r'\bmq(?=[A-Z])', 'id', b[h]) for h in HELPERS)
# mqS becomes idSd, not idS: TestChooser beta ver01 has a parameter idS (tcIdFor), and all programs share one pool of names
helpers = re.sub(r'\bidS\(', 'idSd(', helpers)
if re.search(r'\bmq', helpers):
    sys.exit('STOP: a name of MetaLab is left in the helpers')

src = json.load(open('verify/round43/source_numbers.json', encoding='utf-8'))['steadman_2006']
samples = src['fracture']['samples']
groups, bones = [], []
for g, bone, n, k, printed in samples:
    if g == 'Korean War MIAs (leg)':
        g, bone = 'Korean War MIAs', 'leg'       # the paper counts people with a leg fracture, not one bone
    groups.append(g)
    bones.append(bone)
    assert abs(n / k - float(printed)) < 0.06, (g, n, k, printed)   # Libben's fibula: 257/9 = 28.56, printed 28.5


def plist(xs):
    return '{' + ', '.join('"%s"' % x if isinstance(x, str) else str(x) for x in xs) + '}'


teeth = src['teeth']
tj = [''] + teeth['table2_teeth_2_to_15_johnson'] + ['']
ts = [''] + teeth['table2_teeth_2_to_15_skeleton'] + ['']
assert len(tj) == 16 and len(ts) == 16
tables = '\n'.join([
    '// Written by verify/round43/make_idlab.py from verify/round43/source_numbers.json:',
    '// Table 3 (and the Korean War MIAs of the text) and Table 2 of',
    '// Steadman, Adams and Konigsberg (2006).  Teeth 1 and 16, the third',
    '// molars, are blank, as in Table 2.',
    'idTables()',
    'BEGIN',
    '  idFrG := ' + plist(groups[:4]) + ';',
    '  idFrG := CONCAT(idFrG, ' + plist(groups[4:]) + ');',
    '  idFrB := ' + plist(bones) + ';',
    '  idFrN := ' + plist([s[2] for s in samples]) + ';',
    '  idFrK := ' + plist([s[3] for s in samples]) + ';',
    '  idTJ := ' + plist(tj[:8]) + ';',
    '  idTJ := CONCAT(idTJ, ' + plist(tj[8:]) + ');',
    '  idTS := ' + plist(ts[:8]) + ';',
    '  idTS := CONCAT(idTS, ' + plist(ts[8:]) + ');',
    'END;',
])
t = io.open(TPL, encoding='utf-8').read().replace('\r\n', '\n')
for key, val in (('@@HELPERS@@', helpers), ('@@TABLES@@', tables)):
    if t.count(key) != 1:
        sys.exit('STOP: %s stands %d times' % (key, t.count(key)))
    t = t.replace(key, val)
for ln in t.split('\n'):
    if len(ln) > 200:
        sys.exit('STOP: a line of %d characters: %r' % (len(ln), ln[:60]))
if '--check' in sys.argv:
    same = io.open(OUT, encoding='utf-8', newline='').read() == t
    print('the file is what the build writes' if same else 'DIFFERENT: the file is not what the build writes')
    sys.exit(0 if same else 1)
io.open(OUT, 'w', encoding='utf-8', newline='\n').write(t)
print('%s: %d lines, %d characters' % (OUT, t.count('\n') + 1, len(t)))
