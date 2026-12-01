#!/usr/bin/env python3
"""make_metalab.py -- writes candidates/MetaLab_beta_ver01.txt from verify/round42/MetaLab_template.txt, putting in
the two sets of studies from verify/round42/data_r42.json (written by data_r42.py from the R package metadat), so that
no count is typed by hand (CLAUDE.md: "A table a program needs ... is written by its build script, never typed").

    python3 verify/round42/make_metalab.py            (writes the program)
    python3 verify/round42/make_metalab.py --check    (writes nothing; says whether the file is what this would write)
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(REPO, 'candidates', 'MetaLab_beta_ver01.txt')


def plist(vals, per=8, indent='    '):
    """a PPL list over several lines, no comment inside the brackets (Lessons Learned: a // inside an open bracket is a
    Syntax Error on the Prime)"""
    items = [str(v) for v in vals]
    rows = [', '.join(items[i:i + per]) for i in range(0, len(items), per)]
    return '{' + (',\n' + indent).join(rows) + '}'


def ppl_names(names, per=4):
    return plist(['"%s"' % n for n in names], per)


def build():
    tpl = io.open(os.path.join(HERE, 'MetaLab_template.txt'), encoding='utf-8').read()
    d = json.load(io.open(os.path.join(HERE, 'data_r42.json'), encoding='utf-8'))
    b, c = d['bcg']['studies'], d['cbt']['studies']
    assert len(b) == 13 and len(c) == 8
    for s in b + c:
        assert '"' not in s['name'] and 0 <= s['e1'] <= s['n1'] and 0 <= s['e2'] <= s['n2']
    out = []
    out.append('// The 13 trials of the BCG vaccine against tuberculosis (Colditz et al.,')
    out.append('// 1994), as the R package metadat 1.6-0 holds them (dat.bcg) and as')
    out.append('// Viechtbauer (2010, p. 9) prints them.  Group 1 was vaccinated and')
    out.append('// group 2 was not; for each trial: its name (the first author and the')
    out.append('// year), the cases of tuberculosis and the size of group 1, then of')
    out.append('// group 2.  Written by verify/round42/make_metalab.py from')
    out.append('// verify/round42/data_r42.json; the first measure is RR.')
    out.append('mqBCG()')
    out.append('BEGIN')
    out.append('  mqUse(1, "BCG vaccine", 1, 1,')
    out.append('    ' + ppl_names([s['name'] for s in b]) + ',')
    out.append('    {' + plist([s['e1'] for s in b], 13, '     ') + ',')
    out.append('     ' + plist([s['n1'] for s in b], 13, '     ') + ',')
    out.append('     ' + plist([s['e2'] for s in b], 13, '     ') + ',')
    out.append('     ' + plist([s['n2'] for s in b], 13, '     ') + '});')
    out.append('END;')
    out.append('')
    out.append('// The 8 randomized trials of cognitive-behavioral therapy (CBT) with')
    out.append('// juvenile offenders among the 58 studies of Landenberger and Lipsey')
    out.append('// (2005), as the R package metadat 1.6-0 holds them')
    out.append('// (dat.landenberger2005, from the authors).  Group 1 had CBT and group')
    out.append('// 2 did not; for each trial: its name, the young people who offended')
    out.append('// again and the size of group 1, then of group 2.  Written by')
    out.append('// verify/round42/make_metalab.py from verify/round42/data_r42.json; the')
    out.append('// first measure is OR.')
    out.append('mqCBT()')
    out.append('BEGIN')
    out.append('  mqUse(2, "CBT for young offenders", 1, 2,')
    out.append('    ' + ppl_names([s['name'] for s in c]) + ',')
    out.append('    {' + plist([s['e1'] for s in c], 8, '     ') + ',')
    out.append('     ' + plist([s['n1'] for s in c], 8, '     ') + ',')
    out.append('     ' + plist([s['e2'] for s in c], 8, '     ') + ',')
    out.append('     ' + plist([s['n2'] for s in c], 8, '     ') + '});')
    out.append('END;')
    assert tpl.count('@@PRESETS@@') == 1
    return tpl.replace('@@PRESETS@@', '\n'.join(out))


def main():
    src = build()
    if '--check' in sys.argv:
        same = os.path.exists(OUT) and io.open(OUT, encoding='utf-8').read() == src
        print('candidates/MetaLab_beta_ver01.txt is %s what make_metalab.py writes' % ('exactly' if same else 'NOT'))
        return 0 if same else 1
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(src)
    print('wrote %s: %d lines, %d characters' % (os.path.relpath(OUT, REPO), src.count('\n') + 1, len(src)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
