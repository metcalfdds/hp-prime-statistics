#!/usr/bin/env python3
"""words_only.py -- round 108: compares each CipherLab program with the one before (commit e6c783d) and shows that only the
version line at its head and the page "A Fair Warning" changed; and that the disclaimer stands, word for word the same,
in the five programs, the five notes, the five web pages and the README.

  python3 verify/round108/words_only.py"""
import difflib, os, re, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); BEFORE = 'e6c783d'
DISC = 'The techniques demonstrated here are well-known, existing methods that are taught in many cryptography books.'
now = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read().replace('\r\n', '\n')
flat = lambda t: re.sub(r'\s+', ' ', re.sub(r'",\s*"', ' ', t)); bad = 0
for n in range(1, 6):
    p = 'cipherlab/CipherLab%d_Claude.txt' % n; a = subprocess.run(['git', 'show', BEFORE + ':' + p], cwd=ROOT, capture_output=True).stdout.decode('utf-8').replace('\r\n', '\n').split('\n'); b = now(p).split('\n')
    i = max(k for k, l in enumerate(b) if '{"A Fair Warning",' in l); j = next(k for k in range(i, len(b)) if '}' in b[k]); out = []
    for tag, a1, a2, b1, b2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal': out.append('head' if b2 <= 16 and all(l.startswith('//') for l in b[b1:b2]) else 'warning page' if i < b1 + 1 and b2 <= j + 1 else 'ELSEWHERE line %d' % (b1 + 1))
    page = re.findall(r'"([^"]*)"', '\n'.join(b[i:j + 1])); ok = set(out) == {'head', 'warning page'} and ' '.join(page[1:4]) == DISC and len(page) <= 12; bad += not ok
    print('Part %d: changed only in %s; the page has %d lines, the disclaimer first: %s' % (n, ' and '.join(sorted(set(out))), len(page) - 1, ' '.join(page[1:4]) == DISC))
for p in ['cipherlab/CipherLab%d_Claude_notes.txt' % n for n in range(1, 6)] + ['cipherlab/CipherLab%d_Claude_web.html' % n for n in range(1, 5)] + ['cipherlab/index.html', 'cipherlab/README.md']:
    k = flat(now(p)).count(DISC); bad += k < 1; print('%-44s the disclaimer stands there: %s' % (p, 'yes' if k else 'NO'))
print('all as it should be' if not bad else 'PROBLEMS: %d' % bad)