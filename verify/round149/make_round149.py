#!/usr/bin/env python3
"""make_round149.py -- (29 Dec 2026, round 149) takes the exact number of our programs out of the pages that a reader
sees, by exact replacements, each counted.  Run it once, from the repository, on main after pull request #194.

Roger, 29 December 2026, 10:41 PM: "there's several places on the website and book and PPTX and all over where we cite
the number of our programs and that seems to be pretty fluid--maybe we need to rethink quoting the exact number", and
10:46 PM: "Yes publish and take the exact number out".
"""
import io, os, subprocess, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def rd(f):
    return io.open(f, encoding='utf-8', newline='').read()

def wr(f, s):
    io.open(f, 'w', encoding='utf-8', newline='').write(s)

def rep(f, *pairs):
    s = rd(f)
    for a, b in pairs:
        if s.count(a) != 1:
            sys.exit('%s: %d of %r' % (f, s.count(a), a[:80]))
        s = s.replace(a, b)
    wr(f, s)
    print('%-46s %d' % (f, len(pairs)))

def mv(a, b):
    subprocess.check_call(['git', 'mv', a, b])

# ---- the tools that write four of the pages, each under its next number
mv('tools/make_site_pages_v2.py', 'tools/make_site_pages_v3.py')
s = rd('tools/make_site_pages_v3.py').replace('make_site_pages_v2', 'make_site_pages_v3')
wr('tools/make_site_pages_v3.py', s)
rep('tools/make_site_pages_v3.py',
    ('v2 (29 Dec 2026, round 145): both pages', 'v3 (29 Dec 2026, round 149): neither page says how many programs there are, because the number changes.\nv2 (29 Dec 2026, round 145): both pages'),
    ("are not among the book's %d statistics programs;", "are not among the book's statistics programs;"),
    ("''' % (n, len(CAT['programs']), REPO, LD, LD))      # round 139: the count is read, not typed", "''' % (n, REPO, LD, LD))"),
    ("b.append('  <h1>The %d programs</h1>\\n' % len(P))", "b.append('  <h1>The Statistics Programs</h1>\\n')"),
    ("'The %d programs: HP Prime Statistics' % len(P))", "'The Statistics Programs: HP Prime Statistics')"))

mv('tools/make_starter_pack_v10.py', 'tools/make_starter_pack_v11.py')
wr('tools/make_starter_pack_v11.py', rd('tools/make_starter_pack_v11.py').replace('Built by `tools/make_starter_pack_v10.py`', 'Built by `tools/make_starter_pack_v11.py`'))
rep('tools/make_starter_pack_v11.py',
    ('"""make_starter_pack_v10.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n',
     '"""make_starter_pack_v11.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\nv11 (29 Dec 2026, round 149): NO NUMBER.  The instructions and the page no longer say how many programs there are,\nbecause the number changes (Roger: "Yes publish and take the exact number out").  Nothing else is different.\n'),
    ("'All %d programs in one zip, ready for", "'All of our programs in one zip, ready for"),
    ('% (len(table), zname, RAW, zname)', '% (zname, RAW, zname)'),
    ("bonus_lines(hd, c, bon, len(table))", 'bonus_lines(hd, c, bon)'),
    ('def bonus_lines(hd, c, bon, count):\n    """v5: what the bonus folder is; v8: count is the number of programs, which v7 typed as 31."""',
     'def bonus_lines(hd, c, bon):\n    """v5: what the bonus folder is; v11: without the number of programs."""'),
    ('a bonus that is not one of the %d %s: %s.', 'a bonus that is not one of the %s: %s.'),
    ("for t in bon), count,\n", "for t in bon),\n"))

mv('tools/beta_bundle_start_here_v1.html', 'tools/beta_bundle_start_here_v2.html')
rep('tools/beta_bundle_start_here_v2.html',
    ('allow access. All @@P@@ <i>Statisticles</i> go on at once.', 'allow access. All of our <i>Statisticles</i> go on at once.'),
    ('does this for you for the @@P@@ <i>Statisticles</i>, the', 'does this for you for our <i>Statisticles</i>, the'),
    ('<td>The @@P@@ <i>Statisticles</i>, ready to run</td>', '<td>Our <i>Statisticles</i>, ready to run</td>'),
    ('the arithmetic of all @@P@@ <i>Statisticles</i> against', 'the arithmetic of all of our <i>Statisticles</i> against'))
mv('tools/make_beta_bundle_v1.py', 'tools/make_beta_bundle_v2.py')
s = rd('tools/make_beta_bundle_v2.py').replace('make_beta_bundle_v1', 'make_beta_bundle_v2').replace('beta_bundle_start_here_v1', 'beta_bundle_start_here_v2')
wr('tools/make_beta_bundle_v2.py', s)
rep('tools/make_beta_bundle_v2.py',
    ("'DATE': date, 'P': str(info['main']), ", "'DATE': date, "),
    ('| The %(main)d *Statisticles*, ready to run |', '| Our *Statisticles*, ready to run |'))

# ---- the pages that are written by hand
rep('README.md',
    ('**71 teaching programs for the HP Prime** (called', '**Dozens of teaching programs for the HP Prime** (called'),
    ('| The 71 programs, as plain text (PPL source) |', '| The programs, as plain text (PPL source) |'),
    ('| All 71 as ready-to-run calculator files, in one zip |', '| All of them as ready-to-run calculator files, in one zip |'),
    ('waits before it joins the 71 (now', 'waits before it joins the others (now'),
    ('written by `tools/make_site_pages_v2.py`', 'written by `tools/make_site_pages_v3.py`'))
rep('START_HERE.md',
    ('This repository holds **71 teaching programs** for the HP Prime', 'This repository holds **dozens of teaching programs** for the HP Prime'),
    ('puts all 71 on HP\'s free Virtual Calculator', 'puts all of them on HP\'s free Virtual Calculator'))
rep('index.html', ('The 71 statistics programs, volume by volume', 'The statistics programs, volume by volume'))
rep('extras/README.md', ('are not among the seventy-one *Statisticles* the book teaches with', 'are not among the *Statisticles* that the book teaches with'))
rep('extras/games/README.md', ('they are **not among the seventy-one *Statisticles***', 'they are **not among the *Statisticles***'))
rep('extras/showcase/README.md', ('apart from the 71 programs in `programs/`', 'apart from the programs in `programs/`'))
rep('extras/sudoku/README.md', ('and not one of the 31 *Statisticles*', 'and not one of the *Statisticles*'))
rep('prime-loader/README.md',
    ('**All 71 programs**; there is nothing to choose', '**All of the programs**; there is nothing to choose'),
    ('The programs ticked in a list of all 71.', 'The programs ticked in a list of all of them.'),
    ('About 4.9 MB, all 71 programs inside, checked,', 'About 4.9 MB, all of the programs inside, checked,'))
rep('starter-pack/README.md',
    ('Built by `tools/make_starter_pack_v10.py`', 'Built by `tools/make_starter_pack_v10.py`, and two sentences changed by `verify/round149/make_round149.py` as v11 writes them,'),
    ('All 71 programs in one zip, ready for', 'All of our programs in one zip, ready for'),
    ('`python3 tools/make_starter_pack_v10.py v60 ', '`python3 tools/make_starter_pack_v11.py v60 '),
    ('a bonus that is not one of the 71 *Statisticles*:', 'a bonus that is not one of the *Statisticles*:'))

# ---- two words of the short rules that round 148 left behind
rep('docs/ppl-rules-for-any-assistant.md',
    ('and a example program of about 150 lines', 'and an example program of about 150 lines'),
    ('its example is version 3.', 'its example is version 4 since 29 December 2026.'))

# ---- the working notes and the list of tools
rep('CLAUDE.md',
    ('Seventy-one teaching programs for the HP Prime calculator in PPL', 'Dozens of teaching programs (71 on 29 December 2026) for the HP Prime calculator in PPL'),
    ('(`extras/sudoku/`) is not one of the 71 *Statisticles*.', '(`extras/sudoku/`) is not one of the *Statisticles*.'),
    ('- **Clear instructions** (since 29 Dec 2026, round 148):',
     '- **No exact number of our programs** (since 29 Dec 2026, round 149): `python3 verify/round149/count_words.py` reads the pages that a reader opens for "71 programs" and the like; it must find none (Conventions, below).\n- **Clear instructions** (since 29 Dec 2026, round 148):'),
    ('- **An instruction on a screen is a whole sentence',
     '- **No page says exactly how many programs we have** (29 December 2026, round 149; Roger: "that seems to be pretty fluid—maybe we need to rethink quoting the exact number", and "Yes publish and take the exact number out"). On that day the website said 71, the draft of Volume V 65, the draft of Volume I 64, and a talk 31. Where the size matters, write "dozens of programs"; everywhere else, "all of our *Statisticles*" or "our *Statisticles*". An exact number stays in a dated record of what was true that day (a round\'s README, a change note, a list of tests) and where a page counts for itself when it is built and shows the list beside the number (the Prime Loader\'s "Population", the volumes in the Beta Bundle\'s directions). This holds for the website, the books, the slides and the pages of this repository.\n- **An instruction on a screen is a whole sentence'),
    ('build without `--checked` (`python3 tools/make_starter_pack_v10.py v59 --kit $HPKIT`)', 'build without `--checked` (`python3 tools/make_starter_pack_v11.py v60 --kit $HPKIT`)'),
    ('`python3 tools/make_beta_bundle_v1.py N "D Month YYYY"`', '`python3 tools/make_beta_bundle_v2.py N "D Month YYYY"`'),
    ('(its text is `tools/beta_bundle_start_here_v1.html`)', '(its text is `tools/beta_bundle_start_here_v2.html`)'),
    ('and 4 (round 148) holds pack v59, the Loader v4e and the Data Loader v17.', '4 (round 148) holds pack v59, the Loader v4e and the Data Loader v17, and 5 (round 149) holds the same files, with directions that no longer say how many programs there are.'))
rep('tools/README.md',
    ('| `make_starter_pack_v10.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v10 of the tool,',
     '| `make_starter_pack_v11.py` + `CentralLimit_app_base_v1.hpapp` | **The starter pack** (v11 of the tool, 29 December 2026, for round 149: v10\'s, whose two texts no longer say how many programs there are; the pack v59 was built by v10; v10 of the tool,'),
    ('| `make_beta_bundle_v1.py`, `beta_bundle_start_here_v1.html` | **The Beta Bundle** (29 December 2026, round 147)',
     '| `make_beta_bundle_v2.py`, `beta_bundle_start_here_v2.html` | **The Beta Bundle** (29 December 2026, round 147; v2 the same day, round 149, whose directions do not say how many programs there are)'))

# ---- three places that named a tool's old number
rep('index.html', ('tools/make_site_pages_v2.py writes', 'tools/make_site_pages_v3.py writes'))
rep('tools/make_starter_pack_v11.py', ("'`python3 tools/make_starter_pack_v10.py %s --kit", "'`python3 tools/make_starter_pack_v11.py %s --kit"))
rep('tools/beta_bundle_start_here_v2.html', ('Written by tools/make_beta_bundle_v1.py from tools/beta_bundle_start_here_v1.html.', 'Written by tools/make_beta_bundle_v2.py from tools/beta_bundle_start_here_v2.html.'))
