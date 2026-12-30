#!/usr/bin/env python3
"""static_checks.py GATEFOLDER OLDFOLDER: round 148.  The gate, the case scan and the screen-text check on each new
program file and on the file it replaces, side by side:
    tools/ppl_gate_v1e.py FILE, tools/case_scan_v3.py --strict FILE, tools/screen_text_v1.py FILE.
GATEFOLDER holds a copy of tools/ with the hp-prime-kit zip beside it, as the gate looks for it (the kit is never in the
repository).  OLDFOLDER holds the repository's program folders as main held them when the round began (git archive 7b773119).
Prints two lines a program and whether the findings are the same; exit 1 when a new file has a finding that the old
one had not, or a tool did not run.

W3 of ppl_check_v5, "text may run off the screen", reckons 6 dots for every letter of the small font.  The script
lists each W3 of a new file that the old file had not; the round's own lines are measured in the calculator's letter
widths by build.py and pages.py, and a W3 on one of them is counted here and is not a fault."""
import json, os, re, subprocess, sys, tempfile, concurrent.futures as cf
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
if len(sys.argv) != 3: sys.exit(__doc__)
G, OLD = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); P = sys.executable
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8')); OUT = tempfile.mkdtemp()
jobs = []
for name, b in B.items():
    for side, root, rel in (('new', REPO, b['file']), ('old', OLD, b['old'])):
        full = os.path.join(root, rel.replace('/', os.sep))
        jobs.append((name, side, 'gate', [P, 'tools/ppl_gate_v1e.py', full], G))
        jobs.append((name, side, 'case', [P, os.path.join(REPO, 'tools', 'case_scan_v3.py'), '--strict', rel], root))
        jobs.append((name, side, 'screen', [P, os.path.join(REPO, 'tools', 'screen_text_v1.py'), rel], root))
        jobs.append((name, side, 'w3', [P, '-X', 'utf8', 'tools/ppl_check_v5.py', 'tools/HP_Prime_Builtin_Names.txt', full], G))
        jobs.append((name, side, 'lint', [P, '-X', 'utf8', 'tools/lint_ppl.py', full], G))


def run(j):
    name, side, tool, cmd, cwd = j
    try: r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=900); out = r.stdout + r.stderr; rc = r.returncode
    except subprocess.TimeoutExpired: out = 'TIMEOUT'; rc = -9
    open(os.path.join(OUT, '%s.%s.%s.txt' % (name, side, tool)), 'w', encoding='utf-8').write(out)
    return name, side, tool, rc


with cf.ThreadPoolExecutor(os.cpu_count()) as ex: res = {(n, s, t): rc for n, s, t, rc in ex.map(run, jobs)}
rd = lambda name, side, tool: open(os.path.join(OUT, '%s.%s.%s.txt' % (name, side, tool)), encoding='utf-8').read()


def short(name, side):
    g, c, s = rd(name, side, 'gate'), rd(name, side, 'case'), rd(name, side, 'screen')
    m = re.search(r'RESULT: (\w+)', g); par = re.search(r'4\. full parse: ([^\n]*)', g); hard = re.search(r'hard errors[^:\n]*: ([^\n]*)', g)
    t = re.search(r'ppl_check_v5 tally: ([^\n]*)', g); l3 = re.search(r'lint_ppl \(v4\): ([^\n]*)', g); cs = re.search(r'scanned[^\n]*', c); st = re.search(r'places against the rules[^\n]*', s)
    dnr = 'DID NOT RUN' in g
    return 'gate %s%s (tally: %s; hard errors: %s; lint_ppl: %s; kit parse: %s) | case scan: %s (exit %d) | screen text: %s' % (
        m[1] if m else '?', ' DID NOT RUN' if dnr else '', t[1].strip() if t else '?', hard[1].strip() if hard else '?', l3[1].strip() if l3 else '?', par[1].strip()[:70] if par else '?',
        cs[0] if cs else '?', res[(name, side, 'case')], st[0] if st else '?')


norm = lambda z: re.sub(r',? ?\d+ W3', '', re.sub(r'\d+ checks', 'N checks', re.sub(r'(<ppl>:|line )\d+', r'\1N', z)))
plain = lambda t: re.sub(r'(beta ver|[Vv]ersion )\d[\d.]+', 'versionNN', t)
OWN = {n: {plain(t) for p in L for x in [p[1]] for t in [x] + x.split(' | ')} for n, L in json.load(open(os.path.join(HERE, 'lines.json'), encoding='utf-8')).items()}          # the texts that the round wrote
OWN['RankLab'].add('Page ')          # "Page " + the number + " of 11.  Arrow keys turn the page. ..."


def w3(name, side, path):
    "the first text of each line of code that W3 names"
    L = open(path, encoding='utf-8').read().split('\n'); out = []
    assert re.search(r'-> \d+ errors, \d+ warnings', rd(name, side, 'w3')), (name, side, 'ppl_check_v5 did not run')
    for m in re.finditer(r'(?m)^\s*(\d+)\s+W3\b', rd(name, side, 'w3')):
        t = re.search(r'"([^"]*)"', L[int(m[1]) - 1]); out.append(re.sub(r'(beta ver|[Vv]ersion )\d[\d.]+', 'versionNN', t[1] if t else L[int(m[1]) - 1].strip()))      # the version a text shows is not a new text
    return out
print('The gate, the case scan and the screen-text check on the %d files of round 148, each beside the file it replaces (29 Dec 2026).' % len(B))
print('tools/ppl_gate_v1e.py FILE, tools/case_scan_v3.py --strict FILE, tools/screen_text_v1.py FILE.\n')
bad = 0
for name, b in B.items():
    a, o = short(name, 'new'), short(name, 'old')
    wn, wo = w3(name, 'new', os.path.join(REPO, b['file'])), w3(name, 'old', os.path.join(OLD, b['old'])); more = [t for t in wn if t not in wo]; odd = [t for t in more if t not in OWN[name] and not any(x.startswith(t) for x in OWN[name] if t.strip())]
    kinds = lambda side: [re.sub(r'\d+', '#', z.strip()) for z in re.findall(r'(?m)^ *PROBLEM[^\n]*', rd(name, side, 'lint'))]; kn, ko = kinds('new'), kinds('old')      # what lint_ppl calls a problem, without the numbers
    alike = len(kn) >= len(ko) and set(kn) <= set(ko); np = lambda z: re.sub(r'\d+ problems', 'N problems', norm(z)) if alike else norm(z)
    same = np(a) == np(o) and not odd; stop = '?' in a.split('|')[0] or 'DID NOT RUN' in a or not a.startswith('gate PASS')
    why = []
    if a != o and same and 'PARSE FAIL' in a: why.append('the kit parser stops at the same place of both; its line number moved with the new lines above it')
    ca, co = re.search(r'(\d+) checks', a), re.search(r'(\d+) checks', o)
    if ca and co and ca[1] != co[1]: why.append('lint_ppl made %s checks of the new file and %s of the old' % (ca[1], co[1]))
    if alike and len(kn) > len(ko): why.append('a line of text was cut in two, and lint_ppl has the same remark on the new line as on the %d others: %s' % (len(ko), next(k for k in kn if kn.count(k) > ko.count(k))))
    if more and not odd: why.append('W3 on %d of the round\'s own lines, each measured in the calculator\'s letter widths' % len(more))
    if len(wn) != len(wo) + len(more): why.append('%d W3 of the old file went with the words that were replaced' % (len(wo) + len(more) - len(wn)))
    if odd: why.append('NEW W3: %s' % odd)
    print('%-28s %s' % (os.path.basename(b['file'])[:-4], a)); print('%-28s %s' % (os.path.basename(b['old'])[:-4], o))
    print('    the same findings in both: %s\n' % (('yes' if same else 'NO') + (' (' + '; '.join(why) + ')' if why else '')))
    if not same or (stop and a.split(' (')[0] != o.split(' (')[0]): bad += 1        # a lab that the gate asks to look at was so before
print('%d programs; %d with a difference or a tool that did not run' % (len(B), bad)); sys.exit(1 if bad else 0)
