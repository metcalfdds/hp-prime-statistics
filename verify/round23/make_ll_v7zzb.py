#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_ll_v7zzb.py -- round 23 (28 Nov 2026, evening): Lessons Learned v7zzb from v7zza, by exact replacements (each old
text must stand exactly once, or the build stops).  What it adds: the "What changed in v7zzb" block at the top; in section
14 the label in rule 7 and three new rules (39 to 41); in section 15 the new set's line and, in each of the 31 rows, the
label with the version that it was; in section 16 what the Virtual Calculator showed of names with a label, of New, and
the driver's new folder.  Then it removes v7zza (git keeps it).

Run from the repository's root:   python3 verify/round23/make_ll_v7zzb.py
"""
import io, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_round23 as R  # noqa: E402     (BASE, SCREEN, old_files, written)

OLD, NEW = 'docs/lessons-learned_v7zza.md', 'docs/lessons-learned_v7zzb.md'
s = subprocess.run(['git', 'show', R.BASE + ':' + OLD], cwd=R.ROOT, capture_output=True).stdout.decode('utf-8')
assert s, OLD


def rep(a, b, what):
    global s
    c = s.count(a)
    if c != 1: sys.exit('BUILD STOPPED: %s: %d matches (wanted 1)' % (what, c))
    s = s.replace(a, b)


rep('*Roger Metcalf & Claude · v7zza · 28 November 2026, a worked step that checks on a calculator, and a tie that ROUND rounds away from zero (v7zz ',
    '*Roger Metcalf & Claude · v7zzb · 28 November 2026, evening, one kind of label on every program, and what a version in the name costs (v7zza '
    '28 November 2026, a worked step that checks on a calculator, and a tie that ROUND rounds away from zero; v7zz ', 'the title line')

block = """**What changed in v7zzb** (28 Nov 2026, evening; round 23, `verify/round23/README.md`):

- **One kind of label on every program: `<Name>_beta_verNN`** (§14 rule 7, §15). Roger, 28 Nov 2026: "we need to now label our programs as '_beta' with a version number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they've got, but in the text make a note that the programs' names in the book don't include the _beta or ver number". Until this round the fleet carried labels of three kinds (beta 1k, beta 15o, v2.7p), and the name in the Program Catalog carried none. All 31 programs and the bonus are `_beta_ver01` now: in the name of the source file, in the header, in the line of an opening or help page that shows a version (nine programs have one), in the file's name in the starter pack, in the name the cable sends and in the name the Program Catalog shows. A program's next change makes it `_beta_ver02`. The book, and the pages' own lists, keep the plain names.
- **A name with an underscore and digits in it is a name the Prime takes** (§16; Virtual Calculator 2.4.2, 28 Nov 2026). `Norm3_beta_ver01.hpprgm`, copied into the calculator's folder, was listed under its whole name and Checked, and Run opened the form for mu, sd and x₀ with which Norm3 starts. All 32 were then Checked there, each with "No errors in the program", and the nine that show a version on a screen were each run from the Program Catalog with no Check first, eight to their opening page and EpiStats to its main menu (`verify/round23/vc_record.txt`). The editor's title drops the start of a long name (`ntralLimit_beta_ver01:Main(PPL)`). The Application Library shows the app's name on two lines under its icon, `CentralLimit_` and `beta_ver01`, and the labeled app opened on the base app's Numeric view until its program had been Checked. No labeled name has been on a G1 or a G2 yet, by the cable or by the Kit.
- **With the version in the name, a new version no longer replaces the old one by itself** (§14 rule 39). A pack or a Loader used to write `AnovaLab.hpprgm` over `AnovaLab.hpprgm`. Now the new file has another name and the old one stays: the Program Catalog lists both (seen with `Norm3` beside `Norm3_beta_ver01`; Check had nothing to say about it), and two copies of one program have every routine's name in common, in the one pool that all the programs of a calculator share (§5). So whatever puts a program on a calculator takes the older copy away. The Prime Loader v2u moves it into the backup (the Virtual Calculator), sends a delete for it (the cable) or tells the student how (the Kit, and unpacking by hand), and the starter pack's instructions begin with moving the older copies out. What a program does while its older copy is still on the calculator was not tried.
- **What that costs on the cable** (§16). A Sample of c programs now begins with (60 − c) deletes where it began with (30 − c): each program that is not in the Sample goes under its name of today and under its older name, and each program sent loses its older copy. At 0.3 s a delete (nothing shorter has been tried on a calculator) that is about 9 s more for every Sample, and each later label adds one more name for each program.
- **Two names that end alike read alike** (§14 rule 40). The Virtual Calculator's driver found a program's row by taking the first row whose text was 0.8 like the name. With the label, any two names share their last 11 characters: asked for `BiNorm3D_beta_ver01`, it opened the editor of `Norm3_beta_ver01`, whose row scored 0.85 and stood higher. The Check tour read the editor's title and stopped, so nothing wrong was Checked. `tools/vc_cloud_v2` compares a name without its label with every name in the calculator's folder and takes the best by a margin.
- **What New gives a student, and one name it refuses** (§16; Virtual Calculator, 28 Nov 2026, while the book's first program, HelloDice, was typed in as a student would type it). New, a name, and OK twice open `EXPORT NAME()`, `BEGIN`, an empty line and `END;`, with no pragma line, so a program a student writes needs that line typed in (`templates/HelloDice_v1.txt` has it). The name `A` was refused ("Error: Invalid input"). A value that a program returns shows in a box with OK, and `WAIT(-1)` held the picture until a key was pressed.
- **A page names a program as the Program Catalog shows it wherever it sends a student there** (round 22's rule for a button, applied to a name). The Prime Loader v2u's steps and the Data Loader v9's step 4 give the labeled name, and the Prime Loader's build stops when the Data Loader names another version of DataLoad than `programs/` holds.

"""
rep('**What changed in v7zza** (28 Nov 2026; round 21, `verify/round21/README.md`):', block + '**What changed in v7zza** (28 Nov 2026; round 21, `verify/round21/README.md`):',
    'the new block')

# ---- section 14 ----
rep('   - When unsure of the next number, add a letter: beta14 → beta14a.\n',
    '   - When unsure of the next number, add a letter: beta14 → beta14a.\n'
    '   - **A program\'s version is the label at the end of its name, `<Name>_beta_verNN`** (v7zzb, 28 Nov 2026; Roger: "we need to now label our programs as \'_beta\' with a version number so we can start keeping up with them"). '
    'The next change makes it the next number: in the file\'s name, in the header\'s title line, in a new first entry of the "what changed" block, and in any line of a page that shows a version. '
    'The label is also the program\'s name on the calculator (`tools/make_starter_pack_v7.py`, `prime-loader/build_loader_v2u.py`). Documents and tools keep their numbers and letters.\n',
    'rule 7')
rules = ('\n39. **With the version in a program\'s name, whatever loads the program takes the older copy away** (v7zzb). A new file no longer writes over the old one, the Program Catalog lists both, '
         'and two copies of one program have every routine\'s name in common, in the one pool of §5. The catalog of the Prime Loader gives each program the names an older copy may have '
         '(`older`: the plain name, and each earlier label): the page moves those into the backup on the Virtual Calculator, sends a delete for each by the cable, and says how to take one out '
         'by hand where it cannot. A new way of loading programs does the same, and its test seeds an older copy and looks for it afterwards (`prime-loader/tests/test_loader_v2u.js`, part 5b and the cable\'s).\n'
         '\n40. **Compare names without what they have in common, against every name there is, and keep one check that reads no screen** (v7zzb). A match "0.8 like the name" is a match with every name that shares the label; '
         'the first such row was the wrong one (`Norm3_beta_ver01` for `BiNorm3D_beta_ver01`). `tools/vc_cloud_v2/vcdrive.py` takes the label off, compares whole names with every name in the calculator\'s folder, '
         'and takes the best only when it leads by 0.055 (TTestLab and TTestLabG, read right, stand 0.059 apart). The pack\'s builder stops at a program whose file carries no compiled block, whatever a screen was read to say.\n'
         '\n41. **A bound in a test says what it is made of** (v7zzb). The Loader\'s test gave a pulled cable 12 s to be reported, which was the 26 deletes of that Sample, 0.3 s apart, and 4 s; with 56 deletes the same page '
         'took 17.9 s and the check failed with nothing wrong. The bound is now written as its parts, (60 − c) × 300 ms + 4,200 ms.\n')
rep('`except Exception: pass` hid a `NameError` in the round\'s own verify script, and the help pages were then drawn before any program had set its symbols.\n',
    '`except Exception: pass` hid a `NameError` in the round\'s own verify script, and the help pages were then drawn before any program had set its symbols.\n' + rules, 'rules 39 to 41')

# ---- section 15 ----
rep('**One current set, 28 November 2026** (round 21: TTestLab beta 1n and TTestLabG beta 1k; round 20, 27 November: DataLoad beta 1i). Before that, ',
    '**One current set, 28 November 2026, evening** (round 23: all 31 and the bonus under one kind of label, `_beta_ver01`, each the version before under a new name; the table gives the version that each one was). '
    'Before that, **one current set, 28 November 2026** (round 21: TTestLab beta 1n and TTestLabG beta 1k; round 20, 27 November: DataLoad beta 1i). Before that, ', 'the set line')
LABELS = {'ErrorRate': '**ErrorRate Lab**', 'CentralLimit': '**CentralLimit** (app)', 'ExhibitLab': '**ExhibitLab** (was SeizureLab)'}
stale = []
for path, folder, name, tag in R.old_files():
    if name == 'Sudoku':
        continue
    lab = LABELS.get(name, '**%s**' % name)
    m = re.findall(r'^\| %s \| ([^|]+) \| ' % re.escape(lab), s, re.M)
    if len(m) != 1: sys.exit('BUILD STOPPED: the row of %s: %d matches' % (name, len(m)))
    was = R.written(tag)
    if m[0].strip() != was:
        stale.append('%s (the table said %s, the file was %s)' % (name, m[0].strip(), was))
    n = len(R.SCREEN.get(name, []))
    what = ('no line of its code changed' if n == 0 else
            'only the line that shows the version on its opening page changed' if n == 1 else
            'only the two lines that show the version, the title of its main menu and the first line of its first help page, changed')
    s = re.sub(r'^\| %s \| [^|]+ \| ' % re.escape(lab),
               lambda _m: '| %s | beta ver01 (was %s) | **28 Nov, evening (round 23):** the same program under its new label, `%s_beta_ver01`; %s. Virtual Calculator: Check clean under that name. ' % (lab, was, name, what),
               s, count=1, flags=re.M)

# PowerViz's row had not been given its round-19 entry (v2.5v): put in here, from docs/changes/PowerViz_v2.5v_CHANGES.md
rep('`PowerViz_beta_ver01`; no line of its code changed. Virtual Calculator: Check clean under that name. **22 Nov (round 18):**',
    '`PowerViz_beta_ver01`; no line of its code changed. Virtual Calculator: Check clean under that name. **23 Nov (round 19), v2.5v:** the unit of the trigonometry is measured '
    '(`pv_AngU`, 1.5707963267949/ASIN(1)) and no longer read from HAngle, so Cohen\'s h is right while an app with an Angle Measure of its own is the current one (§3). **22 Nov (round 18):**', 'PowerViz, round 19')

# ---- section 16 ----
rep('- **Replace a program by opening it in the Kit, never by adding a second copy.** Two copies share one pool of routine names (§5).',
    '- **Replace a program by opening it in the Kit, never by adding a second copy.** Two copies share one pool of routine names (§5). '
    'With the label, a new version IS a second copy until the older one is taken off: the Prime Loader takes it off, and a file put on by hand needs it taken off by hand (v7zzb; §14 rule 39).', 'the second copy')
rep('(§16; `tools/vc_cloud_v1/`). A restart of the workspace had remo', '(§16; `tools/vc_cloud_v1/`, which is `tools/vc_cloud_v2/` since v7zzb). A restart of the workspace had remo', 'the driver, history')
rep('** (v7zm; v7zw): `tools/vc_cloud_v1/` holds the recipe, the patch (ten stri', '** (v7zm; v7zw; v7zzb): `tools/vc_cloud_v2/` (v2 tells two labeled names apart: §14 rule 40) holds the recipe, the patch (ten stri', 'the driver')
rep('- **The result box after Run** (v7zw): five lines of about 26 characters (§7).',
    '- **The result box after Run** (v7zw): five lines of about 26 characters (§7).\n'
    '- **A name with a label** (v7zzb, 28 Nov 2026). A labeled name (`AgreeLab_beta_ver01`) is listed in the Program Catalog under its whole name, and Check and Run take it (all 32 were Checked, and nine were run from the catalog to their first page); the editor\'s title drops the start of a long name; '
    'the Application Library writes an app\'s name on two lines (`CentralLimit_`, `beta_ver01`); the labeled app opens on the base app\'s Numeric view until its program has been Checked, and then on its own opening screen. '
    'A plain `Norm3` beside `Norm3_beta_ver01` is listed too, and Check complains of neither: take the older one out before anything is run (§14 rule 39).\n'
    '- **A new program of a student\'s own** (v7zzb): New, the name, OK twice; the editor opens with `EXPORT NAME()`, `BEGIN`, an empty line and `END;` and no pragma line. The name `A` was refused ("Error: Invalid input"). '
    'A returned value shows in a box with OK, and `WAIT(-1)` holds the picture until a key is pressed (HelloDice, the book\'s Appendix F).\n'
    '- **The cable takes off (60 − c) names before a Sample of c programs** (v7zzb), 0.3 s apart: about 17 s for a Sample of four, where it was 8 s.',
    'section 16')

io.open(os.path.join(R.ROOT, NEW), 'w', encoding='utf-8', newline='').write(s)
subprocess.run(['git', 'rm', '-q', '--cached', OLD], cwd=R.ROOT, capture_output=True)
if os.path.exists(os.path.join(R.ROOT, OLD)):
    os.remove(os.path.join(R.ROOT, OLD))
print('%s written (%d words); %s removed' % (NEW, len(s.split()), OLD))
print('rows of the table whose version was behind its file: %s' % ('; '.join(stale) if stale else 'none'))
