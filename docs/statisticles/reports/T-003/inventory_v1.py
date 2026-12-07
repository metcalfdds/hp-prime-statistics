#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""inventory_v1.py -- T-003: an inventory of every HP Prime program in the hp-prime-statistics repository, read from the files.

For each program (the 36 Statisticles of programs/, the candidates of candidates/, the showcase programs and the bonus of
extras/) it reads the source and the repository's own records and writes one row: its label, its size, what it uses (touch,
soft keys, menus, the CAS, MicroPython, lists left in Home), the statistical procedures its screens name, its newest verify
script and that script's saved result, its newest monkey test, and the sentences of its change notes that speak of a G1 or a
G2.  Nothing is run; every value is read.

    python3 inventory_v1.py REPO OUT_DIR       (writes inventory.csv and inventory.json, prints a summary of a few lines)
"""
import csv, glob, json, os, re, sys

REPO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

# the procedures whose names a student will meet in SPSS or PSPP output, and the words that show a program offers one
PROC = [
    ('one-sample t', r'one[- ]sample t'), ('independent t', r'(independent|two[- ]sample|pooled|welch)[^"\n]{0,20}t'),
    ('paired t', r'paired'), ('Welch', r'welch'), ('Levene', r'levene'), ('z-test', r'z-test'),
    ('one-way ANOVA', r'anova'), ('Tukey HSD', r'tukey'), ('Bonferroni', r'bonferroni'), ('Dunnett', r'dunnett'),
    ('Scheffe', r'scheff'), ('chi-square', r'chi-square|chi square|' + 'χ²'), ('Fisher exact', r'fisher'),
    ('McNemar', r'mcnemar'), ('Cochran', r'cochran'), ('Mantel-Haenszel', r'mantel'), ('odds ratio', r'odds ratio'),
    ('relative risk', r'relative risk|risk ratio'), ('Pearson r', r'pearson'), ('Spearman', r'spearman'),
    ('Kendall', r'kendall'), ('linear regression', r'regression|least[- ]squares'), ('Mann-Whitney', r'mann'),
    ('Wilcoxon', r'wilcoxon'), ('Kruskal-Wallis', r'kruskal'), ('Friedman', r'friedman'), ('sign test', r'sign test'),
    ('runs test', r'runs test'), ('Shapiro-Wilk', r'shapiro'), ('Kolmogorov-Smirnov', r'kolmogorov|lilliefors'),
    ('Anderson-Darling', r'anderson'), ('kappa', r'kappa'), ('ICC', r'\bicc'), ("Cronbach's alpha", r'cronbach'),
    ('Kaplan-Meier', r'kaplan'), ('log-rank', r'log-?rank'), ('binomial test', r'binomial'), ('bootstrap', r'bootstrap'),
    ('permutation', r'permutation'), ('power', r'\bpower\b'), ('sample size', r'sample size'),
    ('confidence interval', r'confidence interval|\bci\b'), ('effect size', r"cohen'?s d|effect size|eta"),
    ('descriptives', r'quartile|median|skew|kurtos'), ('normal probability', r'normald|normal curve'),
]


def strings(src):
    """the text inside quotation marks of the code (what can reach a screen), lower case"""
    return ' '.join(re.findall(r'"([^"\n]*)"', src)).lower()


def vkey(label):
    m = re.search(r'beta_ver(\d+)$', label)
    if m: return (2, int(m.group(1)), '')
    m = re.search(r'beta(\d+)([a-z]*)$', label)
    if m: return (1, int(m.group(1)), m.group(2))
    m = re.search(r'v(\d+)\.(\d+)([a-z]*)$', label)
    if m: return (1, int(m.group(1)) * 100 + int(m.group(2)), m.group(3))
    return (0, 0, label)


def newest_verify(name):
    c = []
    for p in glob.glob(os.path.join(REPO, 'verify', 'verify_%s_*.py' % name)):
        lab = os.path.basename(p)[len('verify_%s_' % name):-3]
        c.append((vkey(lab), p))
    if not c: return None, None
    p = max(c)[1]
    out = p[:-3] + '_output.txt'
    res = None
    if os.path.exists(out):
        lines = [l.strip() for l in open(out, encoding='utf-8', errors='replace') if l.strip()]
        for l in reversed(lines[-40:]):
            if re.search(r'\d', l) and re.search(r'fail|pass|checks|ok\b', l, re.I):
                res = l[:160]; break
    return os.path.relpath(p, REPO), res


def monkey(name):
    best = None
    for p in glob.glob(os.path.join(REPO, '**', '*monkey*.txt'), recursive=True):
        try: txt = open(p, encoding='utf-8', errors='replace').read(20000)
        except OSError: continue
        m = re.search(r'^%s[_A-Za-z0-9.]*\.txt\s+\S+: (\d+) runs[^\n]*\n\s+OK\s+(\d+)' % re.escape(name), txt, re.M)
        if not m:
            m2 = re.search(r'^%s\s+(\S+): (\d+) runs; OK (\d+)' % re.escape(name), txt, re.M)
            if m2:
                r = re.search(r'round(\d+)', p)
                k = (int(r.group(1)) if r else 0, p)
                if best is None or k > best[0]:
                    best = (k, '%s of %s OK (%s)' % (m2.group(3), m2.group(2), m2.group(1)), os.path.relpath(p, REPO))
            continue
        if m:
            r = re.search(r'round(\d+)', p)
            k = (int(r.group(1)) if r else 0, p)
            if best is None or k > best[0]:
                rest = re.findall(r'^\s+(HARNESS|BROKEN|STATE|ERROR|HANG)\s+(\d+)', txt, re.M)
                best = (k, '%s of %s OK%s' % (m.group(2), m.group(1), ''.join(', %s %s' % (a, b) for a, b in rest)), os.path.relpath(p, REPO))
    return (best[1], best[2]) if best else (None, None)


def device_sentences(name):
    """sentences of the change notes of this program that speak of a G1 or a G2 and do not say it has not run there"""
    out = []
    for p in sorted(glob.glob(os.path.join(REPO, 'docs', 'changes', '%s*_CHANGES.md' % name))):
        txt = open(p, encoding='utf-8', errors='replace').read()
        for s in re.split(r'(?<=[.!?])\s+', txt):
            if re.search(r'\bG[12]\b', s) and not re.search(r"not (yet )?(been )?(run|tested|tried|on)|has not|have not|untested|"
                                                                r"no G1|no G2|neither|none of|not been|for the G|on a G1 or a G2|"
                                                                r"checklist|to try|please|should|will ", s, re.I):
                out.append((os.path.basename(p), s.strip()[:220]))
    return out


rows = []
sets = [('Statisticle', 'programs/*.txt'), ('candidate', 'candidates/*.txt'), ('showcase', 'extras/showcase/*.txt'),
        ('bonus', 'extras/sudoku/Sudoku_beta_ver*.txt')]
for kind, pat in sets:
    for p in sorted(glob.glob(os.path.join(REPO, pat))):
        label = os.path.basename(p)[:-4]
        name = label.split('_beta')[0]
        src = open(p, encoding='utf-8', errors='replace').read()
        s = strings(src)
        exports = sorted(set(re.findall(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*)\s*;', src, re.M)))
        entry = re.findall(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*)\s*\(', src, re.M)
        procs = [n for n, rx in PROC if re.search(rx, s, re.I)]
        vf, vres = newest_verify(name)
        mk, mkf = monkey(name)
        dev = device_sentences(name)
        rows.append(dict(kind=kind, name=name, label=label, lines=src.count('\n') + 1, characters=len(src),
                         python_blocks=len(re.findall(r'^#PYTHON', src, re.M)), cas=bool(re.search(r'EXPR\("CAS\(', src)),
                         touch=('WAIT(-1)' in src) or ('MOUSE(' in src), soft_keys=src.count('DRAWMENU('),
                         menus=len(re.findall(r'\bCHOOSE\(', src)), entry=';'.join(entry), home_lists=';'.join(exports),
                         procedures=';'.join(procs), verify=vf or '', verify_result=vres or '', monkey=mk or '',
                         monkey_file=mkf or '', device_mentions=len(dev),
                         device_first=(dev[0][0] + ': ' + dev[0][1]) if dev else ''))

with open(os.path.join(OUT, 'inventory.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
json.dump(rows, open(os.path.join(OUT, 'inventory.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
kinds = {}
for r in rows: kinds[r['kind']] = kinds.get(r['kind'], 0) + 1
print('programs read:', kinds, '; lines in all:', '{:,}'.format(sum(r['lines'] for r in rows)))
print('with a verify script:', sum(1 for r in rows if r['verify']), '; with a saved result read:', sum(1 for r in rows if r['verify_result']),
      '; with a monkey record:', sum(1 for r in rows if r['monkey']), '; with a change note that speaks of a G1 or G2 run:',
      sum(1 for r in rows if r['device_mentions']))
print('MicroPython:', [r['name'] for r in rows if r['python_blocks']], '; CAS:', sum(1 for r in rows if r['cas']),
      '; touch:', sum(1 for r in rows if r['touch']))
