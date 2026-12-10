
# ================================================================ W. the words and the names of beta ver11
print('=== W. the words and the names of beta ver11')
sys.path.insert(0, os.path.join(HERE, 'round79'))
import make_financelab_ver11 as MK11  # noqa: E402
_v10 = MK11.ver10_text()
_built11, _nrep11, _done11 = MK11.build(_v10)
check('R4 make_financelab_ver11.py\'s %d replacements, each matching once, and its new names for %d locals of %d routines turn beta '
      'ver10 (919072e) into this file, character for character' % (_nrep11, len(_done11), len(MK11.RENAME)),
      _built11 == SRC and _nrep11 == 8 and len(_done11) == 127 and len(MK11.RENAME) == 16, (len(_built11), len(SRC), _nrep11, len(_done11)))

# ---- W1: the refusal of a BASIS below SALV names the model, not every asset ----
hw = fresh()
shown_w1 = []
for s_, b_ in ((500, 100), (999999999.99, 100), (500, 0)):
    setg(hw, 'fyDpB', 999999999.99); setg(hw, 'fyDpS', float(s_))
    n_ = len(hw.msgboxes)
    hw.answer([float(b_)])
    hw.execute('fyDpType(1)')
    shown_w1.append(hw.msgboxes[-1].text if len(hw.msgboxes) > n_ else '')
want_w1 = ['BASIS must be at least SALV (500.00) in this depreciation model, so nothing was changed.',
           'BASIS must be at least SALV (999,999,999.99) in this depreciation model, so nothing was changed.']
check('W1 a BASIS below SALV is refused "in this depreciation model" (%s), in %s lines of the box at the widest SALV; no sentence of the '
      'program says that an asset is not worth more at the end than it cost' % (shown_w1[0], max(len(mb_lines(b_)) for b_ in shown_w1[:2])),
      shown_w1[:2] == want_w1 and all(len(mb_lines(b_)) <= 5 for b_ in shown_w1) and 'not worth more' not in SRC
      and 'BASIS must be from 0.01 to 999,999,999.99' in shown_w1[2], shown_w1)

# ---- W2, W3: the help pages, as they are drawn ----
hw = fresh()
hw.press('Enter'); hw.press('Enter')
hw.execute('fyDpHelp()')
dh = [sorted(((t.y, t.text) for t in p.texts), key=lambda v: v[0]) for p in pages(hw, 'fyPgEnd')]
hw = fresh()
hw.press('Enter'); hw.press('Enter')
hw.execute('fyFcHelp()')
fh = [sorted(((t.y, t.text) for t in p.texts), key=lambda v: v[0]) for p in pages(hw, 'fyPgEnd')]


def _body_ys(pg): return [y for y, t in pg if 30 <= y < 220]


check('W2 Depreciation help 1/2 says why SALV is from 0 to BASIS in this model, under the three lines that say what depreciation spreads, '
      'and the three methods stand 26 pixels lower than before, the last line at y = %d (the footer is at 220)' % max(_body_ys(dh[0])),
      (69, 'In this model SALV must be from 0 to BASIS, because the model') in dh[0]
      and (82, 'does not describe an asset whose value increases.') in dh[0]
      and (100, 'SL, straight line: the same amount each year.') in dh[0] and max(_body_ys(dh[0])) == 188 and len(dh) == 2, dh[:1])
want_f2 = [(43, 'LOG: y = B + M ln x (x above 0).  As x grows, y rises if M is'),
           (56, 'above 0 and falls if M is below 0, more and more slowly.'),
           (69, 'EXP: y = B e^(M x) (y above 0).  Each step of 1 in x multiplies y'),
           (82, 'by e^M, so y grows if M is above 0 and shrinks if M is below 0.'),
           (95, 'If M is 0, LOG and EXP give a level line, where y stays the same.'),
           (108, 'PWR: y = B x^M (x and y above 0).')]
check('W3 Forecasting help 2/2 says that LOG rises when M is above 0 and falls when M is below 0, more and more slowly, that EXP multiplies '
      'y by e^M for each step of 1 in x, growing or shrinking with the sign of M, and that both are level when M is 0; nothing says "rising '
      'fast" or "the same per cent" any more; the credit line moved to page 1 (its last line at y = %d) and page 2 ends at y = %d'
      % (max(_body_ys(fh[0])), max(_body_ys(fh[1]))),
      len(fh) == 2 and all(w in fh[1] for w in want_f2) and 'rising fast' not in SRC and 'same per cent' not in SRC
      and (188, 'Checked against the examples of the 17BII and 19BII') in fh[0] and (201, 'manuals, the 12c guide and the HP 10bII+ guide.') in fh[0]
      and not any('Checked against' in t for y, t in fh[1]) and max(_body_ys(fh[0])) == 201 and max(_body_ys(fh[1])) == 196, fh)

# ---- W4: what the new words say is what the program's own fits and curves do ----
hw = fresh()
w4 = {}
for tag, ys in (('falls', [100, 80, 70, 64, 60]), ('rises', [10, 30, 41, 47, 52]), ('level', [5, 5, 5, 5, 5])):
    setg(hw, 'fyFcX', [1.0, 2.0, 3.0, 4.0, 5.0]); setg(hw, 'fyFcY', [float(v) for v in ys])
    for md, nm in ((2, 'LOG'), (3, 'EXP')):
        ft = list(hw.execute('fyFcFit(%d)' % md))
        hw.globals_['zzF'] = ft
        cv = [float(list(hw.execute('fyFcCv(%d, zzF, %r)' % (md, x)))[1]) for x in (1.0, 2.0, 3.0, 4.0, 5.0, 6.0)]
        w4[(tag, nm)] = (float(ft[0]), cv)
ok4 = True
for tag in ('falls', 'rises'):
    m_, cv = w4[(tag, 'LOG')]
    d_ = [b - a for a, b in zip(cv, cv[1:])]
    ok4 = ok4 and (m_ < 0 if tag == 'falls' else m_ > 0) and all((d < 0 if tag == 'falls' else d > 0) for d in d_) \
        and all(abs(b) < abs(a) for a, b in zip(d_, d_[1:]))
    m_, cv = w4[(tag, 'EXP')]
    ok4 = ok4 and (m_ < 0 if tag == 'falls' else m_ > 0) and all(abs(b / a - float(mp.e ** m_)) < 1e-9 for a, b in zip(cv, cv[1:]))
ok4 = ok4 and all(w4[('level', nm)][0] == 0 and max(w4[('level', nm)][1]) - min(w4[('level', nm)][1]) < 1e-9 for nm in ('LOG', 'EXP'))
check('W4 the words are the fits\' own: with y falling, the program fits LOG with M = %.4f and EXP with M = %.4f, and its curves fall from '
      'x = 1 to 6, LOG\'s drops get smaller at each step, and each step of 1 in x multiplies EXP\'s y by e^M; with y rising both M are above '
      '0 and both curves rise; with y the same at every x both M are 0 and both curves are level'
      % (w4[('falls', 'LOG')][0], w4[('falls', 'EXP')][0]), ok4, w4)

# ---- W5: the new names, and that nothing but the names changed in the 16 routines ----
fleet_w = [p_ for p_ in sorted(glob.glob('programs/*.txt')) + sorted(glob.glob('candidates/*.txt')) + sorted(glob.glob('extras/*/*_beta_ver*.txt'))
           if 'FinanceLab' not in p_]


def _names_w(p_):
    """a program's routines, the variables of its file and what it EXPORTs, in lower case"""
    out = set()
    for l_ in io.open(p_, encoding='utf-8', errors='ignore').read().split('\n'):
        c_ = re.sub(r'"[^"\n]*"', '""', l_.split('//')[0])
        m_ = re.match(r'^(EXPORT\s+)?([A-Za-z][A-Za-z0-9_]*)\(', c_)
        if m_: out.add(m_.group(2).lower())
        if re.match(r'^LOCAL ', c_): out |= set(v.strip().lower() for v in c_[6:].rstrip().rstrip(';').split(','))
        m_ = re.match(r'^EXPORT\s+([A-Za-z_][A-Za-z0-9_]*)\s*;', c_)
        if m_: out.add(m_.group(1).lower())
    return out


_others = {}
for p_ in fleet_w:
    for n_ in _names_w(p_): _others.setdefault(n_, os.path.basename(p_))
_mylocs = set()
for l_ in SRC.split('\n'):
    c_ = l_.split('//')[0]
    if re.match(r'^\s+LOCAL ', c_): _mylocs |= set(v.strip() for v in c_.strip()[6:].rstrip().rstrip(';').split(','))
    m_ = re.match(r'^[A-Za-z][A-Za-z0-9_]*\(([^)]*)\)\s*$', c_)
    if m_: _mylocs |= set(v.strip() for v in m_.group(1).split(',') if v.strip())
_hit = sorted((v, _others[v.lower()]) for v in _mylocs if v.lower() in _others)
_same = []
for head, old, new in MK11.RENAME:
    nm_ = head.split('(')[0]
    b10 = re.search(r'\n' + nm_ + r'\(.*?\nEND;', _v10, re.S).group(0)
    b11 = re.search(r'\n' + nm_ + r'\(.*?\nEND;', SRC, re.S).group(0)
    back = re.sub(r'\b' + new + r'([A-Z][A-Za-z0-9]*)\b', lambda m_: old + m_.group(1), b11)
    if back != b10 or re.search(r'\b' + old + r'[A-Z]', b11): _same.append(nm_)
check('W5 the %d local variables and parameters of FinanceLab: none is spelled, ignoring case, like a routine, a variable of the file or an '
      'EXPORT of any of the other %d programs of programs/, candidates/ and the extras (beta ver10 had 22, IDLab\'s idNm among them); and '
      'in each of the 16 routines whose locals have a new prefix, the routine with the old prefix put back is beta ver10\'s, character for '
      'character' % (len(_mylocs), len(fleet_w)), not _hit and not _same and len(fleet_w) >= 70, (_hit[:8], _same))

