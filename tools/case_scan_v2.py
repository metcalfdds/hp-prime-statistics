"""case_scan_v2.py FILE_OR_GLOB ... -- names that clash in one program, and across the fleet.

v1 (October 2026) reported, ignoring case, a routine or an EXPORT spelled like another of a different spelling, within a
file (IN-FILE) and across files (ACROSS).  It did not read the file-level LOCAL lines, and two names of the SAME spelling
made one entry, so it was silent when RegressLab's first draft (round 26, 29 Nov 2026) had a file-level LOCAL rgP (the
number of terms) beside a routine rgP(v) (a chance's format): one name for two things, which the harness accepted
(it keeps routines and variables apart) and which the gate, fleet_names and v1 all passed.

v2 adds two reports and keeps v1's as they were:
  SAME-NAME  one spelling for a routine and a variable of the file (a file-level LOCAL or an EXPORT): an error.
  SHADOW     a LOCAL inside a routine spelled exactly like a routine or a file-level variable of the file: the local
             hides it inside that routine; read each one.
  IN-FILE, ACROSS  as v1 (a routine or an EXPORT, ignoring case).
What v2 does not report: a file-level LOCAL that differs from a routine only in case.  The calculator tells those apart:
ChiTable's file-level csGRID beside its routine csGrid has run on a G1 and a G2, and BayesLab's byXB beside byXb on the
Virtual Calculator (Lessons Learned v7zze).

    python3 tools/case_scan_v2.py candidates/RegressLab_beta_ver01.txt
    python3 tools/case_scan_v2.py 'programs/*.txt' 'candidates/*.txt'
"""
import re, sys, glob, collections


def names(path):
    """[(name, kind)]: kind is export-fn, export, routine, file-local, or local (inside a routine)"""
    out = []; inpy = False; inside = False
    for ln in open(path, encoding='utf-8', errors='replace'):
        s = ln.strip()
        if s.startswith('#PYTHON'): inpy = True
        if inpy:
            if s.startswith('#END'): inpy = False
            continue
        code = re.sub(r'"[^"]*"', '""', s).split('//')[0]       # strings out first: a help text's words are not names
        raw = re.sub(r'"[^"]*"', '""', ln).split('//')[0]
        if re.match(r'BEGIN\b', code): inside = True
        if re.match(r'END;\s*$', raw.rstrip()) and not raw.startswith((' ', '\t')): inside = False
        m = re.match(r'EXPORT\s+(.*)', code)
        if m:
            body = m.group(1)
            m2 = re.match(r'([A-Za-z_]\w*)\s*\(', body)
            if m2: out.append((m2.group(1), 'export-fn'))
            else:
                for n in re.findall(r'([A-Za-z_]\w*)\s*(?::=[^,;]*)?', body.rstrip(';')): out.append((n, 'export'))
            continue
        m = re.match(r'LOCAL\s+(.*);', code)
        if m:
            kind = 'local' if (inside or raw.startswith((' ', '\t'))) else 'file-local'
            for n in re.findall(r'([A-Za-z_]\w*)\s*(?::=[^,;]*)?', m.group(1)): out.append((n, kind))
            continue
        m = re.match(r'([A-Za-z_]\w*)\s*\([^()]*\)\s*$', code)
        if m and not re.match(r'(IF|WHILE|FOR|CASE|RETURN|LOCAL)\b', code, re.I) and not raw.startswith((' ', '\t')):
            out.append((m.group(1), 'routine'))
    return out


pats = sys.argv[1:] or ['programs/*.txt']
files = sorted(set(f for p in pats for f in glob.glob(p) if 'Builtin' not in f))
glob_ = collections.defaultdict(set)
errors = 0
for f in files:
    ns = names(f); base = f.split('/')[-1]
    routines = {n for n, k in ns if k in ('routine', 'export-fn')}
    variables = {n for n, k in ns if k in ('file-local', 'export')}
    for n in sorted(routines & variables):
        print('SAME-NAME', base, n, '(a routine and a variable of the file)'); errors += 1
    for n in sorted({n for n, k in ns if k == 'local'} & (routines | variables)):
        print('SHADOW', base, n, '(a LOCAL inside a routine, spelled like %s)' % ('a routine' if n in routines else 'a file-level variable'))
    d = collections.defaultdict(set)
    for n, k in ns:
        if k in ('routine', 'export-fn', 'export'):
            d[n.lower()].add(n); glob_[n.lower()].add((n, base))
    for k, v in d.items():
        if len(v) > 1: print('IN-FILE', base, sorted(v))
for k, v in glob_.items():
    sp = {n for n, _ in v}; fs = {f for _, f in v}
    if len(sp) > 1 and len(fs) > 1: print('ACROSS', sorted(v))
print('scanned', len(files), 'files' + ('; %d SAME-NAME' % errors if errors else ''))
sys.exit(1 if errors else 0)
