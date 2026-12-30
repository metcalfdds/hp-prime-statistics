#!/usr/bin/env python3
"""make_zips.py FOLDER [--kit PATH] -- round 150 (30 Dec 2026): the zips of checked files beside the pack.

1. math-theory-claude/MathLabs_hpprgm.zip (the twelve Math Labs: eleven new files, and CollatzLab's, which has no such list, as the zip held it)
   and cipherlab/CipherLab_hpprgm.zip (the five parts, all new).
2. A new <Name>_beta_verNN_checked.zip for each showcase program, game, RetroRPN, and the candidate DisparityLab that has a new version, with a
   note on how to load it.  SpatterLab and TrussLab keep their versions and their zips.
   The zip of the older version beside it is removed, because the repository no longer has that program as text.

Each file is the one that the Virtual Calculator wrote back after Check, before anything was run.  FOLDER holds them, each as <Name>.hpprgm.
Before anything is written, each is read with hp-prime-kit: its source is the repository's text, character for character, and it carries the
calculator's compiled block.  Rounds 130 and 134 wrote the zips the same way: deflated, sorted by name, permissions 600, dated the minute of the Check."""
import glob, hashlib, os, re, sys, time, zipfile
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); os.chdir(ROOT); argv = sys.argv[1:]
KIT = os.environ.get('HPKIT', '/tmp/kit/hp-prime-kit-HEAD')
if '--kit' in argv: i = argv.index('--kit'); KIT = argv[i + 1]; del argv[i:i + 2]
if len(argv) != 1: sys.exit(__doc__)
DIR = argv[0]; sys.path.insert(0, KIT)
from hpkit import program as K
NOTE = '''%(title)s
======================================================================

%(name)s.hpprgm is the file that the HP Prime Virtual Calculator 2.4.2 wrote back after Check
("No errors in the program"), collected before anything was run.  It runs with no Check.

If an older version of %(plain)s is on the calculator, take it off first, because the versions share the names of their
routines: Shift, 1 opens the Program Catalog; move the highlight to the older version with the arrow keys, tap More, then Delete.

On the Virtual Calculator: close the calculator, copy %(name)s.hpprgm into
    Documents\\HP Prime\\Calculators\\Prime
and start the calculator again.  Shift, 1 opens the Program Catalog; move the highlight to %(name)s with the up and
down arrow keys, then tap Run.  Do not tap the program's name, because a tap opens the program's text instead of
running the program; if that happens, press Esc, then tap Run.

On a real HP Prime: send the file with the HP Connectivity Kit (drag it onto the calculator's Programs).

What this version changed:
    %(notes)s in https://github.com/metcalfdds/hp-prime-statistics

It was tested on a PC.  On the Virtual Calculator this version was Checked and its first screens were looked at
(30 December 2026).  It has NOT run on a G1 or a G2 yet.
Teaching aid only.  Not validated for clinical, forensic, or legal use.
Free for educational and personal use.  (C) 2026 Roger D. Metcalf.  Written with AI assistance (%(ai)s).
'''


def entry(name, when):
    i = zipfile.ZipInfo(name, when); i.compress_type = zipfile.ZIP_DEFLATED; i.external_attr = 0o600 << 16; i.create_system = 3; return i


def checked(n, src):
    p = os.path.join(DIR, n + '.hpprgm'); t = time.localtime(os.path.getmtime(p)); d = open(p, 'rb').read(); text, _, start, _ = K.read(d)
    same = K.normalize_source(text).rstrip() == K.normalize_source(open(src, encoding='utf-8').read()).rstrip(); block = bool(K.has_compiled_block(d, start))
    print('%-28s %9s bytes  the repository\'s text: %s  compiled block: %s  sha256 %s' % (n, format(len(d), ','), same, block, hashlib.sha256(d).hexdigest()))
    if not (same and block): sys.exit('STOP: %s is not its text with a compiled block' % n)
    return d, (t.tm_year, t.tm_mon, t.tm_mday, t.tm_hour, t.tm_min, t.tm_sec & ~1)


def write(path, items):
    with zipfile.ZipFile(path, 'w') as z:
        for n, d, w in items: z.writestr(entry(n, w), d)
    b = zipfile.ZipFile(path); assert b.namelist() == [n for n, _, _ in items] and all(b.read(n) == d for n, d, _ in items); print('wrote', path, len(items), 'files')


LABS = {f: sorted(os.path.basename(p)[:-4] for p in glob.glob(f + '/*_Claude.txt')) for f in ('math-theory-claude', 'cipherlab')}
EXTRAS = sorted(p for f in ('extras/showcase', 'extras/games', 'extras/retro', 'candidates') for p in glob.glob(f + '/*.txt') if re.fullmatch(r'\w+_beta_ver\d\d\.txt', os.path.basename(p)) and re.sub(r'_beta_ver.*', '', os.path.basename(p)) not in ('SpatterLab', 'TrussLab'))
if (len(LABS['math-theory-claude']), len(LABS['cipherlab']), len(EXTRAS)) != (12, 5, 9): sys.exit('STOP: expected 12 Math Labs, 5 parts, and 9 others: %r %d' % ({k: len(v) for k, v in LABS.items()}, len(EXTRAS)))
KEEP = 'CollatzLab_Claude'; KZ = zipfile.ZipFile('math-theory-claude/MathLabs_hpprgm.zip'); KI = KZ.getinfo(KEEP + '.hpprgm'); KD = KZ.read(KI)
if not os.path.exists(os.path.join(DIR, KEEP + '.hpprgm')): open(os.path.join(DIR, KEEP + '.hpprgm'), 'wb').write(KD); os.utime(os.path.join(DIR, KEEP + '.hpprgm'), (time.mktime(KI.date_time + (0, 0, -1)),) * 2)
got = {n: checked(n, '%s/%s.txt' % (f, n)) for f in LABS for n in LABS[f]}; ext = {p: checked(os.path.basename(p)[:-4], p) for p in EXTRAS}
write('math-theory-claude/MathLabs_hpprgm.zip', [(n + '.hpprgm',) + got[n] for n in LABS['math-theory-claude']])
write('cipherlab/CipherLab_hpprgm.zip', [(n + '.hpprgm',) + got[n] for n in LABS['cipherlab']])
WHAT = {'extras/showcase': 'a showcase program for the programmers\' section of Statisticles', 'extras/games': 'a bonus game ("Just for fun") beside Statisticles',
        'extras/retro': 'an old-time RPN calculator for the HP Prime, just for fun', 'candidates': 'a candidate for the Statisticles, Volume III'}
for p in EXTRAS:
    name = os.path.basename(p)[:-4]; plain, ver = re.fullmatch(r'(\w+?)_beta_ver(\d\d)', name).groups(); f = os.path.dirname(p)
    notes = '%s/%s_CHANGES.md' % (f if f in ('extras/games', 'extras/retro') else 'docs/changes', name)
    if not os.path.exists(notes): sys.exit('STOP: no change note ' + notes)
    note = NOTE % dict(title='%s beta ver%s -- %s' % (plain, ver, WHAT[f]), name=name, plain=plain, notes=notes, ai='Google Gemini, Anthropic Claude' if plain == 'DisparityLab' else 'Anthropic Claude')
    d, w = ext[p]; out = p[:-4] + '_checked.zip'; write(out, [('READ_ME_FIRST.txt', note.encode('utf-8'), w), (name + '.hpprgm', d, w)])
    for q in glob.glob('%s/%s_beta_ver*_checked.zip' % (f, plain)):
        if os.path.normpath(q) != os.path.normpath(out): os.remove(q); print('   removed', os.path.basename(q))
