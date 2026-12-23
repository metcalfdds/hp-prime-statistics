# -*- coding: utf-8 -*-
"""finance.py -- round 133: FinanceLab.  ChatGPT gave 40 blocks of text for it: the first activity, one line of the
opening page, one message of the amortization page, the small top line of each of the ten working pages, and the body
of 27 Help paragraphs.  build.py calls build(S, B).

A Help paragraph that became shorter leaves rows free: the lines below it on that page move up by as many rows, so the
page keeps its look.  A top line that named the HP calculator a page is adapted from is carried to the last Help page
of that activity where Help did not already say it (ChatGPT asked for that)."""
import re
import fr

STEP = 13                    # FinanceLab's own step between two lines of font 1
LAST = 209                   # the lowest row a Help page uses (its footer stands at 220)

# the old top line of a working page -> the last Help page of that activity, when the credit stood nowhere else
CREDIT = {
    2158: ('Bonds help 3/3', 'Adapted from the HP 12C and the HP 17BII and 19BII BOND menu.'),
    2921: ('Cash flows help 3/3', 'Adapted from the HP 17BII and 19BII CFLO menu and NPV plot.'),
    3979: ('Interest rates help 2/2', 'Adapted from the HP 17BII and 19BII ICNV menu.'),
    4585: ('Depreciation help 2/2', 'Adapted from the HP 12C and the HP 17BII and 19BII DEPRC menu.'),
    5309: ('Forecasting help 2/2', 'Adapted from the HP 17BII and 19BII curve fit (FRCST menu).'),
    5901: ('Order size help 2/2', 'Adapted from the HP 19BII Solver: economic order quantity.'),
    6335: ('Break-even help 2/2', 'Adapted from the HP 10bII+ break-even keys.'),
}
# said already in Help (Classic 12C: help 6/6; Amortization: help 2/2), or no HP credit at all (linear programming)
NO_CREDIT = {785: 'FinanceLab help 6/6', 3643: 'Amortization help 2/2', 7120: None}

def ln(S, B, k):
    "a line fyLn(text, y, color): its indent, the text as written, y and the color"
    i0, fn, a = B.stmt(S.L[k]); assert fn == 'fyLn', S.L[k]
    return i0, ','.join(a[:-2]).strip(), int(a[-2]), a[-1].strip()

def set_y(S, B, k, y):
    i0, t, y0, c = ln(S, B, k); S.L[k] = '%sfyLn(%s, %d, %s);' % (i0, t, y, c)

def page_of(S, k):
    "the lines of the Help page that holds line k: from its fyPage to its fyPgEnd"
    a = k
    while 'fyPage(' not in S.L[a]: a -= 1
    b = k
    while 'fyPgEnd(' not in S.L[b]: b += 1
    return a, b

def page_named(S, title):
    k = [i for i, l in enumerate(S.L) if l.lstrip().startswith('fyPage("' + title)]; assert len(k) == 1, title
    return page_of(S, k[0])

def rows(S, B, a, b):
    return [(k,) + ln(S, B, k) for k in range(a + 1, b) if S.L[k].lstrip().startswith('fyLn(')]

def wrap2(text, width):
    "lines of font 1 no wider than width; the two spaces after a full stop are kept"
    out = []; cur = ''
    for w in re.findall(r'\S+ *', text):
        if cur and fr.tw((cur + w).rstrip(), 1) > width: out.append(cur.rstrip()); cur = w
        else: cur += w
    if cur.strip(): out.append(cur.rstrip())
    return out

def plain(t):
    assert re.fullmatch(r'"[^"]*"', t), t
    return t[1:-1]

def credit(S, B, title, text):
    a, b = page_named(S, title); R = rows(S, B, a, b); gray = [r for r in R if r[4] == 'fyGRAY']; i0 = R[0][1]
    new = lambda y: '%sfyLn(%s, %d, fyGRAY);' % (i0, fr.lit(text), y)
    if fr.tw(text, 1) > 296:
        # too wide for one line: it becomes the first sentence of the gray lines that say where the formulas come from
        k = gray[0][0]; assert [r[0] for r in gray] == list(range(k, k + len(gray))) and gray[-1][0] == R[-1][0], title
        para = wrap2(text + '  ' + ' '.join(plain(r[2]) for r in gray), 296); body = [r for r in R if r[4] != 'fyGRAY']; y = gray[0][3]; st = STEP
        if title.startswith('Bonds'):
            # a full page: its 12 lines of text go one step apart, and the three gray lines a little closer, as on Classic 12C's last page
            assert len(body) == 12 and len(para) == 3, para
            for i, r in enumerate(body): set_y(S, B, r[0], 30 + STEP * i)
            y = 185; st = 12
        assert y + st * (len(para) - 1) <= LAST, (title, para)
        for r in reversed(gray): S.cut(r[0])
        S.ins(k, ['%sfyLn(%s, %d, fyGRAY);' % (i0, fr.lit(l), y + st * i) for i, l in enumerate(para)])
    elif title.startswith('Order size'):
        # its two gray lines are a note, so the credit goes below them
        assert len(gray) == 2 and gray[1][0] == R[-1][0]
        set_y(S, B, gray[0][0], 183); set_y(S, B, gray[1][0], 196); S.ins(gray[1][0] + 1, [new(LAST)])
    elif gray:
        # above the gray lines that say where the formulas come from
        k = gray[0][0]; assert [r[0] for r in gray] == list(range(k, k + len(gray))) and gray[-1][0] == R[-1][0], title
        before = [r for r in R if r[0] < k][-1][3]; y = gray[0][3] - STEP
        if y - before >= 16: S.ins(k, [new(y)])
        else:
            for r in gray: set_y(S, B, r[0], r[3] + STEP)
            S.ins(k, [new(gray[0][3])])
    else:
        y = R[-1][3] + (18 if R[-1][3] + 18 <= LAST - 8 else STEP); S.ins(R[-1][0] + 1, [new(y)])
    return title

# three rules that can change an answer, which the paragraphs they stood in no longer state in general (verify/standard/tests/
# test_FinanceLab.py asks Help for them): each is kept as a gray line under the new paragraph, in the words it had
RULES = [('FinanceLab help 5/6', ['When two rates balance, i keeps the lower one.']),
         ('Order size help 1/2', ['In this model SALES / EOQ orders come in a year, and the', 'stock is half an order on the average.']),
         ('Break-even help 1/2', ['The break-even point is FIXED / (PRICE - COST) units.'])]
def keep_rules(S, B):
    for title, lines in RULES:
        a, b = page_named(S, title); R = rows(S, B, a, b); last = R[-1]; i0 = last[1]
        y = last[3] + (STEP if last[4] == 'fyGRAY' else 18); assert y + STEP * (len(lines) - 1) <= LAST and all(fr.tw(l, 1) <= 296 for l in lines), title
        S.ins(last[0] + 1, ['%sfyLn(%s, %d, fyGRAY);' % (i0, fr.lit(l), y + STEP * i) for i, l in enumerate(lines)])
    return [x[0] for x in RULES]

def build(S, B):
    got = []; blocks = S.e['blocks']; tops = []; helps = []; credits = []
    for blk in blocks:
        kind = blk['kind']; new = blk['text']; m = re.search(r'lines? (\d+)(?:–(\d+))?', blk['meta'])
        if kind == 'Opening explanation': continue
        a = int(m[1]); b = int(m[2] or m[1])
        if kind.startswith('Program welcome'):
            k = S.at(a); i0, fn, x = B.stmt(S.L[k]); x = [z.strip() for z in x]; assert fn == 'TEXTOUT_P' and len(new) == 1
            assert fr.tw(new[0], int(x[4])) <= int(x[6]), new; x[0] = fr.lit(new[0]); S.L[k] = '%s%s(%s);' % (i0, fn, ', '.join(x)); got.append((a, new[0]))
        elif kind.startswith('Amortization, missing'):
            k = S.at(a); old = '{fyNm(fyLit) + " is ? on the Classic 12C page: not worked out yet.", "Tap Solve there first, or choose an example (Ent)."}'
            assert old in S.L[k] and len(new) == 2 and new[0].count('{register}') == 1, new
            p, q = new[0].split('{register}')
            assert max(fr.tw(new[0].replace('{register}', 'PMT'), 1), fr.tw(new[1], 1)) <= 300          # the box of the page draws them 300 wide
            S.L[k] = S.L[k].replace(old, '{%s + fyNm(fyLit) + %s, %s}' % (fr.lit(p), fr.lit(q), fr.lit(new[1]))); got.append((a, new[0]))
        elif kind == 'Working screen':
            k = S.at(a); i0, fn, x = B.stmt(S.L[k]); x = [z.strip() for z in x]
            assert fn == 'TEXTOUT_P' and x[2:5] == ['1', '1', '1'] and len(new) == 1 and fr.tw(new[0], 1) <= 316, (a, new)
            tops.append((a, x[0].strip('"'), new[0])); x[0] = fr.lit(new[0]); S.L[k] = '%s%s(%s);' % (i0, fn, ', '.join(x)); got.append((a, new[0]))
        else:
            # a paragraph of a Help page: the new lines start on the old first row, one step apart, in its color
            ka = S.at(a); kb = S.at(b); assert kb - ka == b - a
            old = [ln(S, B, k) for k in range(ka, kb + 1)]; i0, t0, y0, c0 = old[0]; pa, pb = page_of(S, ka)
            assert kind in S.L[pa], (kind, S.L[pa]); assert len(new) <= len(old) and all(fr.tw(t, 1) <= 296 for t in new), kind
            d = old[-1][2] - (y0 + STEP * (len(new) - 1)); assert d >= 0
            for k in range(kb + 1, pb):
                if S.L[k].lstrip().startswith('fyLn('): set_y(S, B, k, ln(S, B, k)[2] - d)
            for k in range(kb, ka - 1, -1): S.cut(k)
            S.ins(ka, ['%sfyLn(%s, %d, %s);' % (i0, fr.lit(t), y0 + STEP * i, c0) for i, t in enumerate(new)])
            helps.append((kind, a, b, len(new), d)); got += [(a, t) for t in new]
    assert len(tops) == 10 and len(helps) == 27, (len(tops), len(helps))
    rules = keep_rules(S, B)
    for a, oldt, newt in tops:
        if a in CREDIT:
            title, text = CREDIT[a]; assert text.rstrip('.') == oldt, (text, oldt); credits.append(credit(S, B, title, text))
        else:
            assert a in NO_CREDIT; t = NO_CREDIT[a]
            if t:        # Help says it already: the words that name the calculators stand on that page
                pa, pb = page_named(S, t); body = ' '.join(S.L[pa:pb]); assert 'Adapted from' in body, t
    # every Help page: rows in order, a step of 11 or more, nothing below the last row, nothing wider than the page
    n = 0
    for pa in [i for i, l in enumerate(S.L) if l.lstrip().startswith('fyPage("')]:
        a, b = page_of(S, pa); R = rows(S, B, a, b); ys = [r[3] for r in R]; n += 1
        assert all(q - p >= 11 for p, q in zip(ys, ys[1:])) and ys[0] >= 30 and ys[-1] <= LAST, (S.L[pa].strip()[:50], ys)
    # the first activity: a page of its own after the opening page, which is full
    pages = [('fyFrOpen', 'FinanceLab: try this first', S.e['opening'], 'Any key or tap = start', 'the page after the opening page: a first activity')]
    block = B.house_block(S, 'fy', ['  ntK := fyWaitAny();'], True, '', pages)
    a, b, par, pre = S.rt('FinanceLab'); k = S.one(r'^\s*fyWelcome\(\);\s*$', a, b)
    S.ins(k + 1, ['%sfyFrOpen();   %s' % (B.ind(S.L[k]), fr.MARK)])
    B.place_block(S, block, ['FinanceLab'], ['fyWaitAny'])
    S.did = ['finance']
    S.e['more'] = ['a new page after the opening page gives a first activity (the opening page itself is full)',
                   'the small top line of each of the ten working pages now says what to try there',
                   '27 paragraphs of the Help pages, one line of the opening page and the amortization page\'s message for a register that still shows ? have ChatGPT\'s new wording',
                   'where a Help paragraph became shorter, the lines below it on that page moved up',
                   'the top lines that named the HP calculators a page is adapted from moved to the last Help page of that activity (%s), '
                   'where Help did not say it already' % ', '.join(c.split(' help')[0] for c in credits)]
    return dict(lines=got, pages=[(p[0], p[1], fr.wrap(p[2], 2, 292), p[3]) for p in pages], helps=helps, credits=credits, rules=rules, help_pages=n)
