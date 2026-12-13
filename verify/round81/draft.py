#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""draft.py NAME... [--write LETTER] -- round 81: the new lines of a program, drafted from word rules and then read.

For every text of the program that says "chance" or "share" it applies the word rules (rules.py: the program's own
phrases first, then the general ones: chance -> probability, share -> proportion), measures the new line against the
room of its place, and, where a line of a paragraph no longer fits, moves the words at its end to the next line of
the same paragraph, and so on until the lines fit again.  A paragraph is a run of calls of one line helper, or of
TEXTOUT_P at one x, whose y goes up by 12 to 14 and whose colour is the same.  A line that rules.py gives whole
(OVERRIDE) is taken as it stands.  Texts that hold a variable, and places whose room this tool cannot read, are not
drafted: rules.py gives their replacements and their measured lines by hand (EXTRA, EXTRAFIT).

It prints every old line beside its new one with the width and the room, and marks what is still open.  With
--write LETTER it writes verify/round81/batch_LETTER.py, a plain table of exact replacements in the shape of
batch_a.py, from the programs named; that table, and not this tool, is what the build reads.

It decides nothing: every line was read, and changed in rules.py where the words were not right, before the table
was written.  The build (make_round81.py) and the check (verify_round81_v1.py) measure and compare everything again.
"""
import io, os, re, sys, glob, pprint
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'tools'))
from fit import width
import rules as RU
WORD = re.compile(r'\bchances?\b|\bshares?\b', re.I)
BASE_RULES = [(r'\bChances\b', 'Probabilities'), (r'\bchances\b', 'probabilities'), (r'\bChance\b', 'Probability'),
              (r'\bchance\b', 'probability'), (r'\bShares\b', 'Proportions'), (r'\bshares\b', 'proportions'),
              (r'\bShare\b', 'Proportion'), (r'\bshare\b', 'proportion')]
SAFE = 2          # a drafted line stays this many pixels inside its room


def helpers(src):
    """the line helpers of a source: name -> (x, font, room, index of the text argument)"""
    out = {}
    for m in re.finditer(r'^([A-Za-z_]\w*)\(([^)]*)\)\s*\nBEGIN\s*\n\s*TEXTOUT_P\((\w+), G\d, (\d+), ([^,]+), (\d), (\w+)(?:, (\d+))?\);\s*\nEND;', src, re.M):
        name, params, sv, x, yexpr, f, cv, w = m.groups()
        ps = [p.strip() for p in params.split(',')]
        if sv in ps:
            out[name] = (int(x), int(f), int(w) if w else 320 - int(x), ps.index(sv))
    # a helper that only calls a line helper with its own text (DesignChooser's vqDl(text, line number, colour))
    for m in re.finditer(r'^([A-Za-z_]\w*)\((\w+), (\w+), (\w+)\)\s*\nBEGIN\s*\n\s*(\w+)\(\2, [^;]*, \4\);\s*\nEND;', src, re.M):
        if m.group(5) in out and m.group(1) not in out:
            out[m.group(1)] = out[m.group(5)]
    return out


def reflow(lines, fixed, font, room):
    """the new texts of a paragraph after moving words down where a line is too wide; fixed[i] says that line i was
    given whole and takes no words from the line before; returns the lines and what could not be placed"""
    out, carry = [], ''
    for t, fx in zip(lines, fixed):
        if carry and fx:
            return out + [t], carry          # the words carried have nowhere to go: the caller reports it
        if carry:
            t = carry + ('  ' if re.search(r'[.?!]$', carry) else ' ') + t
            carry = ''
        if fx or width(t, font) <= room - SAFE:
            out.append(t); continue
        tk = re.split(r'( +)', t); k = len(tk)
        while k > 1 and width(''.join(tk[:k]).rstrip(), font) > room - SAFE:
            k -= 2
        out.append(''.join(tk[:k]).rstrip())
        carry = ''.join(tk[k:]).strip()
    return out, carry


def draft(name, show=True):
    path = sorted(glob.glob(os.path.join(ROOT, 'programs', name + '_beta_ver*.txt')))[-1]
    import make_round81 as B
    if name in B.PROGRAMS:                       # already built: draft from its file on main
        src = B.old_source(B.PROGRAMS[name][0])
    else:
        src = io.open(path, encoding='utf-8').read()
    L = src.split('\n'); H = helpers(src)
    rules = RU.RULES.get(name, []) + BASE_RULES
    protect = RU.PROTECT.get(name, []); over = RU.OVERRIDE.get(name, {})
    extra = RU.EXTRA.get(name, [])
    handled = ' '.join(a for a, b, n in extra)
    say = (lambda *a: print(*a)) if show else (lambda *a: None)

    def sub(t):
        for k, ph in enumerate(protect):
            t = t.replace(ph, '\x00%d\x00' % k)
        for a, b in rules:
            t = re.sub(a, b, t)
        for k, ph in enumerate(protect):
            t = t.replace('\x00%d\x00' % k, ph)
        return t
    calls = {}
    for i, l in enumerate(L):
        if l.lstrip().startswith('//'): continue
        m = re.match(r'\s*(\w+)\((.*)\);\s*$', l)
        if m and m.group(1) in H:
            x, f, room, ti = H[m.group(1)]
            mm = re.match(r'"([^"]*)", ([^,]+), (\w+|#[0-9A-Fa-f]+h)$', m.group(2)) if ti == 0 else None
            if mm:
                y = mm.group(2); calls[i] = (m.group(1), x, f, room, int(y) if y.isdigit() else None, mm.group(3), mm.group(1), True)
            else:
                calls[i] = (m.group(1), x, f, room, None, None, None, False)
            continue
        m = re.match(r'\s*TEXTOUT_P\("([^"]*)", G\d, (\d+), (\d+), (\d), ([^,)]+)(?:, (\d+))?\);\s*$', l)
        if m:
            t, x, y, f, c, w = m.groups()
            calls[i] = ('TEXTOUT_P', int(x), int(f), int(w) if w else 320 - int(x), int(y), c, t, True)
    hits = [i for i, l in enumerate(L) if not l.lstrip().startswith('//')
            and any(WORD.search(t) and not any(ph in t for ph in protect) for t in re.findall(r'"([^"]*)"', l.split(' // ')[0]))]
    done = set(); reps = []; fits = []; open_ = []
    for i in hits:
        if i in done: continue
        c = calls.get(i)
        texts = [t for t in re.findall(r'"([^"]*)"', L[i].split(' // ')[0]) if WORD.search(t)]
        if all(('"%s"' % t) in handled or any(a in L[i] for a, b, n in extra) for t in texts):
            continue                                            # rules.py gives this line by hand
        if not c or not c[7]:
            open_.append(i); continue
        para = [i]; j = i
        while (j + 1) in calls and calls[j + 1][7] and calls[j + 1][0] == c[0] and calls[j + 1][1] == c[1] and calls[j + 1][5] == calls[j][5] \
                and calls[j][4] is not None and calls[j + 1][4] is not None and calls[j + 1][4] - calls[j][4] in (1, 12, 13, 14):
            j += 1; para.append(j)
        olds = [calls[k][6] for k in para]
        new = [over.get(o, sub(o)) for o in olds]
        out, carry = reflow(new, [o in over for o in olds], c[2], c[3])
        while len(out) < len(olds): out.append(olds[len(out)])
        last = max([k for k in range(len(para)) if out[k] != olds[k]] or [0])
        say('--- %s %s, x %d, font %d, room %d, lines %d to %d%s' % (name, c[0], c[1], c[2], c[3], para[0] + 1, para[last] + 1,
            '   CARRY LEFT: "%s"  <<<<<< OPEN' % carry if carry else ''))
        if carry: open_.append(i)
        for k in range(last + 1):
            idx = para[k]; old = olds[k]; done.add(idx)
            if out[k] != old:
                w = width(out[k], c[2])
                say('   %5d  %3d  %s' % (idx + 1, width(old, c[2]), old))
                say('      ->  %3d  %s%s' % (w, out[k], '   OVER  <<<<<<' if w > c[3] else ''))
                if w > c[3]: open_.append(idx)
                n = src.count('"%s"' % old)
                reps.append(('"%s"' % old, '"%s"' % out[k], n))
                fits.append((out[k], c[2], c[3]))
            else:
                say('   %5d  %3d  %s   (stays)' % (idx + 1, width(old, c[2]), old))
        if any(WORD.search(o) and not any(ph in o for ph in protect) for o in out[:last + 1]):
            say('   STILL HAS THE WORD  <<<<<<'); open_.append(i)
    if open_:
        say('=== OPEN in %s (a variable in the text, a place this tool does not read, or a line that does not fit) ===' % name)
        for i in sorted(set(open_)):
            c = calls.get(i)
            say('   %5d  %s%s' % (i + 1, ('[%s x %d room %d] ' % (c[0], c[1], c[3])) if c else '', L[i].strip()[:210]))
    for a, b, n in extra:
        if src.count(a) != n:
            say('   EXTRA: %d matches (wanted %d): %r  <<<<<<' % (src.count(a), n, a[:70])); open_.append(-1)
    return reps + list(extra), fits + list(RU.EXTRAFIT.get(name, [])), sorted(set(open_))


HEAD = '''#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""batch_%s.py -- round 81: %s

The table has the shape of make_round81.PROGRAMS (see batch_a.py):
  name: (old file, new file, where the header's entry goes, [(old, new, count)], what the entry says,
         FIT [(a new line at its widest, font, pixels of room)], BOX [the text of a changed message box])
It was written by verify/round81/draft.py from the word rules and the hand-made lines of verify/round81/rules.py
(python3 verify/round81/draft.py --write %s %s), and it is what the build reads.
"""
'''


def write(letter, names):
    meta = RU.META
    out = [HEAD % (letter, RU.BATCH_TITLE[letter], letter, ' '.join(names)), 'PROGRAMS = {']
    for n in names:
        reps, fits, open_ = draft(n, show=False)
        assert not open_, (n, open_)
        NAME, v1, v2, where, tag, what = meta[n][:6]
        d = meta[n][6] if len(meta[n]) > 6 else None
        label = [('// %s - beta %s%s\n' % (NAME, v1, '  (%s)' % d[0] if d else ''), '// %s - beta %s%s\n' % (NAME, v2, '  (%s)' % d[1] if d else ''), 1)]
        if tag:
            label.append(('TEXTOUT_P("beta %s", G1, 244, 14, 1, %sGRAY, 64);' % (v1, tag), 'TEXTOUT_P("beta %s", G1, 244, 14, 1, %sGRAY, 64);' % (v2, tag), 1))
        out.append('  %r: (%r, %r, %r, [' % (n, '%s_beta_%s' % (n, v1), '%s_beta_%s' % (n, v2), where))
        for r in label + reps:
            out.append('    %r,' % (tuple(r),))
        out.append('  ], %s,' % pprint.pformat(what, width=112).replace('\n', '\n     '))
        out.append('  [')
        for f in fits:
            out.append('    %r,' % (tuple(f),))
        out.append('  ], %r),' % (list(RU.BOX.get(n, [])),))
        out.append('')
    out.append('}')
    for nm in ('CHARS', 'KEEP', 'LINES', 'WRAP', 'RETURNED', 'REFLOW', 'SELFWRAP'):
        d = {k: v for k, v in getattr(RU, nm, {}).items() if k in names}
        out.append('%s = %s' % (nm, pprint.pformat(d, width=118)))
    io.open(os.path.join(HERE, 'batch_%s.py' % letter), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('batch_%s.py written: %d programs' % (letter, len(names)))


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--write' in a:
        k = a.index('--write'); write(a[k + 1], a[k + 2:])
    else:
        for nm in a:
            draft(nm)
