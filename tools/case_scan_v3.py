"""case_scan_v3.py [--strict] FILE_OR_GLOB ... -- names that clash in one program, and across the fleet.

v1 (October 2026) reported, ignoring case, a routine or an EXPORT spelled like another of a different spelling, within a
file (IN-FILE) and across files (ACROSS).  v2 (29 Nov 2026, round 26) added SAME-NAME (one spelling for a routine and a
variable of the file: an error) and SHADOW (a LOCAL inside a routine spelled exactly like a routine or a file-level
variable).

v3 (30 Nov 2026, round 35) adds one report and keeps v2's as they were:
  CASE  two or more names of one file that are equal apart from case, of any kind: a routine, an EXPORT, a file-level
        LOCAL, or a LOCAL or a parameter inside a routine.  Lessons Learned rule 58 says that no two names of a program
        differ only in case, and v2 could not see a pair of file-level variables: GlassLab's first draft had glOd (the
        red line's difference) beside glOD (the chart's right end) and glOs (the spread) beside glOS (the spread at 32
        nodes), v2 reported nothing, and the verify script, which looks a name up ignoring case, read glOd where it
        asked for glOD.
        The calculator tells a program's own names apart by case (ChiTable's csGRID beside its routine csGrid has run on
        a G1 and a G2, BayesLab's byXB beside byXb on the Virtual Calculator: Lessons Learned v7zze), so a CASE line in a
        program that has run is a report to read, not a fault; with --strict, which a new program's checks use, every
        CASE line counts as an error.

    python3 tools/case_scan_v3.py --strict candidates/GlassLab_beta_ver01.txt
    python3 tools/case_scan_v3.py 'programs/*.txt' 'candidates/*.txt'
"""
import re, sys, glob, collections


def names(path):
    """[(name, kind)]: kind is export-fn, export, routine, file-local, local (inside a routine) or param"""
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
            m2 = re.match(r'([A-Za-z_]\w*)\s*\(([^()]*)\)', body)
            if m2:
                out.append((m2.group(1), 'export-fn'))
                for n in re.findall(r'[A-Za-z_]\w*', m2.group(2)): out.append((n, 'param'))
            else:
                for n in re.findall(r'([A-Za-z_]\w*)\s*(?::=[^,;]*)?', body.rstrip(';')): out.append((n, 'export'))
            continue
        m = re.match(r'LOCAL\s+(.*);', code)
        if m:
            kind = 'local' if (inside or raw.startswith((' ', '\t'))) else 'file-local'
            for n in re.findall(r'([A-Za-z_]\w*)\s*(?::=[^,;]*)?', m.group(1)): out.append((n, kind))
            continue
        m = re.match(r'([A-Za-z_]\w*)\s*\(([^()]*)\)\s*$', code)
        if m and not re.match(r'(IF|WHILE|FOR|CASE|RETURN|LOCAL)\b', code, re.I) and not raw.startswith((' ', '\t')):
            out.append((m.group(1), 'routine'))
            for n in re.findall(r'[A-Za-z_]\w*', m.group(2)): out.append((n, 'param'))
    return out


args = sys.argv[1:]
strict = '--strict' in args
pats = [a for a in args if a != '--strict'] or ['programs/*.txt']
files = sorted(set(f for p in pats for f in glob.glob(p) if 'Builtin' not in f))
glob_ = collections.defaultdict(set)
errors = 0; cases = 0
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
    allk = collections.defaultdict(lambda: collections.defaultdict(set))
    for n, k in ns: allk[n.lower()][n].add(k)
    for k, v in sorted(allk.items()):
        if len(v) > 1:
            cases += 1
            print('CASE', base, ', '.join('%s (%s)' % (n, '/'.join(sorted(kk))) for n, kk in sorted(v.items())))
for k, v in glob_.items():
    sp = {n for n, _ in v}; fs = {f for _, f in v}
    if len(sp) > 1 and len(fs) > 1: print('ACROSS', sorted(v))
if strict: errors += cases
print('scanned', len(files), 'files' + ('; %d SAME-NAME' % (errors - (cases if strict else 0)) if errors - (cases if strict else 0) else '')
      + ('; %d CASE' % cases if cases else '') + ('; --strict: every CASE is an error' if strict and cases else ''))
sys.exit(1 if errors else 0)
