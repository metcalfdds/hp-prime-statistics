#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzn.py -- round 35 (30 Nov 2026): Lessons Learned v7zzn from v7zzm, by exact replacements (each old text
must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzn" block at the top; in section 5,
tools/case_scan_v3.py; in section 12, a number rounded and then written with significant digits, and an abbreviation on a
help page; in section 13, a histogram of a few values; in section 14, rules 44 and 58 with case_scan_v3, and rules 64 to
66; in section 15, the candidate GlassLab beta ver01; in section 16, the driver's search of the Program Catalog and
GlassLab's tour.  The numbers are read from the round's records (the verify script's output, the monkey test's, the
labels' run, the tour's captures, vc_numbers.py's output and vc_record.txt) and from a run of case_scan_v3 over the fleet.
Then it removes v7zzm (git keeps it).

Run from the repository's root, after the checks and the tour:   python3 verify/round35/make_ll_v7zzn.py
"""
import io, os, re, sys, glob, subprocess
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
OLD, NEW = 'docs/lessons-learned_v7zzm.md', 'docs/lessons-learned_v7zzn.md'
s = io.open(OLD, encoding='utf-8', newline='').read()


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1:
        sys.exit('BUILD STOPPED: %s: %d matches (wanted 1): %r' % (what, c, a[:80]))
    s = s.replace(a, b)


def n(x):
    return '{:,}'.format(x)


def rd(p):
    return io.open(p, encoding='utf-8').read()


def grab(pat, text):
    m = re.search(pat, text, re.S)
    if not m: sys.exit('BUILD STOPPED: no %r' % pat)
    return m.groups()


VF = rd('verify/verify_GlassLab_beta_ver01_output.txt').strip().split('\n')[-1]
NCHK = int(grab(r'(\d+) checks, 0 failed', VF)[0])
MO = rd('verify/monkey_GlassLab_beta_ver01_output.txt')
NMON, TMON = (int(x) for x in grab(r'GlassLab\(\): (\d+) runs, \d+ events each, (\d+) s', MO))
assert int(grab(r'OK\s+(\d+)', MO)[0]) == NMON
LB = rd('verify/round35/monkey_labels_GlassLab_output.txt')
assert 'RESULT: PASS' in LB
NLAB = int(grab(r'GlassLab_beta_ver01: (\d+) runs', LB)[0])
NCAP = len([f for f in os.listdir('verify/round35/vc') if f.endswith('.png')])
NCAP1 = len([f for f in os.listdir('verify/round35/vc_first_file/vc') if f.endswith('.png')])
NREAD, NTXT, NTES, NEYE = (int(x) for x in grab(r'(\d+) captures read .*; (\d+) texts with a digit, (\d+) found by tesseract, '
                                               r'(\d+) to read by eye', rd('verify/round35/vc_numbers_output.txt').strip().split('\n')[-1]))
VR = rd('verify/round35/vc_record.txt')
TCHECK = grab(r'Checked at (\d\d:\d\d) is the final file', VR)[0]
TSPAN = grab(r'Toured from (\d\d:\d\d) to (\d\d:\d\d), every stage', VR)
fleet = sorted(glob.glob('programs/*.txt')) + sorted(f for f in glob.glob('candidates/*.txt') if 'GlassLab' not in f) + \
    sorted(glob.glob('extras/sudoku/Sudoku_beta_ver*.txt'))
cs = subprocess.run([sys.executable, 'tools/case_scan_v3.py'] + fleet, capture_output=True, text=True).stdout
NCASE = sum(1 for l in cs.splitlines() if l.startswith('CASE '))
NCASEF = len(set(l.split()[1] for l in cs.splitlines() if l.startswith('CASE ')))
NFILES = int(grab(r'scanned (\d+) files', cs)[0])
gl = subprocess.run([sys.executable, 'tools/case_scan_v3.py', '--strict', 'candidates/GlassLab_beta_ver01.txt'], capture_output=True, text=True)
assert gl.returncode == 0, gl.stdout

# ---- the title line
rep('*Roger Metcalf & Claude · v7zzm · 30 November 2026, round 34: LRLab beta ver02, and what a model of the calculator\'s 12 digits '
    'found in it:',
    '*Roger Metcalf & Claude · v7zzn · 30 November 2026, round 35: GlassLab, the third program for the second volume, and what its '
    'checks found: two variables whose names differ only in case, a number that grows with what a student types, a number rounded '
    'and then written with significant digits, a histogram of a few values, the abbreviations of a help page, and the last rows '
    'of the Program Catalog (v7zzm 30 November 2026, round 34: LRLab beta ver02, and what a model of the calculator\'s 12 digits '
    'found in it:', 'title')

# ---- the "What changed" block
rep('**What changed in v7zzm** (30 Nov 2026, night;',
    '**What changed in v7zzn** (30 Nov 2026, morning; round 35, `verify/round35/README.md`: GlassLab beta ver01, the third program '
    'for the second volume of the Statisticles books, on glass: the match interval of the ASTM standards beside the likelihood '
    'ratio for the refractive index; a candidate in `candidates/`, not one of the 36 *Statisticles*):\n\n'
    '- **Two variables whose names differ only in case** (§5, §14 rules 44, 58 and 65). GlassLab\'s first draft had four pairs of '
    'names that differ only in case: the file-level variables `glOd` (the red line\'s difference) and `glOD` (the chart\'s right '
    'end), `glOs` and `glOS`, and the variables `glPL` and `glPR` beside the routines `glPl` and `glPr`. The verify script looks a '
    'name up ignoring case, and it read `glOd` where it asked for `glOD`. `tools/case_scan_v2.py` said nothing, because it compares '
    'only routines and EXPORTs by case. `tools/case_scan_v3.py` reports CASE for any two names of a file that are equal apart '
    'from case, of any kind, and with `--strict`, which a new program\'s verify script uses, every CASE is an error. Over the %d '
    'files of the fleet, the other candidates and the bonus it lists %d such pairs in %d files, which have run and are left as '
    'they are (the calculator tells a program\'s own names apart by case, v7zze).\n'
    '- **A number that grows with what a student types is laid out at its widest** (§14 rule 64). The labels under random use '
    '(`verify/round35/monkey_labels_GlassLab.py`) found "Z = −2,075,960: not similar", 126 pixels in the panel\'s 110; neither the '
    'verify script\'s hundred runs of the whole program nor the tour had typed two means so far apart for so small an SD. The panel '
    'says "Z < −9,999" or "Z > 9,999" from 9,999.5 on now, and the verify script lays out the widest Z (B30).\n'
    '- **A number rounded to decimals and then written with significant digits shows digits that were never worked out** (§12). '
    'The page of every number wrote a distance of −0.0228 SDs as "−0.0200": `glSig(ROUND(z, 2), 3)`. One rule does both now, '
    'three significant digits and at most two decimals ("−0.02").\n'
    '- **A histogram of a few values squeezes a curve drawn on its scale** (§13). With Lucy\'s three values each bar is one window, '
    'ten times the height of the sum of bumps, which the Virtual Calculator showed in the bottom tenth of the chart; with 12 '
    'different values or fewer, the chart takes the curve\'s height and the bars are cut at the top.\n'
    '- **Every abbreviation of a help page is said in words on that page or an earlier one** (§12). GlassLab\'s help used ASTM, '
    'ICP-MS, LA-ICP-MS, micro-XRF, x̄, ȳ, σ and P(E | Hp) without saying what they are; it has nine pages now.\n'
    '- **The last rows of the Program Catalog** (§16). The driver looked for a row five rows at a time, and the list goes from its '
    'last row back to its first: with 45 rows the same views came round again, and the last three rows, GlassLab among them, '
    'were never shown. `vcdrive.run_program` steps one row more when a view comes round again.\n'
    '- **A check of the state at the end of a run remembers the idle key** (§14 rule 66). The harness presses Esc when the '
    'script is used up, and Esc on GlassLab\'s page of errors goes to the first page before it quits, so the example that opens '
    'the page of errors ended on the first page; the check reads the pages that were drawn.\n\n'
    '**What changed in v7zzm** (30 Nov 2026, night;' % (NFILES, NCASE, NCASEF), 'what changed')

# ---- section 5
rep('- **One spelling for one thing** (v7zze). A file-level variable and a routine of one spelling in one program',
    '- **Two names of one program that differ only in case, of any kind** (v7zzn). `tools/case_scan_v3.py` reports each such pair '
    '(CASE): two file-level variables, a variable and a routine, or a local and either, which `case_scan_v2` did not compare '
    '(GlassLab\'s first draft: `glOd` beside `glOD`, `glPL` beside the routine `glPl`). Run it with `--strict` on a new program, '
    'which makes every CASE an error; the programs that have run keep theirs (above).\n'
    '- **One spelling for one thing** (v7zze). A file-level variable and a routine of one spelling in one program', 'section 5')

# ---- section 12
rep('## 12 · Statistical wording\n\n',
    '## 12 · Statistical wording\n\n'
    '- **Round once, to the digits that are shown** (v7zzn; GlassLab\'s `glDst`). A distance of −0.0228 SDs rounded to two decimals '
    'and then written with three significant digits came out "−0.0200", whose last two zeros were never worked out, and 0.652 came '
    'out "0.650". Write a column with one rule: three significant digits and at most two decimals, "−0.02" and "0.65".\n'
    '- **Every abbreviation of a help page is said in words there or on an earlier page** (v7zzn; GlassLab\'s help). ASTM '
    '(ASTM International, which writes standards for laboratories), ICP-MS (inductively coupled plasma mass spectrometry), '
    'LA-ICP-MS (the same, where a laser takes the sample), micro-XRF (micro X-ray fluorescence), x̄ and ȳ (which means), σ (whose '
    'SD), and P(E | Hp) (the chance of the evidence if Hp is true) each get their words, and a page that names a soft key says '
    'what it does. When the words do not fit, the help gets another page (GlassLab\'s nine).\n', 'section 12')

# ---- section 13
rep('**A value a student may type back shows every digit** (v7zzg; DescribeLab\'s `dscV`)',
    '**A density curve over a histogram of a few values** (v7zzn; GlassLab\'s `glBuildR`). Scaled to the taller of the two, a '
    'histogram of three values (each bar one window) pressed the sum of bumps into the bottom tenth of the chart. With 12 '
    'different values or fewer, the chart takes the curve\'s height and the bars, cut at the top, only mark where the values '
    'are; the bumps themselves are dotted in orange.\n\n'
    '**A value a student may type back shows every digit** (v7zzg; DescribeLab\'s `dscV`)', 'section 13')

# ---- section 14
rep('44. **Run `tools/case_scan_v2.py` on a new program** (v7zzc; v2 since v7zze).',
    '44. **Run `tools/case_scan_v3.py --strict` on a new program** (v7zzc; v2 since v7zze, v3 since v7zzn).', 'rule 44')
rep('and, since v2, one spelling for a routine and a variable of the file (RegressLab\'s first `rgP`) and a local that hides a '
    'routine or a file-level variable.',
    'and, since v2, one spelling for a routine and a variable of the file (RegressLab\'s first `rgP`) and a local that hides a '
    'routine or a file-level variable, and, since v3, any two names of the file that differ only in case (CASE; `--strict` makes '
    'each one an error).', 'rule 44, its end')
rep('ProfileLab\'s `pfTH` and `pfTh` were taken one for the other. Run `tools/case_scan_v2.py`, which also finds a routine with the '
    'name of a variable.',
    'ProfileLab\'s `pfTH` and `pfTh` were taken one for the other, and GlassLab\'s `glOd` and `glOD`. Run `tools/case_scan_v3.py '
    '--strict`, which also finds a routine with the name of a variable; v2 compared only routines and EXPORTs by case.', 'rule 58')
rep('\n\n## 15 · Current fleet',
    '\n64. **A number that grows with what a student types is laid out at its widest in the verify script** (v7zzn). GlassLab\'s Z '
    'grows with the distance of the two means over a small SD; at five digits it ran out of the panel, and only the labels under '
    'random use found it. Find each text whose length depends on a typed value, lay out its widest form, and write a shorter form '
    'beyond a limit ("Z < −9,999").\n'
    '65. **A new program\'s verify script runs `tools/case_scan_v3.py --strict` and `tools/fleet_names_v2.py`** (v7zzn), so that a '
    'name added late is checked with the rest.\n'
    '66. **A check of the state at the end of a harness run remembers the idle key** (v7zzn). The harness presses its idle key when '
    'the script is used up, and the program acts on it before it quits (GlassLab: Esc on the page of errors goes to the first '
    'page), so read the pages that were drawn, not only the state at the end.'
    '\n\n## 15 · Current fleet', 'section 14')

# ---- section 15
rep('**A second candidate, not one of the 36** (round 33, v7zzl, 30 Nov 2026): **ProfileLab** beta ver01',
    '**A third candidate, not one of the 36** (round 35, v7zzn, 30 Nov 2026): **GlassLab** beta ver01 '
    '(`candidates/GlassLab_beta_ver01.txt`), the third program for the second volume: the match interval of the ASTM standards for '
    'the elements in glass (the *Handbook of Forensic Statistics*\' Table 18.1, a row for each element, k dragged by a finger, '
    'and the smallest k that puts every element inside), how often the interval calls two windows that truly differ the same, '
    'and the likelihood ratio for the refractive index, Aitken and Taroni\'s equation 10.13 with a sum of bumps over Lambert and '
    'Evett\'s 2,269 windows, whose width a finger drags, beside Evett\'s two-stage approach and its coincidence probability. Seven '
    'examples, nine help pages, two slips in the sources that its help names, and `GL_VALS` in Home. Checked and toured on the '
    'Virtual Calculator; not yet run on a G1 or a G2.\n\n'
    '**A second candidate, not one of the 36** (round 33, v7zzl, 30 Nov 2026): **ProfileLab** beta ver01', 'section 15')

# ---- section 16
rep('**LRLab beta ver02 on the Virtual Calculator (v7zzm; 30 Nov 2026, 02:10 to 02:26, `verify/round34/vc_record.txt`).**',
    '**The last rows of the Program Catalog** (v7zzn). `vcdrive.run_program` looks for a row by reading the nine rows in sight and, '
    'when the name is not there, pressing Down five times. The list goes from its last row back to its first, so with 45 rows (the '
    'apps, 44 programs and GlassLab) the highlight stood on rows 1, 6, 11 ... 41 and then 1 again, and the last three rows were '
    'never in sight: "row not found: GlassLab_beta_ver01". It presses Down six times when the names in sight and the highlight\'s '
    'row have come round before, which moves every later round on by one row.\n\n'
    '**GlassLab beta ver01 on the Virtual Calculator (v7zzn; 30 Nov 2026, %s to %s, `verify/round35/vc_record.txt`).** The final '
    'file was Checked at %s ("No errors in the program") and collected before anything ran, and toured whole from the Program '
    'Catalog, every stage with no stop, %d captures: every text with a digit of %d of them, %s in all, is the harness\'s for the '
    'same keys, %s found by tesseract and %d read by eye in cut-outs made where the harness drew each text (`vc_look.py`). The '
    'first file\'s whole tour (%d captures, `vc_first_file/`) showed three faults that the harness had drawn too and no check had '
    'looked for: a column of distances in SDs with zeros that were never worked out ("−0.0200"), Lucy\'s sum of bumps in the '
    'bottom tenth of its chart, and help pages with abbreviations that they did not explain (§12, §13). Its verify script: %d '
    'checks, 0 failed; the monkey test: %s runs, %s OK.\n\n'
    '**LRLab beta ver02 on the Virtual Calculator (v7zzm; 30 Nov 2026, 02:10 to 02:26, `verify/round34/vc_record.txt`).**'
    % (TSPAN[0], TSPAN[1], TCHECK, NCAP, NREAD, n(NTXT), n(NTES), NEYE, NCAP1, NCHK, n(NMON), n(NMON)), 'section 16')

io.open(NEW, 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', OLD], check=True)
print('wrote %s; removed %s.  Numbers: verify %d; monkey %d in %d s; labels %d; tour %d captures (first file %d), %d read, %s texts, '
      '%s tesseract, %d eye; case_scan_v3 over %d files: %d CASE in %d files'
      % (NEW, OLD, NCHK, NMON, TMON, NLAB, NCAP, NCAP1, NREAD, n(NTXT), n(NTES), NEYE, NFILES, NCASE, NCASEF))
