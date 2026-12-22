#!/usr/bin/env python3
"""words_only.py -- round 101 (21 Dec 2026): pull request #120 changed only words, in the ten programs it changed.

For each of the ten programs, the file main had before pull request #120 (commit 266ae8e) and the file here are compared three ways:
  1. With every text in quotation marks emptied and every comment taken out (// in the program; # in a #PYTHON block),
     and blank lines dropped, the two files are the same line for line: no calculation, name or key changed.
  2. hp-prime-kit's lint (KIT/hpprime.py lint, HPKIT or --kit PATH) gives the same errors and the same warnings, kind
     for kind, on the old file and the new.
  3. The texts in quotation marks of the new file: every "chance" and "share" left in one is listed, to be read.

  python3 verify/round101/words_only.py [--kit PATH]      (from the repository's top folder)
"""
import collections, os, re, subprocess, sys, tempfile

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv:
    KIT = argv[argv.index('--kit') + 1]
PROGS = ['math-theory-claude/' + n for n in ('EuclidLab_Claude', 'FirstDigitLab_Claude', 'LogicLab_Claude',
                                              'PerfectNumberLab_Claude', 'PiDigitsLab_Claude', 'PrimeRaceLab_Claude')] + \
        ['cipherlab/' + n for n in ('CipherLab1_Claude', 'CipherLab2_Claude', 'CipherLab4_Claude', 'CipherLab5_Claude')]


def strip(src):
    """The program with each quoted text emptied and each comment gone; blank lines dropped. Also its quoted texts."""
    out, texts, py = [], [], False
    for line in src.replace('\r\n', '\n').split('\n'):
        s = line.strip()
        if s.upper().startswith('#PYTHON'):
            py = True; out.append(s); continue
        if py and s.upper().startswith('#END'):
            py = False; out.append(s); continue
        res, i, n = [], 0, len(line)
        while i < n:
            c = line[i]
            if py and c == '#':
                break
            if not py and line.startswith('//', i):
                break
            if c == '"' or (py and c == "'"):
                j = i + 1
                while j < n and line[j] != c:
                    j += 2 if line[j] == '\\' else 1
                texts.append(line[i + 1:j])
                res.append(c + c); i = j + 1; continue
            res.append(c); i += 1
        t = ''.join(res).strip()
        if t:
            out.append(re.sub(r'\s+', ' ', t))
    return out, texts


def lint(path):
    r = subprocess.run([sys.executable, os.path.join(KIT, 'hpprime.py'), 'lint', path], cwd=ROOT,
                       capture_output=True, text=True, encoding='utf-8')
    kinds = collections.Counter(m.group(1) + ' ' + m.group(2) for m in
                                re.finditer(r': (ERROR|WARN): ([a-z0-9-]+):', r.stdout))
    last = [l for l in r.stdout.strip().split('\n') if 'error(s)' in l]
    return kinds, (last[-1].split(': ', 1)[-1] if last else r.stdout.strip()[-200:])


fails = 0
WORDS = re.compile(r'\b(chance|chances|share|shares|shared)\b', re.I)
for p in PROGS:
    name = p.split('/')[1]
    old = subprocess.run(['git', 'show', '266ae8e:%s.txt' % p], cwd=ROOT, capture_output=True).stdout.decode('utf-8')
    new = open(os.path.join(ROOT, p + '.txt'), encoding='utf-8').read()
    so, _ = strip(old)
    sn, texts = strip(new)
    same = so == sn
    print('== %s' % name)
    if same:
        print('  1. the code without its quoted texts and comments: the same, %d lines' % len(sn))
    else:
        fails += 1
        d = next(k for k in range(max(len(so), len(sn))) if k >= len(so) or k >= len(sn) or so[k] != sn[k])
        print('  1. FAIL: the code differs at its line %d: %r / %r' % (d + 1, so[d] if d < len(so) else None,
                                                                       sn[d] if d < len(sn) else None))
    with tempfile.TemporaryDirectory(dir=ROOT) as tmp:          # lint wants its file on this drive
        op = os.path.join(tmp, name + '.txt')
        open(op, 'w', encoding='utf-8', newline='').write(old)
        ko, lo = lint(op)
    kn, ln = lint(os.path.join(ROOT, p + '.txt'))
    errs_new = sum(v for k, v in kn.items() if k.startswith('ERROR'))
    print('  2. lint, main\'s file: %s; this file: %s; the same kinds and counts: %s%s'
          % (lo, ln, ko == kn, '' if not errs_new else '  (errors: %s)' % ', '.join(
              '%s x%d' % (k[6:], v) for k, v in kn.items() if k.startswith('ERROR'))))
    fails += ko != kn
    left = [t for t in texts if WORDS.search(t)]
    print('  3. quoted texts with "chance" or "share" left: %d%s' % (len(left), ''.join('\n       "%s"' % t for t in left)))
print()
print('%d program(s), %d failed' % (len(PROGS), fails))
sys.exit(1 if fails else 0)
