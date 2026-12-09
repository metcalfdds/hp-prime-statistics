#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_docs_r79.py -- round 79 (9 Dec 2026): FinanceLab beta ver11, starter pack v37 and the Prime Loader v3d in the
READMEs, the test status and CLAUDE.md, and the counts of the round's checks in the change note, by exact, counted
replacements; every file is written at the end, so a failed replacement writes nothing.

    python3 verify/round79/make_docs_r79.py
"""
import io, os, re, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.chdir(ROOT)
WRITES = {}


def rd(p): return WRITES[p] if p in WRITES else io.open(p, encoding='utf-8', newline='').read()
def wr(p, s): WRITES[p] = s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n: sys.exit('make_docs_r79: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:100]))
    return s.replace(a, b)


# ---- the counts, read from the round's records ----
vout = rd('verify/verify_FinanceLab_beta_ver11_output.txt').strip().split('\n')[-1]
m = re.match(r'(\d+) checks, 0 failed', vout)
if not m: sys.exit('make_docs_r79: the verify script did not end with 0 failed: %r' % vout)
NV = int(m.group(1))
mk = rd('verify/round79/monkey_FinanceLab_beta_ver11.txt')
if 'OK       1000' not in mk: sys.exit('make_docs_r79: the monkey test did not end 1,000 OK')
lt = rd('prime-loader/tests/test_loader_v3d_output.txt')
NP, NF = len(re.findall(r'^PASS', lt, re.M)), len(re.findall(r'^FAIL', lt, re.M))
if NF or NP < 150: sys.exit('make_docs_r79: the Loader\'s test: %d PASS, %d FAIL' % (NP, NF))
cc = rd('verify/round79/current_check_output.txt')
if '0 failed' not in cc.strip().split('\n')[-1]: sys.exit('make_docs_r79: current_check did not end 0 failed')
SUMMARY = ('two places of its help set right after ChatGPT\'s review of the book\'s business section (a BASIS below SALV is refused '
           '"in this depreciation model", and Forecasting help 2/2 says how LOG and EXP go when M is below 0 or 0), and new names '
           'for the local variables of 16 routines')

# ---- the change note: the counts ----
p = 'docs/changes/FinanceLab_beta_ver11_CHANGES.md'
s = rd(p)
s = rep(s, '@@VERIFY@@', '%d checks, 0 failed, the checked file included' % NV, p + ' verify')
s = rep(s, '@@MONKEY@@', '1,000 runs of 120 random events each, 1,000 OK', p + ' monkey')
wr(p, s)

# ---- the front README: the pack's link, and FinanceLab's row ----
p = 'README.md'
s = rd(p)
s = rep(s, 'starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip', 'starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip', p + ' pack link')
s = rep(s, '**FinanceLab** (beta ver10, 8 December 2026: every plot opens',
        '**FinanceLab** (beta ver11, 9 December 2026: ' + SUMMARY + ', [round 79](verify/round79/README.md); beta ver10, 8 December '
        '2026: every plot opens', p + ' FinanceLab row')
wr(p, s)

# ---- the test status ----
p = 'docs/test-status.md'
s = rd(p)
s = rep(s, '- **9 December 2026, afternoon: round 76.',
        '- **9 December 2026, evening: round 79. FinanceLab beta ver11, starter pack v37 and the Prime Loader v3d '
        '(`verify/round79/README.md`).** ChatGPT\'s review of the book\'s business section found two places where FinanceLab\'s words say '
        'more than is true: a BASIS below SALV was refused "because an asset is not worth more at the end than it cost", and Forecasting '
        'help 2/2 said that LOG and EXP always rise. The refusal now names "this depreciation model", Depreciation help 1/2 says why SALV '
        'is from 0 to BASIS, and Forecasting help 2/2 says how LOG and EXP go when M is below 0 or 0. The local variables of 16 routines '
        'have new names, because 22 of them were spelled like a routine or a variable of another program\'s file (IDLab\'s idNm among '
        'them, which round 72 found). Nothing that a page works out changed. Verify script %d checks, 0 failed; monkey test 1,000 OK; '
        'Checked and toured on the Virtual Calculator; every file of pack v37 but FinanceLab\'s and the instructions is v36\'s; the '
        'Loader\'s test %d PASS, 0 FAIL; `tools/current_check_v1.py` 0 failed. Not yet on a G1 or a G2.\n'
        '- **9 December 2026, afternoon: round 76.' % (NV, NP), p)
wr(p, s)

# ---- verify/README.md ----
p = 'verify/README.md'
s = rd(p)
s = rep(s, '**LorenzLab, the sixth showcase program** (9 December 2026, round 78;',
        '**FinanceLab beta ver11** (9 December 2026, evening, round 79; `verify/round79/`, whose README is the round\'s account): '
        '`verify_FinanceLab_beta_ver11.py` and its saved output, %d checks, 0 failures, written from beta ver10\'s script by '
        '`round79/make_verify_ver11.py`, with a part W for what beta ver11 changed (the build read back, the refusal of a BASIS below '
        'SALV, the two help pages as they are drawn, the new words against the program\'s own fits, and the new names of the locals of '
        '16 routines, each routine beta ver10\'s with the old prefix put back). The monkey test: 1,000 runs, 1,000 OK. The Check and '
        'the tour are `round79/vc_record_r79.txt`, with 20 captures in `round79/vc_financelab_ver11/`. Starter pack v37 '
        '(`round79/pack_compare.py`: every file but FinanceLab\'s and the instructions is v36\'s) and the Prime Loader v3d (its test, '
        '%d PASS, 0 FAIL).\n\n'
        '**LorenzLab, the sixth showcase program** (9 December 2026, round 78;' % (NV, NP), p)
wr(p, s)

# ---- prime-loader/README.md ----
p = 'prime-loader/README.md'
s = rd(p)
s = rep(s, '### What v3c changes (9 December 2026, afternoon): how to run a program',
        '### What v3d changes (9 December 2026, evening): FinanceLab beta ver11\n\n'
        'v3d is v3c\'s page built from starter pack v37, whose FinanceLab is beta ver11 (round 79: two places of its help set right, '
        'and new names for the local variables of 16 routines; `docs/changes/FinanceLab_beta_ver11_CHANGES.md`). Every other file of '
        'the pack is v36\'s, byte for byte. FinanceLab gains one older name, `FinanceLab_beta_ver10`, which the cable takes off a '
        'calculator and the route for the Virtual Calculator moves into the backup, so the programs that travel by cable can stand '
        'on a calculator under 159 names, where they were 158. They are 6,476,427 characters, which would be 205,692 reports of a G1 '
        'and 12,698 of a G2. The test, `tests/test_loader_v3d.js`, is v3c\'s with the page\'s new name and those counts: %d PASS, 0 '
        'FAIL.\n\n'
        '### What v3c changes (9 December 2026, afternoon): how to run a program' % NP, p + ' v3d section')
s = rep(s, '| `PrimeLoader_v3c.html` |', '| `PrimeLoader_v3d.html` |', p + ' table page')
s = rep(s, '| `loader_template_v3c.html` |', '| `loader_template_v3d.html` |', p + ' table template')
s = rep(s, '| `build_loader_v3c.py` | `python3 build_loader_v3c.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip',
        '| `build_loader_v3d.py` | `python3 build_loader_v3d.py ../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip', p + ' table build')
s = rep(s, '| `tests/test_loader_v3c.js` | The Chromium test: `node tests/test_loader_v3c.js PrimeLoader_v3c.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v36.zip`',
        '| `tests/test_loader_v3d.js` | The Chromium test: `node tests/test_loader_v3d.js PrimeLoader_v3d.html ../starter-pack/HP_Prime_Statistics_Starter_Pack_v37.zip`',
        p + ' table test')
wr(p, s)

# ---- CLAUDE.md ----
p = 'CLAUDE.md'
s = rd(p)
s = rep(s, 'so `candidates/` waits for the next one. Say',
        'so `candidates/` waits for the next one. Round 79 (9 Dec 2026, evening) made FinanceLab beta ver11, with ' + SUMMARY +
        ', 22 of which were spelled like a routine or a file-level variable of another program, with starter pack v37 and the Prime '
        'Loader v3d. Say', p + ' FinanceLab')
s = rep(s, 'and Lessons Learned v7zzzn with rules 145 to 147) is the newest, round 77\'s',
        'and Lessons Learned v7zzzn with rules 145 to 147) the one before it, round 77\'s', p + ' round 78 no longer newest')
s = rep(s, 'its records and a README; round 78\'s (9 Dec 2026, afternoon: LorenzLab beta ver01,',
        'its records and a README; round 79\'s (9 Dec 2026, evening: FinanceLab beta ver11, built from beta ver10 by '
        '`verify/round79/make_financelab_ver11.py`, 8 exact replacements for ChatGPT\'s two wording proposals and new names for the '
        'locals of 16 routines, with `verify/verify_FinanceLab_beta_ver11.py` written by `verify/round79/make_verify_ver11.py` with a '
        'part W, a Check and a tour on the Virtual Calculator, starter pack v37 and the Prime Loader v3d by `verify/round79/make_v3d.py`) '
        'is the newest, round 78\'s (9 Dec 2026, afternoon: LorenzLab beta ver01,', p + ' round list')
s = rep(s, '(`python3 tools/make_starter_pack_v9.py v37 --kit $HPKIT`)', '(`python3 tools/make_starter_pack_v9.py v38 --kit $HPKIT`)', p + ' pack command')
s = rep(s, '- **The Prime Loader** (`prime-loader/`, v3c since 9 Dec 2026, afternoon, which is v3b\'s page built from starter pack v36,',
        '- **The Prime Loader** (`prime-loader/`, v3d since 9 Dec 2026, evening, which is v3c\'s page built from starter pack v37, whose '
        'FinanceLab is beta ver11 (round 79); v3c, of 9 Dec 2026, afternoon, was v3b\'s page built from starter pack v36,', p + ' Loader')
s = rep(s, '(`BONUS` in `prime-loader/build_loader_v3c.py`)', '(`BONUS` in `prime-loader/build_loader_v3d.py`)', p + ' bonus build')
s = rep(s, '(`build_loader_v3c.py`:', '(`build_loader_v3d.py`:', p + ' groups build')
s = rep(s, '(`tests/test_loader_v3c.js`,', '(`tests/test_loader_v3d.js`,', p + ' Loader test')
s = rep(s, '`PrimeLoader_v3c.html`,', '`PrimeLoader_v3d.html`,', p + ' one file')
s = rep(s, '(158 less the programs sent since v3a,', '(159 less the programs sent since v3d, when FinanceLab gained a tenth older name, '
        '158 less them since v3a,', p + ' deletes')
wr(p, s)

for _p, _s in WRITES.items():
    io.open(_p, 'w', encoding='utf-8', newline='').write(_s)
print('make_docs_r79: wrote %d documents (verify %d checks; the Loader\'s test %d PASS)' % (len(WRITES), NV, NP))
