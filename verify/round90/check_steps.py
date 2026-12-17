#!/usr/bin/env python3
"""check_steps.py -- runs every command that Lessons Learned section 17 (v7zzzw) and section 12 of
docs/ppl-rules-for-any-assistant.md (version 5) tell another AI to run, exactly as they are printed there, and checks
the example program of that file (TBL2X2 version 3) the way section 17 says a program is checked.  Round 90,
16 Dec 2026.

Run from anywhere, with HPKIT set to a copy of hp-prime-kit (git clone https://github.com/JordiRigau/hp-prime-kit):
    HPKIT=/tmp/kit/hp-prime-kit-HEAD python3 verify/round90/check_steps.py
It makes the gate's folder the way section 17 says (a copy of tools/ with the kit zipped beside it) in a scratch
folder of its own, and changes nothing in the repository.  Its output is check_steps_output.txt beside it.

Parts:
  S  the setup: the gate's folder, made as section 17 prints it
  G  the gate, the case scan, the fleet check and the screen-text check on three programs: a program of the main set
     (TestChooser beta ver02), MeanDemo (verify/round90/example) and TBL2X2 version 3, which is read out of the rules
     file itself, so that the file's example is the one checked
  H  the harness: the smoke test as printed, the script form of step 2 (choose, answer, press, execute, pages), and
     TBL2X2 in seven states (the default table, Cancel, a count over 100,000, a count of 2.5, a row of zeros, a cell of
     0, the largest counts), each number on its screen worked out again in Python
  V  the example verify script, verify/round90/example/verify_MeanDemo.py
  W  TBL2X2's widest lines at font 2, measured with the glyph widths measured on the Virtual Calculator
     (verify/round11/glyph_widths_vc.json), and its longest returned line set as the Program Catalog's box sets it
     (tools/msgbox_fit_v1.py, returned_lines); its refusals set as a message box sets them
  M  the monkey test as printed (1,000 runs on TBL2X2 and on MeanDemo, 200 on TestChooser)
"""
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
TOOLS = os.path.join(REPO, 'tools')
HPKIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
sys.path.insert(0, TOOLS)

results = []


def check(tag, ok, text):
    results.append((tag, bool(ok)))
    print('%s %s: %s' % ('PASS' if ok else 'FAIL', tag, text))


def run(cmd, cwd=REPO, timeout=1800):
    env = dict(os.environ, HPKIT=HPKIT)
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env)
    return p.returncode, p.stdout + p.stderr


# ------------------------------------------------------------------ S: the setup, as section 17 prints it
print('== S: the setup')
scratch = tempfile.mkdtemp(prefix='round90_')
gate = os.path.join(scratch, 'gate')
os.makedirs(os.path.join(gate, 'Community_Library', 'github'))
shutil.copytree(TOOLS, os.path.join(gate, 'tools'), ignore=shutil.ignore_patterns('__pycache__'))
kitzip = os.path.join(gate, 'Community_Library', 'github', 'JordiRigau__hp-prime-kit.zip')
kitparent, kitname = os.path.split(os.path.abspath(HPKIT))
with zipfile.ZipFile(kitzip, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(HPKIT):
        dirs[:] = [d for d in dirs if d != '.git']
        for f in files:
            full = os.path.join(root, f)
            z.write(full, os.path.relpath(full, kitparent))
check('S1', os.path.getsize(kitzip) > 100000, 'the kit zipped beside a copy of tools/ (%s, %d bytes)' % (kitname, os.path.getsize(kitzip)))

# the example of the rules file, read out of the file itself
rules = open(os.path.join(REPO, 'docs', 'ppl-rules-for-any-assistant.md'), encoding='utf-8').read()
m = re.search(r'## 13\. A complete example that passes the checks\n.*?```\n(.*?)```', rules, re.S)
tbl_src = m.group(1)
tbl = os.path.join(scratch, 'TBL2X2.txt')
open(tbl, 'w', encoding='utf-8').write(tbl_src)
same = tbl_src == open(os.path.join(HERE, 'TBL2X2_v3.txt'), encoding='utf-8').read()
check('S2', same, 'the example in the rules file is TBL2X2_v3.txt, character for character (%d lines)' % len(tbl_src.splitlines()))

progs = {
    'TestChooser': os.path.join(REPO, 'programs', 'TestChooser_beta_ver02.txt'),
    'MeanDemo': os.path.join(HERE, 'example', 'MeanDemo.txt'),
    'TBL2X2': tbl,
}
calls = {'TestChooser': 'TestChooser()', 'MeanDemo': 'MeanDemo()', 'TBL2X2': 'TBL2X2()'}

# ------------------------------------------------------------------ G: step 1
print('\n== G: step 1, the gate and the checks the gate does not run')
for name, path in progs.items():
    rc, out = run([sys.executable, os.path.join(gate, 'tools', 'ppl_gate_v1e.py'), path], cwd=os.path.join(gate, 'tools'))
    lint0 = re.search(r'hp-prime-kit lint: 0 error\(s\)', out) is not None
    hard = re.search(r'hard errors \(E2/E3/E6/E8/E10/E11/E12\): none', out) is not None
    passed = 'RESULT: PASS' in out
    summary = [ln.strip() for ln in out.splitlines() if re.match(r'\s*[1-5]\. ', ln)]
    check('G1 ' + name, passed and lint0 and hard, 'gate: RESULT: PASS, kit lint 0 errors, no hard errors | ' + ' | '.join(summary))
    rc, out = run([sys.executable, os.path.join(TOOLS, 'case_scan_v3.py'), '--strict', path])
    found = sorted(ln for ln in out.splitlines() if ln.startswith(('CASE', 'SAME-NAME')))
    if name == 'TestChooser':
        # an older program: one pair that differs only in case, written before rule 58, which passes Check and runs
        known = ['CASE TestChooser_beta_ver02.txt tcHATCH (file-local), tcHatch (routine)']
        check('G2 ' + name, found == known, 'case_scan_v3 --strict: the one known pair of an older program, %r' % found)
    else:
        check('G2 ' + name, rc == 0 and not found, 'case_scan_v3 --strict: exit %d, %s' % (rc, out.strip().splitlines()[-1] if out.strip() else ''))
    rc, out = run([sys.executable, os.path.join(TOOLS, 'screen_text_v1.py'), path])
    ok = re.search(r'places against the rules: 0 in 0 programs', out) is not None
    check('G3 ' + name, ok, 'screen_text_v1: ' + (out.strip().splitlines()[-1] if out.strip() else ''))
fleet = sorted(os.path.join(REPO, 'programs', f) for f in os.listdir(os.path.join(REPO, 'programs')) if f.endswith('.txt'))
rc, out = run([sys.executable, os.path.join(TOOLS, 'fleet_names_v2.py')] + fleet + [progs['MeanDemo'], tbl])
last = out.strip().splitlines()[-1]
check('G4', ' 0 collisions' in last and ' 0 untagged' in last and ' 0 built-in matches' in last,
      'fleet_names_v2 over programs/*.txt, MeanDemo and TBL2X2: ' + last)

# ------------------------------------------------------------------ H: step 2
print('\n== H: step 2, the harness')
for name, path in progs.items():
    rc, out = run([sys.executable, os.path.join(TOOLS, 'ppl_run_v3e.py'), path, '--call', calls[name], '--idle-key', '4'])
    bad = [ln for ln in out.splitlines() if re.search(r'warning|PPLError|Traceback', ln, re.I)]
    check('H1 ' + name, rc == 0 and not bad, 'smoke test (--idle-key 4): ' + ' | '.join(ln.strip() for ln in out.strip().splitlines()[-2:]))

import prime_facts_v1
prime_facts_v1.apply()
from ppl_run_v3e import Harness, CANCEL
from scipy import stats


def texts(h):
    return [t.text for pg in h.pages for t in pg.texts] if h.pages else []


def tbl_case(cells, cancel=False):
    h = Harness(tbl, strict=True)
    if cancel:
        h.answer(CANCEL)
    else:
        h.answer(dict(zip(['tbA', 'tbB', 'tbC', 'tbD'], cells)))
    h.press('Enter')                                     # the key that leaves the result page
    r = h.execute('TBL2X2()')
    return h, r


def py_tbl(a, b, c, d):
    r1, r2, c1, c2 = a + b, c + d, a + c, b + d
    n = r1 + r2
    x2 = n * (a * d - b * c) ** 2 / (r1 * r2 * c1 * c2)
    yt = n * max(0.0, abs(a * d - b * c) - n / 2) ** 2 / (r1 * r2 * c1 * c2)
    hh = 0.5 if min(a, b, c, d) == 0 else 0.0
    orr = (a + hh) * (d + hh) / ((b + hh) * (c + hh))
    se = (1 / (a + hh) + 1 / (b + hh) + 1 / (c + hh) + 1 / (d + hh)) ** 0.5
    return x2, yt, orr, orr * math.exp(-1.959964 * se), orr * math.exp(1.959964 * se), hh


def commas(s):
    # the reference: a comma before every three digits in each run of 4 or more digits not after a point
    def one(mo):
        run_, start = mo.group(0), mo.start()
        if len(run_) < 4 or (start > 0 and s[start - 1] == '.'):
            return run_
        k = len(run_) % 3 or 3
        return run_[:k] + ''.join(',' + run_[i:i + 3] for i in range(k, len(run_), 3))
    return re.sub(r'\d+', one, s)


def prime_fixed(x, d):
    """STRING(x, 2, d) as the Prime writes it (Lessons Learned section 3; section 4 of the short rules): d decimals, but
    at most 12 significant digits, so fewer decimals as the whole part grows; and scientific, with d decimals, the
    Prime's small capital E and its own minus sign, from 1E12 and for a value below 10^-d."""
    MINUS, E = '\u2212', '\u1d07'
    if x != 0 and (abs(x) >= 1e12 or abs(x) < 10 ** -d):
        m, e = ('%.*e' % (d, x)).split('e')
        e = int(e)
        return m.replace('-', MINUS) + E + (MINUS if e < 0 else '') + str(abs(e))
    whole = len('%d' % abs(int(x))) if abs(x) >= 1 else 0
    return ('%.*f' % (max(0, min(d, 12 - whole)), x)).replace('-', MINUS)


def pstr(p):
    return 'p < 0.0001' if p < 0.0001 else 'p = %.4f' % p


# the script form printed in step 2, on a program of the main set
h = Harness(progs['TestChooser'], strict=True)
h.choose(0)
r = h.execute('TestChooser()')
check('H2', r == 'TestChooser: no test looked at', 'script form: h.choose(0) then h.execute: returned %r' % r)

# TBL2X2 in eight states: four tables worked out, three refusals and a Cancel
widest = []
for label, cells in [('default table', (10, 20, 30, 15)), ('a cell of 0', (0, 12, 7, 9)),
                     ('largest counts', (100000, 0, 0, 100000)), ('large and unequal', (99999, 1, 3, 87654))]:
    h, r = tbl_case(cells)
    shown = texts(h)
    x2, yt, orr, lo, hi, hh = py_tbl(*map(float, cells))
    p1 = 2 * stats.norm.cdf(-(x2 ** 0.5))
    py = 2 * stats.norm.cdf(-(yt ** 0.5))
    want = ['a = %s   b = %s' % (commas('%d' % cells[0]), commas('%d' % cells[1])),
            'c = %s   d = %s' % (commas('%d' % cells[2]), commas('%d' % cells[3])),
            '\u03c7\u00b2 = %s (1 df),  %s' % (commas(prime_fixed(x2, 3)), pstr(p1)),
            'Yates \u03c7\u00b2 = %s,  %s' % (commas(prime_fixed(yt, 3)), pstr(py)),
            'Odds ratio = %s' % commas(prime_fixed(orr, 3)),
            '95% CI from ' + commas(prime_fixed(lo, 3)),
            '          to ' + commas(prime_fixed(hi, 3))]
    note = '(0.5 added to every cell, because a cell was 0)'
    missing = [w for w in want if w not in shown]
    note_ok = (note in shown) == (hh > 0)
    ret_want = 'Chi-square = %s, %s' % (commas(prime_fixed(x2, 3)), pstr(p1))
    # a check that can fail (Lessons Learned rule 48): one digit changed in a copy of this screen must be reported
    tampered = [re.sub(r'\d', lambda mo: str((int(mo.group(0)) + 1) % 10), t, count=1) if t.startswith('95% CI from') else t
                for t in shown]
    can_fail = any(w not in tampered for w in want)
    check('H3 ' + label, not missing and note_ok and can_fail and r == ret_want,
          'cells %s: every number on the screen is Python\'s (chi-square %s, Yates %s, OR %s, CI %s to %s, the note '
          'on a cell of 0 %s), a digit changed in a copy is reported, returned %r%s'
          % (cells, prime_fixed(x2, 3), prime_fixed(yt, 3), prime_fixed(orr, 3), prime_fixed(lo, 3), prime_fixed(hi, 3),
             'shown' if hh > 0 else 'absent', r, ('; MISSING ' + repr(missing)) if missing else ''))
    widest += [t for t in shown]
for label, cells, sentence in [('a count over 100,000', (100001, 1, 1, 1), 'must be from 0 to 100,000'),
                               ('a count of 2.5', (2.5, 1, 1, 1), 'must be a whole number'),
                               ('a row of zeros', (0, 0, 5, 7), 'total of the 2 x 2 table is 0')]:
    h, r = tbl_case(cells)
    txt = ' '.join(b.text for b in h.msgboxes)
    check('H4 ' + label, sentence in txt and r == 'TBL2X2: nothing worked out',
          'refused with %r, returned %r' % (txt[:110], r))
h, r = tbl_case(None, cancel=True)
check('H5 Cancel', r == 'TBL2X2: no table', 'Cancel on the form: returned %r' % r)

# ------------------------------------------------------------------ V: step 3, the example verify script
print('\n== V: step 3, the example verify script')
rc, out = run([sys.executable, os.path.join(HERE, 'example', 'verify_MeanDemo.py')], cwd=os.path.join(HERE, 'example'))
check('V1', rc == 0 and '0 failures' in out, 'verify_MeanDemo.py: ' + out.strip().splitlines()[-1])

# ------------------------------------------------------------------ W: widths, returned lines and boxes
print('\n== W: the widest lines, measured')
import json
import msgbox_fit_v1
gw = json.load(open(os.path.join(REPO, 'verify', 'round11', 'glyph_widths_vc.json')))


def width(text, font):
    return sum(gw.get(str(ord(ch)), [6, 7, 8])[font - 1] for ch in text)


# the widest numbers a page can show: every line of the four states above, and the longest of each kind
extreme = (100000, 0, 0, 100000)
x2, yt, orr, lo, hi, hh = py_tbl(*map(float, extreme))
lines2 = set(t for t in widest if not t.startswith('2 x 2') and not t.startswith('Any key') and not t.startswith('(0.5'))
lines2 |= {'Odds ratio = ' + commas(prime_fixed(99999.999 ** 2 / 0.25 / 1e1, 3))}
lines2 |= {'95% CI from ' + commas('%.3f' % 99999.999), '          to ' + commas('%.3f' % 999999999999.0)}
worst = max(lines2, key=lambda t: width(t, 2))
check('W1', 10 + width(worst, 2) <= 318, 'widest font-2 line ends at x = %d of 320: %r' % (10 + width(worst, 2), worst))
note = '(0.5 added to every cell, because a cell was 0)'
check('W2', 10 + width(note, 1) <= 318, 'the note at font 1 ends at x = %d' % (10 + width(note, 1)))
longest_ret = 'Chi-square = %s, p < 0.0001' % commas('%.3f' % 399999.999)
n_ret = len(msgbox_fit_v1.returned_lines('TBL2X2', longest_ret))
check('W3', n_ret <= 5, 'the longest returned line takes %d of the box\'s 5 lines: %r' % (n_ret, longest_ret))
for s in ["Each count of the 2 x 2 table must be from 0 to 100,000, so nothing was worked out.",
          "Each count of the 2 x 2 table must be a whole number, so nothing was worked out.",
          "A row or column total of the 2 x 2 table is 0, so the chi-square cannot be worked out."]:
    nb = len(msgbox_fit_v1.box_lines(s))
    check('W4', nb <= 5, 'refusal takes %d of a message box\'s 5 lines: %r' % (nb, s[:60]))

# ------------------------------------------------------------------ M: step 5, the monkey test
print('\n== M: step 5, the monkey test')
for name, runs in [('TBL2X2', 1000), ('MeanDemo', 1000), ('TestChooser', 200)]:
    rc, out = run([sys.executable, os.path.join(TOOLS, 'monkey_v1b.py'), progs[name], calls[name], '--runs', str(runs), '--lists'],
                  timeout=7200)
    tail = [ln.strip() for ln in out.strip().splitlines()[-4:]]
    okline = re.search(r'OK\s+(\d+)', out)
    ok = okline is not None and int(okline.group(1)) == runs and not re.search(r'\b(CRASH|GUARD|FREEZE|STALL|STATE)\b\s+\d', out)
    check('M ' + name, ok, ' | '.join(tail))

shutil.rmtree(scratch, ignore_errors=True)
n_fail = sum(1 for _, ok in results if not ok)
print('\n%d checks, %d failures' % (len(results), n_fail))
sys.exit(1 if n_fail else 0)
