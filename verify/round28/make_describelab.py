#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_describelab.py -- round 28 (29 Nov 2026): builds candidates/DescribeLab_beta_ver01.txt from its four template
parts (verify/round28/DescribeLab_template_part1..4.txt), the fleet's small helpers (taken word for word from
candidates/SampleLab_beta_ver01.txt and renamed from smp... to dsc...), and the Rossi data, which are written here from
their source and never typed (CLAUDE.md: a table a program needs is written by its build script):
  the Rossi data   data-loader/examples/rossi.csv, the fleet's copy (432 men; Rossi, Berk and Lenihan 1980, via
                   Allison 1995 and R's carData): each man's age at release and his prior convictions, and the week
                   of re-arrest of the 114 men who were arrested again in the year (arrest = 1), in the file's order.

    python3 verify/round28/make_describelab.py
"""
import io, os, re, csv
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.environ.get('DESCRIBELAB_OUT') or os.path.join(ROOT, 'candidates', 'DescribeLab_beta_ver01.txt')
SRC_SMP = io.open(os.path.join(ROOT, 'candidates', 'SampleLab_beta_ver01.txt'), encoding='utf-8').read()
HELPERS = ['smpCm', 'smpF', 'smpT', 'smpNice', 'smpDrain', 'smpAfter', 'smpWaitAny', 'smpG', 'smpPage', 'smpLn',
           'smpPgEnd', 'smpI', 'smpPl', 'smpTW', 'smpShow']


def routine(name):
    """the routine's head line to its closing END; at the start of a line, with the comment lines just above it"""
    lines = SRC_SMP.split('\n')
    i = next(k for k, l in enumerate(lines) if re.match(r'%s\(' % name, l))
    j = next(k for k in range(i + 1, len(lines)) if lines[k] == 'END;')
    a = i
    while a > 0 and lines[a - 1].startswith('//'): a -= 1
    return '\n'.join(lines[a:j + 1])


def rename(text):
    return re.sub(r'\bsmp([A-Z][A-Za-z0-9]*)', r'dsc\1', text)


def rossi():
    rows = list(csv.DictReader(io.open(os.path.join(ROOT, 'data-loader', 'examples', 'rossi.csv'), encoding='utf-8')))
    assert len(rows) == 432, len(rows)
    age = [int(r['age']) for r in rows]
    prio = [int(r['prio']) for r in rows]
    week = [int(r['week']) for r in rows if int(r['arrest']) == 1]
    assert len(week) == 114, len(week)
    return age, prio, week


def nums(vals, per=24, indent='    '):
    vs = ['%d' % v for v in vals]
    rows = [', '.join(vs[k:k + per]) for k in range(0, len(vs), per)]
    return ('{' + (',\n' + indent + ' ').join(rows) + '}')


def data_routine():
    age, prio, week = rossi()
    return '''// The data: written by the build (make_describelab.py), never typed.
dscData()
BEGIN
  // The Rossi data (Rossi, Berk and Lenihan 1980, Money, Work, and
  // Crime; the data as Allison 1995 gives them, and R's carData), in
  // carData's order: each man's age when released, and his prior
  // convictions; then the week of re-arrest of the 114 men arrested
  // again within the year.
  dscRA := %s;
  dscRP := %s;
  dscRW := %s;
END;''' % (nums(age), nums(prio), nums(week))


def build():
    parts = [io.open(os.path.join(HERE, 'DescribeLab_template_part%d.txt' % k), encoding='utf-8').read() for k in (1, 2, 3, 4)]
    src = ''.join(parts)
    helpers = '\n\n'.join(rename(routine(h)) for h in HELPERS)
    assert src.count('@@HELPERS@@') == 1 and src.count('@@DATA@@') == 1
    src = src.replace('@@HELPERS@@', helpers).replace('@@DATA@@', data_routine())
    assert '@@' not in src
    assert 'smp' not in src, 'a name of SampleLab was left'
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(src)
    return src


if __name__ == '__main__':
    s = build()
    print('wrote', OUT, len(s.split('\n')), 'lines,', len(s.encode('utf-8')), 'bytes')
