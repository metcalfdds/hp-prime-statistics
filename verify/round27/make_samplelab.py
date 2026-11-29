#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_samplelab.py -- round 27 (29 Nov 2026): builds candidates/SampleLab_beta_ver01.txt from its four template
parts (verify/round27/SampleLab_template_part1..4.txt), the fleet's small helpers (taken word for word from
candidates/RegressLab_beta_ver01.txt and renamed from rg... to smp...), and the program's two tables, which are written
here from their sources and never typed (CLAUDE.md: a table a program needs is written by its build script):
  the Rossi data   data-loader/examples/rossi.csv, the fleet's copy (432 men; age, prior convictions and whether
                   each man was given financial aid; Rossi, Berk and Lenihan 1980, via Allison 1995 and R's carData)
  the town         400 homes made up by town(), below: four parts of five streets with means 6.5, 5.0, 3.5 and 2.5,
                   a street's own shift (SD 0.7) and a home's own (SD 1.5), rounded half up and kept within 0 to 10,
                   from Python's random.Random(20261129); the verify script makes it again and compares.

    python3 verify/round27/make_samplelab.py
"""
import io, os, re, sys, csv, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
OUT = os.environ.get('SAMPLELAB_OUT') or os.path.join(ROOT, 'candidates', 'SampleLab_beta_ver01.txt')   # SAMPLELAB_OUT: the verify script's S10 builds a copy elsewhere
SRC_RG = io.open(os.path.join(ROOT, 'candidates', 'RegressLab_beta_ver01.txt'), encoding='utf-8').read()
HELPERS = ['rgCm', 'rgF', 'rgT', 'rgNice', 'rgDrain', 'rgAfter', 'rgWaitAny', 'rgG', 'rgPage', 'rgLn', 'rgPgEnd']
TOWN_SEED = 20261129
TOWN_MEANS = (6.5, 5.0, 3.5, 2.5)
TOWN_STREET_SD = 0.7
TOWN_HOME_SD = 1.5


def routine(name):
    """the routine's head line to its closing END; at the start of a line, with the comment lines just above it"""
    lines = SRC_RG.split('\n')
    i = next(k for k, l in enumerate(lines) if re.match(r'%s\(' % name, l))
    j = next(k for k in range(i + 1, len(lines)) if lines[k] == 'END;')
    a = i
    while a > 0 and lines[a - 1].startswith('//'): a -= 1
    return '\n'.join(lines[a:j + 1])


def rename(text):
    return re.sub(r'\brg([A-Z][A-Za-z0-9]*)', r'smp\1', text)


def town(seed=TOWN_SEED, means=TOWN_MEANS, se=TOWN_STREET_SD, sh=TOWN_HOME_SD):
    """the made-up town: 400 homes, street by street (streets 1 to 5 Downtown, 6 to 10 Riverside, 11 to 15 Westgate,
    16 to 20 Hillcrest); a home's fear of crime is its part's mean, plus its street's shift, plus its own, rounded
    half up and kept within 0 to 10"""
    rng = random.Random(seed)
    vals = []
    for street in range(20):
        h = street // 5
        e = rng.gauss(0, se)
        for j in range(20):
            y = int(math.floor(means[h] + e + rng.gauss(0, sh) + 0.5))
            vals.append(min(10, max(0, y)))
    return vals


def rossi():
    rows = list(csv.DictReader(io.open(os.path.join(ROOT, 'data-loader', 'examples', 'rossi.csv'), encoding='utf-8')))
    assert len(rows) == 432, len(rows)
    age = [int(r['age']) for r in rows]
    prio = [int(r['prio']) for r in rows]
    fin = [int(r['fin']) for r in rows]
    assert sum(fin) == 216, sum(fin)
    return age, prio, fin


def nums(vals, per=24, indent='    '):
    vs = ['%d' % v for v in vals]
    rows = [', '.join(vs[k:k + per]) for k in range(0, len(vs), per)]
    return ('{' + (',\n' + indent + ' ').join(rows) + '}')


def data_routine():
    age, prio, fin = rossi()
    v = town()
    return '''smpData()
BEGIN
  // The Rossi data (Rossi, Berk and Lenihan 1980, Money, Work, and
  // Crime; the data as Allison 1995 gives them, and R's carData),
  // in carData's order: each man's age when released, his prior
  // convictions, and 1 if he was given financial aid.
  smpRA := %s;
  smpRP := %s;
  smpRF := %s;
  // The made-up town: each home's fear of crime, 0 to 10, street by
  // street, 20 homes to a street (make_samplelab.py, town()).
  smpHV := %s;
END;''' % (nums(age), nums(prio), nums(fin), nums(v, per=20))


def build():
    parts = [io.open(os.path.join(HERE, 'SampleLab_template_part%d.txt' % k), encoding='utf-8').read() for k in (1, 2, 3, 4)]
    src = ''.join(parts)
    helpers = '\n\n'.join(rename(routine(h)) for h in HELPERS)
    assert src.count('@@HELPERS@@') == 1 and src.count('@@DATA@@') == 1
    src = src.replace('@@HELPERS@@', helpers).replace('@@DATA@@', data_routine())
    assert '@@' not in src
    io.open(OUT, 'w', encoding='utf-8', newline='\n').write(src)
    return src


if __name__ == '__main__':
    s = build()
    print('wrote', OUT, len(s.split('\n')), 'lines,', len(s.encode('utf-8')), 'bytes')
