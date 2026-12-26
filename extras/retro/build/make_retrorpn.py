#!/usr/bin/env python3
"""make_retrorpn.py -- builds extras/retro/RetroRPN_beta_ver01.txt from RetroRPN_template.txt: the typeface of font57.py as two tables, and the
fleet's comma routine, word for word from tools/comma_helper_reference_v1.txt under this program's prefix.

    python3 extras/retro/build/make_retrorpn.py"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'RetroRPN_beta_ver01.txt'); TOOLS = os.path.join(HERE, '..', '..', '..', 'tools')
sys.path.insert(0, HERE)
import font57 as T

TESTED = '''//   Beta ver01 has run in the PC harness (ppl_run_v3e) and on the Virtual
//   Calculator, and not yet on a G1, a G2, an iPhone or an iPad.'''


def wrap(items, head, indent, width=100):
    out, line = [], head
    for i, z in enumerate(items):
        z += ', ' if i < len(items) - 1 else '};'
        if len(line) + len(z.rstrip()) > width: out.append(line.rstrip()); line = indent
        line += z
    return '\n'.join(out + [line])


assert '"' not in T.CHARS and '\\' not in T.CHARS
font = '  rtCh := "' + T.CHARS + '";\n  rtBig := "' + T.BIG + '";\n' + wrap(['{' + ', '.join(map(str, T.runs(c) or [0])) + '}' for c in T.CHARS], '  rtGl := {', '    ')
ref = open(os.path.join(TOOLS, 'comma_helper_reference_v1.txt'), encoding='utf-8').read().rstrip(); assert ref.startswith('HELPER(cmS)')
s = open(os.path.join(HERE, 'RetroRPN_template.txt'), encoding='utf-8').read()
for mark, text in (('@@TESTED@@', TESTED), ('@@FONT@@', font), ('@@COMMAS@@', ref.replace('HELPER(cmS)', 'rtCm(cmS)'))):
    assert s.count(mark) == 1, mark; s = s.replace(mark, text)
assert '@@' not in s
# every letter that the program can write is in the typeface
code = '\n'.join(re.sub(r'//.*', '', z) for z in s.split('\n') if not z.strip().startswith('rtCh :='))
used = set(''.join(re.findall(r'"([^"]*)"', code))) - {'\u00b0'}
assert used <= set(T.CHARS), ('letters without a drawing', used - set(T.CHARS))
open(OUT, 'w', encoding='utf-8', newline='\n').write(s); print(os.path.basename(OUT), len(s), 'characters,', s.count('\n'), 'lines;', len(T.CHARS), 'letters,', sum(len(T.runs(c)) for c in T.CHARS), 'runs')
