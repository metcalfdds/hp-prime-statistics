#!/usr/bin/env python3
"""make_driver_r23.py -- Round 23 (28 Nov 2026): tools/vc_cloud_v2 from tools/vc_cloud_v1, by exact replacements.

WHY.  With the label, any two of the book's programs are alike in the last 11 characters of their names.  The driver of
the Virtual Calculator found a program's row in the Program Catalog by reading the rows and taking the FIRST one whose
text was 0.8 like the name (a window as long as the name, slid along the text).  On 28 Nov 2026, in the Check pass of
this round, the row "Norm3_beta_ver01" scored 0.85 against the name BiNorm3D_beta_ver01 and stood above the right row
(which scored 0.94), so the editor of Norm3_beta_ver01 was opened; check_all.py read the editor's title, saw that it did
not name BiNorm3D, and stopped, so nothing wrong was Checked.  The same arithmetic says that the title check alone
would not have stopped every such mistake: "AnovaLab_beta_ver01" is 0.79 like "AgreeLab_beta_ver01", above its 0.75.

WHAT v2 DOES.  A name on the screen is read in two parts, the name and its label, and is compared, whole against whole
and without the label, with EVERY name in the calculator's own folder; a row or a title shows a program only when that
program's name is the best of them all by 0.055 or more, and 0.8 or more.  (TTestLab and TTestLabG, the two names
that are most alike, stand 0.059 apart when both are read right, and a row of TTestLabG misread in one character stands
0.05 from TTestLab: such a row is taken for neither.)  The highlight goes to the best row, not to the first one.  The editor's title drops the start of a long name, so there only as many of a name's last characters as
the title shows are compared.  A row that is out of sight is reached five rows at a time (the list shows nine).

The pack's builder is the check that does not read a screen: with --checked it stops at any program whose file
carries no compiled block (tools/make_starter_pack_v7.py).

Called by make_tools_r23.py:   python3 verify/round23/make_tools_r23.py driver
"""
import os, subprocess

OLD, NEW = 'tools/vc_cloud_v1', 'tools/vc_cloud_v2'

NAMES_CODE = r'''
# ---------------------------------------------------------------- names with a label (Round 23, 28 Nov 2026)
import glob
MARGIN = 0.055          # TTestLab and TTestLabG, read right, stand 0.059 apart; one letter of TTestLabG misread, 0.05


def known():
    """the names of the programs and the apps in the calculator's own folder, which the Program Catalog lists"""
    out = set()
    pat = os.path.join(os.environ.get('VC', '/tmp/vc'), 'prefix', 'drive_c', 'users', '*', 'Documents', 'HP Prime',
                       'Calculators', 'Prime', '*')
    for f in glob.glob(pat):
        stem, ext = os.path.splitext(os.path.basename(f))
        if ext.lower() in ('.hpprgm', '.hpappdir'):
            out.add(stem)
    return sorted(out)


def name_parts(s):
    """a name as a screen shows it, as (name, label): letters and digits only, in small letters, with the label
    _beta_verNN taken off.  The label is its two digits (o, i and l are read as 0, 1 and 1), '' when the name has none,
    and '?' when "beta_ver" is there and its digits cannot be read.  What stands after the label is dropped, and so
    are the editor's ":Main(PPL)" and the catalog's "(App)"."""
    if 'Main' in s:
        s = s.rsplit('Main', 1)[0]
    s = re.sub(r'\(App\)\s*$', '', s.strip())
    t = norm(s).lower()
    m = re.search(r'betaver([0-9oil]{2})', t)
    if m:
        return t[:m.start()], m.group(1).translate(str.maketrans('oil', '011'))
    k = t.find('betaver')
    if k > 0:
        return t[:k], '?'
    return t, ''


def which(text, names, cut_left=False):
    """which of `names` a screen's text shows: (the name, its score, the next best score).  The names are compared
    without their labels, whole against whole, and a name whose label is another one is passed over.
    cut_left: the editor's title drops the start of a long name, so only as many of a name's last characters as the
    title shows are compared."""
    b, lab = name_parts(text)
    who, best, second = None, 0.0, 0.0
    for n in names:
        nb, nlab = name_parts(n)
        if (lab == '?' and not nlab) or (lab != '?' and lab != nlab):
            continue
        if cut_left and 0 < len(b) < len(nb):
            nb = nb[len(nb) - len(b):]
        r = difflib.SequenceMatcher(None, b, nb).ratio() if b else 0.0
        if r > best:
            who, best, second = n, r, best
        elif r > second:
            second = r
    return who, best, second


def is_name(text, name, names=None, cut_left=False):
    """True when a screen's text shows `name` and no other program of the calculator: its name is the best of all
    the names by MARGIN or more, and 0.8 or more"""
    names = sorted(set(known() if names is None else names) | {name})
    who, best, second = which(text, names, cut_left)
    return who == name and best >= 0.8 and best - second >= MARGIN

'''

RUN_OLD = '''def run_program(name, softkey=6):
    """in the Program Catalog: move the highlight to the program's row with the arrow keys, then Run (soft key 6;
    soft key 1 is Edit).  Returns True when the key was pressed on a row whose name reads as `name`."""
    for _ in range(16):
        rows, hi = catalog_state()
        if hi is None:
            return False
        want = [y for t, y in rows if like(t, name) >= 0.8]
        if not want:
            key('Down', hold=0.2); time.sleep(0.8)          # not in sight: scroll on
            continue
        d = want[0] - hi
        if abs(d) < 8:
            soft(softkey)                                    # Run (or Edit)
            return True
        key('Down' if d > 0 else 'Up', hold=0.2); time.sleep(0.8)
    return False'''

RUN_NEW = '''def run_program(name, softkey=6, names=None):
    """in the Program Catalog: move the highlight to the program's row with the arrow keys, then Run (soft key 6;
    soft key 1 is Edit).  Returns True when the key was pressed on a row whose name reads as `name` and as no other
    program's (is_name's rule; `names` are the names to tell it from, the calculator's own folder when None)."""
    names = sorted(set(known() if names is None else names) | {name})
    for _ in range(60):
        rows, hi = catalog_state()
        if hi is None:
            return False
        want = []
        for t, y in rows:
            who, best, second = which(t, names)
            if who == name and best >= 0.8 and best - second >= MARGIN:
                want.append((best, y))
        if not want:
            for _k in range(5):                              # not in sight: five rows on (the list shows nine)
                key('Down', hold=0.2); time.sleep(0.3)
            time.sleep(0.6)
            continue
        d = max(want)[1] - hi                                # the best row, not the first one
        if abs(d) < 8:
            soft(softkey)                                    # Run (or Edit)
            return True
        for _k in range(max(1, min(8, int(round(abs(d) / 21.0))))):      # rows stand 21 pixels apart
            key('Down' if d > 0 else 'Up', hold=0.2); time.sleep(0.3)
        time.sleep(0.6)
    return False'''

README_ADD = '''
## What v2 changed (28 November 2026, round 23)

Every program's name now ends in its label, `_beta_ver01`, so any two names are alike in their last 11 characters, and the driver's old way of finding a row (the first row that was 0.8 like the name) went to the wrong one: asked for `BiNorm3D_beta_ver01`, it opened the editor of `Norm3_beta_ver01`, whose row scored 0.85 and stood higher in the list. `check_all.py` read the editor's title and stopped, so nothing wrong was Checked. In v2 a name on the screen is read in two parts, the name and its label, and is compared without the label with every name in the calculator's own folder (`vcdrive.known()`); a row or a title shows a program only when that program's name is the best of them all by 0.055 or more (`vcdrive.is_name`, `vcdrive.which`; TTestLab and TTestLabG, the two names most alike, stand 0.059 apart when both are read right). The highlight goes to the best row, and a row out of sight is reached five rows at a time. The check that reads no screen is the pack's builder, which with `--checked` stops at a program whose file carries no compiled block. `verify/round23/make_driver_r23.py` made v2 from v1 by exact replacements; the records of rounds 16 to 21 name `tools/vc_cloud_v1`, which git keeps.
'''


def main(old, wr, rep, N, ROOT):
    n0 = N[0]
    # vcdrive.py
    s = old(OLD + '/vcdrive.py')
    s = rep(s, 'Round 16, 15 Nov 2026; tools/vc_cloud_v1/README.md says how the calculator is set up there.\n',
            'Round 16, 15 Nov 2026; tools/vc_cloud_v2/README.md says how the calculator is set up there.\n\n'
            'v2 (28 Nov 2026, round 23): NAMES WITH A LABEL.  Every program\'s name ends in _beta_verNN now, so two names are alike\n'
            'in their last 11 characters, and "the first row that is 0.8 like the name" went to the wrong row (Norm3_beta_ver01\n'
            'for BiNorm3D_beta_ver01).  A name is now compared without its label with every name in the calculator\'s folder, and\n'
            'a row or a title shows a program only when its name is the best of them all by 0.055 or more: known(), name_parts(),\n'
            'which(), is_name(); run_program() goes to the best row, and reaches a row out of sight five rows at a time.\n',
            where='vcdrive head')
    s = rep(s, "    catalog(); run_program('AnovaLab')   Shift, 1; then the highlight to that row by the arrow keys, and Run\n",
            "    catalog(); run_program('AnovaLab_beta_ver01')    Shift, 1; then the highlight to that row by the arrow keys, and Run\n"
            "    is_name(text, 'AnovaLab_beta_ver01') whether a row's or a title's text shows that program and no other\n",
            where='vcdrive what it gives')
    s = rep(s, '\ndef catalog():\n', NAMES_CODE + '\ndef catalog():\n', where='vcdrive names code')
    s = rep(s, RUN_OLD, RUN_NEW, where='vcdrive run_program')
    wr(NEW + '/vcdrive.py', s)
    # check_all.py
    s = old(OLD + '/check_all.py')
    s = rep(s, '"""check_all.py NAME... -- Check each named program on the cloud Virtual Calculator (Round 16, 15 Nov 2026).\n',
            '"""check_all.py NAME... -- Check each named program on the cloud Virtual Calculator (Round 16, 15 Nov 2026).\n\n'
            'v2 (28 Nov 2026, round 23): a NAME is the whole name that the Program Catalog shows, label and all\n'
            '(AnovaLab_beta_ver01), and the editor\'s title must show that program and no other of the calculator\'s\n'
            '(vcdrive.is_name: names are compared without their labels, which make any two names alike).\n', where='check_all head')
    s = rep(s, '    VC=/tmp/vc python3 tools/vc_cloud_v1/check_all.py AnovaLab CICatcher\n',
            '    VC=/tmp/vc python3 tools/vc_cloud_v2/check_all.py AnovaLab_beta_ver01 CICatcher_beta_ver01\n', where='check_all example')
    s = rep(s, "        if 'Main' not in t or like(t, name) < 0.75:\n",
            "        if 'Main' not in t or not V.is_name(t, name, cut_left=True):\n", where='check_all title')
    wr(NEW + '/check_all.py', s)
    # README.md
    s = old(OLD + '/README.md')
    s = rep(s, '# The Virtual Calculator in a cloud workspace (`tools/vc_cloud_v1`)\n',
            '# The Virtual Calculator in a cloud workspace (`tools/vc_cloud_v2`)\n', where='readme title')
    s = rep(s, '`bash tools/vc_cloud_v1/setup.sh ', '`bash tools/vc_cloud_v2/setup.sh ', where='readme setup')
    s = rep(s, '| `check_all.py NAME...` | Checks each named program and logs what the box said. |\n',
            '| `check_all.py NAME...` | Checks each named program and logs what the box said. A name is the whole name that the '
            'Program Catalog shows, label and all (`AnovaLab_beta_ver01`). |\n', where='readme table')
    assert 'vc_cloud_v1' not in s
    s = s.rstrip('\n') + '\n' + README_ADD
    wr(NEW + '/README.md', s)
    # the two files that do not change
    for f in ('patch_hpprime.py', 'setup.sh'):
        s = old(OLD + '/' + f)
        assert 'vc_cloud_v1' not in s, f
        wr(NEW + '/' + f, s)
    os.chmod(os.path.join(ROOT, NEW, 'setup.sh'), 0o755)
    for f in ('README.md', 'check_all.py', 'patch_hpprime.py', 'setup.sh', 'vcdrive.py'):
        subprocess.run(['git', 'rm', '-q', '--cached', OLD + '/' + f], cwd=ROOT, capture_output=True, text=True)
        p = os.path.join(ROOT, OLD, f)
        if os.path.exists(p):
            os.remove(p)
    print('%s written from %s (%d replacements); the old folder\'s five files removed' % (NEW, OLD, N[0] - n0))
