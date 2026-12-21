#!/usr/bin/env python3
"""verify/round98/make_firstdigit.py -- round 98 (20 Dec 2026): FirstDigitLab_Claude 1.01 from BenfordLab_Claude 1.0.

A NEW NAME FOR A MATH LAB.  Volume III has a Statisticle called BenfordLab (fraud in money amounts), and the Math Labs
had BenfordLab_Claude (leading digits of powers, Fibonacci numbers, factorials and your own data): two different
programs whose names a student could mix up.  Roger, 20 Dec 2026, 18:05, answering the volume lists: "rename one".
The Math Lab is the one renamed, because the book and the website use the Volume III program's name.

What changes, and nothing else:
  - the program's name, BenfordLab_Claude -> FirstDigitLab_Claude, everywhere it stands (15 places in the program:
    its header, the line on running it, the titles of the screens, the line on references, and EXPORT);
  - the menu's title, "BenfordLab: Benford's Law" -> "FirstDigitLab: Benford's Law";
  - the five Home variables it leaves, BL_N, BL_Counts, BL_Chi2, BL_P and BL_MAD -> FDG_N, FDG_Counts, FDG_Chi2,
    FDG_P and FDG_MAD.  The Prime Loader never takes a Math Lab off a calculator, so a student who loaded the old lab
    would keep it beside the new one, and two programs may not export the same name.  FD_ is taken (FD_VALS), FDG_ is
    used by no program of the repository.  The routines inside keep their BL prefix: they are local to the program;
  - the version line, and a note on the rename.
The notes and the web page get the same names.  The old three files are taken out of math-theory-claude/ by git.

Run from the repository's root:  python3 verify/round98/make_firstdigit.py [--check]
--check only compares what it would write with the files that are there.
"""
import io, os, re, subprocess, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DIR = 'math-theory-claude'
OLD, NEW = 'BenfordLab_Claude', 'FirstDigitLab_Claude'


def old_text(suffix):
    rel = '%s/%s%s' % (DIR, OLD, suffix)
    p = os.path.join(ROOT, rel)
    if os.path.exists(p):
        return io.open(p, encoding='utf-8', newline='').read()
    for c in subprocess.run(['git', 'log', '--format=%H', '--', rel], cwd=ROOT, capture_output=True, text=True).stdout.split():
        r = subprocess.run(['git', 'show', '%s:%s' % (c, rel)], cwd=ROOT, capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode('utf-8')
    sys.exit('STOP: %s is neither in %s/ nor in git' % (rel, DIR))


PROGRAM_NOTE = (
    '// Version 1.01, 20 Dec 2026, Roger D. Metcalf and Claude: renamed from BenfordLab_Claude\n'
    '//   (version 1.0, 18 Dec 2026), so that it is not mixed up with BenfordLab, the Statisticle of\n'
    '//   Volume III.  Its Home variables are FDG_N, FDG_Counts, FDG_Chi2, FDG_P and FDG_MAD (they were\n'
    '//   BL_...).  Nothing else changed.\n'
)
# Each file gets two tables, applied to text with \n line ends: RENAMES first (old, new, how many times old must
# stand), then the BL_ -> FDG_ names, then NOTES (the rename's own note, which names the old names on purpose).
PROGRAM = (
    [(OLD, NEW, 15), ('"BenfordLab: Benford\'s Law"', '"FirstDigitLab: Benford\'s Law"', 1)],
    [('// Version 1.0, 18 Dec 2026, Roger D. Metcalf and Claude\n', PROGRAM_NOTE, 1)],
)
NOTES = (
    [(OLD, NEW, 4)],
    [('FirstDigitLab_Claude notes (version 1.0, December 18, 2026)\n',
      'FirstDigitLab_Claude notes (version 1.01, December 20, 2026)\n'
      'Renamed from BenfordLab_Claude (version 1.0, December 18, 2026), so that it is\n'
      'not mixed up with BenfordLab, the Statisticle of Volume III. Its Home variables\n'
      'are now FDG_N, FDG_Counts, FDG_Chi2, FDG_P and FDG_MAD (they were BL_...).\n'
      'Nothing else changed.\n', 1)],
)
WEB = ([(OLD, NEW, 6)], [])
BL_COUNT = {'.txt': 16, '_notes.txt': 5, '_web.html': 0}


def replace_all(s, table, suffix):
    for old, new, n in table:
        k = s.count(old)
        if k != n:
            sys.exit('STOP: %r stands %d times in %s%s, not %d' % (old[:60], k, OLD, suffix, n))
        s = s.replace(old, new)
    return s


def apply(src, tables, suffix):
    renames, notes = tables
    crlf = '\r\n' in src
    s = replace_all(src.replace('\r\n', '\n'), renames, suffix)
    k = len(re.findall(r'\bBL_', s))
    if k != BL_COUNT[suffix]:
        sys.exit('STOP: BL_ stands %d times in %s%s, not %d' % (k, OLD, suffix, BL_COUNT[suffix]))
    s = re.sub(r'\bBL_', 'FDG_', s)
    if OLD in s or re.search(r'\bBL_', s):
        sys.exit('STOP: an old name is left in %s%s' % (NEW, suffix))
    s = replace_all(s, notes, suffix)
    return s.replace('\n', '\r\n') if crlf else s


if __name__ == '__main__':
    check = '--check' in sys.argv
    bad = 0
    for suffix, table in (('.txt', PROGRAM), ('_notes.txt', NOTES), ('_web.html', WEB)):
        out = apply(old_text(suffix), table, suffix)
        p = os.path.join(ROOT, DIR, NEW + suffix)
        if check:
            same = os.path.exists(p) and io.open(p, encoding='utf-8', newline='').read() == out
            print('%s %s%s' % ('SAME' if same else 'DIFFERS', NEW, suffix))
            bad += 0 if same else 1
        else:
            with io.open(p, 'w', encoding='utf-8', newline='') as f:
                f.write(out)
            print('wrote %s/%s%s (%d characters)' % (DIR, NEW, suffix, len(out)))
    sys.exit(1 if bad else 0)
