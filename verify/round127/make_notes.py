"""make_notes.py TESTS_DIR: the change notes of round 127 (docs/changes), from the note at the top of each program and the last line
of its saved test.  TESTS_DIR holds one <Program>.txt for each, the output of verify/standard/tests/test_<Program>.py."""
import glob, os, re, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); T = sys.argv[1]; made = []; table = []
for f in sorted(glob.glob(REPO + '/programs/*.txt') + glob.glob(REPO + '/extras/*/*.txt')):
    s = open(f, encoding='utf-8').read(); m = re.match(r'(.+)_beta_ver(\d+)\.txt', os.path.basename(f))
    if not m: continue
    n, v = m[1], int(m[2]); h = re.search(r'^// beta ver%02d \(22 Dec 2026\): Round 127, ?((?:.*\n)(?://   .*\n)*)' % v, s, re.M)
    if not h: continue
    t = ' '.join(re.sub(r'^//', '', l).strip() for l in h[1].split('\n')).strip()
    t = re.sub(r'^(?:a )?small (?:faults?|things?) of the Virtual Calculator check(, all with very large tables)?: |^from the Virtual Calculator check: ', lambda k: 'With very large tables: ' if k[1] else '', t)
    t = re.sub(r'\s+', ' ', t); t = t[0].upper() + t[1:]
    if not t.endswith(('.', '."')): t += '.'
    r = [l for l in open(os.path.join(T, n + '.txt'), encoding='utf-8', errors='replace').read().split('\n') if l.strip()][-1]
    k = re.match(r'(\d+) (?:checks|passed), 0 (?:failed|FAIL)', r)
    if not k: sys.exit('%s: the test says %r' % (n, r))
    d = os.path.relpath(os.path.dirname(f), REPO).replace(os.sep, '/')
    q = os.path.join(REPO, 'extras/games' if d == 'extras/games' else 'docs/changes', '%s_beta_ver%02d_CHANGES.md' % (n, v))
    if os.path.exists(q) and 'Round 127' not in open(q, encoding='utf-8').read(): sys.exit('exists: ' + q)
    open(q, 'w', encoding='utf-8', newline='').write('''# %s_beta_ver%02d: changes (22 December 2026)

Round 127: small faults that the Virtual Calculator check of 22 December 2026 found. Everything in the note of beta ver%02d still holds, except where a line here says otherwise. `verify/round127/fix_%s.py` builds this version from beta ver%02d.

## What changed

%s

## Checks

- `verify/standard/tests/test_%s.py`: %s checks, 0 failed.
- `verify/standard/tests/test_AllPrograms.py`: used at random; no stop, no form line past an edge, no two texts on each other.
- `verify/round127/README.md` says what was seen on the Virtual Calculator. Not tried on a G1 or a G2.
''' % (n, v, v - 1, n, v - 1, t, n, k[1])); made.append(n); table.append('| %s beta ver%02d | %s |' % (n, v, t))
print(len(made), 'notes:', ' '.join(made)); open(os.path.join(T, 'table.md'), 'w', encoding='utf-8').write('\n'.join(table) + '\n')
