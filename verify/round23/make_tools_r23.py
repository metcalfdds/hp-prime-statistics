#!/usr/bin/env python3
"""make_tools_r23.py -- Round 23 (28 Nov 2026): makes the tools that carry the label, each from the version before it by
exact replacements, each replacement asserted (found exactly once), and removes the files they replace.

  tools/make_starter_pack_v7.py          from v6: a program file is <Name>_beta_verNN.txt, and its name on the calculator is
                                         that whole name; the instructions tell a student who copies by hand to take the
                                         older copies out first.
  prime-loader/build_loader_v2u.py       from v2t: the catalog gives each program its calculator name and the names an older
  prime-loader/loader_template_v2u.html  copy may have; the page sends the labeled name down the cable, takes the older copies
  prime-loader/tests/test_loader_v2u.js  off a real calculator, and moves them to the backup on the Virtual Calculator.

  data-loader/page_template_v9.html,     from v8: the step that sends a student to tap DataLoad in the Program Catalog names
  build_page_v9.py, tests/page_check_v9.js  it as the catalog shows it (make_dataloader_r23.py).
  prime-loader/usb/tests/                kit_reference_v2.py from v1, and test_usb_core_v3d.js in place: the cable's own test
                                         under the labeled names (make_usbtest_r23.py).
  tools/make_tlg1_v7.py                  from v6: builds TTestLabG_beta_ver01 from TTestLab_beta_ver01 (make_tlg_r23.py).
  tools/vc_cloud_v2/                     from tools/vc_cloud_v1: the Virtual Calculator's driver tells two labeled names
                                         apart (make_driver_r23.py says why).

Each old file is read from git at the commit before this round (BASE), so a step can be run again at any time.

RUN, from the repository's root:   python3 verify/round23/make_tools_r23.py pack | loader | driver | dataloader | tlg | usbtest
"""
import io, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = '348f447ad7f015427ceda219de7e3fbada3d6a68'      # main before round 23 (pull request 40 merged)
N = [0]


def rd(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()


def old(p):
    """the file as the commit before this round (BASE) has it"""
    r = subprocess.run(['git', 'show', BASE + ':' + p], cwd=ROOT, capture_output=True)
    assert r.returncode == 0, (p, r.stderr[:200])
    return r.stdout.decode('utf-8')


def wr(p, s):
    os.makedirs(os.path.dirname(os.path.join(ROOT, p)), exist_ok=True)
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)


def rep(s, a, b, count=1, where=''):
    assert s.count(a) == count, ('not found %d time(s): %d' % (count, s.count(a)), where, a[:90])
    N[0] += 1
    return s.replace(a, b)


def git_rm(p):
    r = subprocess.run(['git', 'rm', '-q', '--cached', p], cwd=ROOT, capture_output=True, text=True)
    if os.path.exists(os.path.join(ROOT, p)):
        os.remove(os.path.join(ROOT, p))


def pack():
    s = old('tools/make_starter_pack_v6.py')
    s = rep(s, '"""make_starter_pack_v6.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n',
            '"""make_starter_pack_v7.py -- builds the Virtual Calculator starter pack from programs/ (1 Nov 2026), and the bonus.\n\n'
            'v7 (28 Nov 2026, round 23): THE LABEL.  A program\'s file is <Name>_beta_verNN.txt, and its name on the calculator is\n'
            'that whole name, label and all (Roger, 28 Nov 2026: "we need to now label our programs as \'_beta\' with a version\n'
            'number so we can start keeping up with them"; "show the _beta label in the catalog so they know what they\'ve got"):\n'
            'AgreeLab_beta_ver01.hpprgm, CentralLimit_beta_ver01.hpappdir, and "Bonus (optional)/Sudoku_beta_ver01.hpprgm".  Seen on\n'
            'the Virtual Calculator 2.4.2 on 28 Nov 2026: a program named Norm3_beta_ver01 is listed, Checked ("No errors in the\n'
            'program") and run from the Program Catalog; the app CentralLimit_beta_ver01 shows its name on two lines under its\n'
            'icon and starts once its program is Checked; and a program named Norm3 beside Norm3_beta_ver01, both with the same\n'
            'routines, drew no complaint from Check.  So nothing warns a student who has two copies of one program, and the\n'
            'instructions tell a student who copies the files by hand to take the older copies out of the Prime folder first (the\n'
            'Prime Loader does that by itself).  The name check reads the plain name (AgreeLab), as before.\n', where='pack docstring')
    s = rep(s, '  - A program\'s calculator name is its file name up to _beta or _v (TTestLab_beta1a.txt -> TTestLab).  The\n'
               '    build stops if two programs would get one name, or a name is a Prime built-in or a routine or exported name\n'
               '    of another program (all programs on a Prime share one pool of names), ignoring case as the Prime does.\n',
            '  - A program\'s calculator name is its file\'s whole name, label and all (TTestLab_beta_ver01.txt ->\n'
            '    TTestLab_beta_ver01); its plain name is the part before _beta_ver (TTestLab).  The build stops if two programs\n'
            '    would get one plain name, or a plain name is a Prime built-in or a routine or exported name of another program\n'
            '    (all programs on a Prime share one pool of names), ignoring case as the Prime does.\n', where='naming rule')
    s = rep(s, '      Copy these into Prime/<Name>.hpprgm    one per program, named as on Roger\'s calculators\n'
               '      Copy these into Prime/CentralLimit.hpappdir/   the one app (built on Statistics 1Var)\n',
            '      Copy these into Prime/<Name>_beta_verNN.hpprgm    one per program, named with its label (v7)\n'
            '      Copy these into Prime/CentralLimit_beta_verNN.hpappdir/   the one app (built on Statistics 1Var)\n', where='what it makes')
    s = rep(s, '  python3 tools/make_starter_pack_v6.py VER [--kit PATH]', '  python3 tools/make_starter_pack_v7.py VER [--kit PATH]', where='run line')
    s = rep(s, "             if re.match(r'^[A-Za-z][A-Za-z0-9]*_(beta|v)\\d[^_]*\\.txt$', os.path.basename(p))]\n"
               "        if len(f) != 1:\n"
               "            sys.exit('%s must hold one program file (<Name>_beta*.txt or <Name>_v*.txt); it holds %d' % (b, len(f)))\n",
            "             if re.match(r'^[A-Za-z][A-Za-z0-9]*_beta_ver\\d\\d\\.txt$', os.path.basename(p))]\n"
            "        if len(f) != 1:\n"
            "            sys.exit('%s must hold one program file (<Name>_beta_verNN.txt); it holds %d' % (b, len(f)))\n", where='bonus file')
    s = rep(s, "        m = re.match(r'^(.+?)_(beta\\d.*|v\\d.*)$', stem)\n"
               "        if not m:\n"
               "            sys.exit('cannot read a version from %s' % stem)\n"
               "        src = open(p, encoding='utf-8').read()\n"
               "        name, ver = m.group(1), m.group(2).replace('beta', 'beta ').replace('_', ' ')\n"
               "        table.append({'file': p, 'stem': stem, 'name': name, 'ver': ver, 'src': src,\n",
            "        m = re.match(r'^([A-Za-z][A-Za-z0-9]*)_beta_ver(\\d\\d)$', stem)\n"
            "        if not m:\n"
            "            sys.exit('cannot read a label from %s (a program file is <Name>_beta_verNN.txt)' % stem)\n"
            "        src = open(p, encoding='utf-8').read()\n"
            "        # v7: `name` is the calculator's name, the whole stem with its label; `base` is the plain name, the book's\n"
            "        name, base, ver = stem, m.group(1), 'beta ver' + m.group(2)\n"
            "        table.append({'file': p, 'stem': stem, 'name': name, 'base': base, 'ver': ver, 'src': src,\n", where='names')
    s = rep(s, "                      'lines': src.count('\\n') + 1, 'run': main_export(src, name), 'bonus': p in bonus})\n"
               "        for n in names_in(src):\n"
               "            pool.setdefault(n.lower(), set()).add(name)\n",
            "                      'lines': src.count('\\n') + 1, 'run': main_export(src, base), 'bonus': p in bonus})\n"
            "        for n in names_in(src):\n"
            "            pool.setdefault(n.lower(), set()).add(base)\n", where='pool')
    s = rep(s, "    for t in table:\n"
               "        k = t['name'].lower()\n"
               "        if k in seen:\n"
               "            bad.append('two programs named %s (%s, %s)' % (t['name'], seen[k], t['stem']))\n"
               "        seen[k] = t['stem']\n"
               "        if k in builtins:\n"
               "            bad.append('%s is a Prime built-in name' % t['name'])\n"
               "        others = pool.get(k, set()) - {t['name']}\n"
               "        if others:\n"
               "            bad.append('%s is also a routine or exported name in %s' % (t['name'], ', '.join(sorted(others))))\n",
            "    for t in table:\n"
            "        k = t['base'].lower()\n"
            "        if k in seen:\n"
            "            bad.append('two programs named %s (%s, %s)' % (t['base'], seen[k], t['stem']))\n"
            "        seen[k] = t['stem']\n"
            "        if k in builtins:\n"
            "            bad.append('%s is a Prime built-in name' % t['base'])\n"
            "        others = pool.get(k, set()) - {t['base']}\n"
            "        if others:\n"
            "            bad.append('%s is also a routine or exported name in %s' % (t['base'], ', '.join(sorted(others))))\n"
            "        if t['name'].lower() in builtins or pool.get(t['name'].lower()):      # v7: the labeled name, too\n"
            "            bad.append('%s is a Prime built-in name or a routine of a program' % t['name'])\n", where='name check')
    s = rep(s, "        print('%-13s %-11s %6d lines  %8d bytes  %s%s  read back: same%s' % (\n",
            "        print('%-25s %-11s %6d lines  %8d bytes  %s%s  read back: same%s' % (\n", where='print')
    # ---- the instructions ----
    s = rep(s, "    py = [t['name'] for t in table if t['py']]\n", "    py = [t['base'] for t in table if t['py']]\n", where='py names')
    s = rep(s, "'*%s, %s. Built by `tools/make_starter_pack_v6.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'",
            "'*%s, %s. Built by `tools/make_starter_pack_v7.py` from `programs/` and `extras/sudoku/`; do not edit this page by hand.*'", where='built by')
    s = rep(s, "          '2. Open the unzipped folder %s and copy everything in it into that Prime folder.' % c(ZIP_FOLDER)\n"
               "          + ' The calculator must be closed while you copy: it reads its folder only when it starts.',\n"
               "          '3. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs.', '']\n",
            "          '2. If the Prime folder already holds these programs from an older pack, move the older copies out of the'\n"
            "          ' Prime folder first, because two copies of one program share the names of their routines, and the calculator'\n"
            "          ' gives no warning when it holds both. An older copy is a file with no label in its name, such as %s,'\n"
            "          ' or with a lower number in its label, and the folder %s. (The Prime Loader page does this step for you,'\n"
            "          ' and keeps the older copies in a backup folder.)' % (c('TTestLabG.hpprgm'), c('CentralLimit.hpappdir')),\n"
            "          '3. Open the unzipped folder %s and copy everything in it into that Prime folder.' % c(ZIP_FOLDER)\n"
            "          + ' The calculator must be closed while you copy: it reads its folder only when it starts.',\n"
            "          '4. Start the Virtual Calculator. Shift, then Program (the Program Catalog) lists the programs. Each name'\n"
            "          ' ends with its label, such as _beta_ver01, which tells you which version you have; the book leaves the'\n"
            "          ' label out of every name.', '']\n", where='install steps')
    s = rep(s, "              '- In the Program Catalog, tap the program, then tap Run. Or type its name in Home (the list below)'\n"
               "              ' and press Enter. Nothing to check or compile first: every file in this pack was checked on the'\n"
               "              ' Virtual Calculator before it was packed.',\n",
            "              '- In the Program Catalog, tap the program, then tap Run. Or type its name in Home (the list below;'\n"
            "              ' the name to type has no label) and press Enter. Nothing to check or compile first: every file in'\n"
            "              ' this pack was checked on the Virtual Calculator before it was packed.',\n", where='run a program')
    s = rep(s, "          ] + (dataload_lines(hd, c, sample, plain) if any(t['name'] == 'DataLoad' for t in table) else []) + [\n",
            "          ] + (dataload_lines(hd, c, sample, plain) if any(t['base'] == 'DataLoad' for t in table) else []) + [\n", where='dataload')
    s = rep(s, "        L += ['  %-13s %-11s %s' % ('Program', 'Version', 'In Home, type')]\n"
               "        for t in table:\n"
               "            L += ['  %-13s %-11s %s%s' % (t['name'], t['ver'], t['run'] if not t['app'] else 'Apps > ' + t['name'],\n"
               "                                          '  (MicroPython)' if t['py'] else '')]\n"
               "        for t in bon:\n"
               "            L += ['  %-13s %-11s %s  (bonus, in %s)' % (t['name'], t['ver'], t['run'], BONUS_FOLDER)]\n",
            "        L += ['  %-13s %-11s %-25s %s' % ('Program', 'Version', 'In the Program Catalog', 'In Home, type')]\n"
            "        for t in table:\n"
            "            L += ['  %-13s %-11s %-25s %s%s' % (t['base'], t['ver'], t['name'], t['run'] if not t['app'] else 'Apps > ' + t['name'],\n"
            "                                                '  (MicroPython)' if t['py'] else '')]\n"
            "        for t in bon:\n"
            "            L += ['  %-13s %-11s %-25s %s  (bonus, in %s)' % (t['base'], t['ver'], t['name'], t['run'], BONUS_FOLDER)]\n", where='plain table')
    s = rep(s, "              '| Program | Version | Lines | In Home, type | Notes | Source checksum |', '|---|---|---|---|---|---|']\n"
               "        for t in table:\n"
               "            L += ['| %s | %s | %s | %s | %s | `%s` |' % (\n"
               "                t['name'], t['ver'], format(t['lines'], ','), ('`%s`' % t['run']) if not t['app'] else '(an app)',\n",
            "              '| Program | Version | In the Program Catalog | Lines | In Home, type | Notes | Source checksum |', '|---|---|---|---|---|---|---|']\n"
            "        for t in table:\n"
            "            L += ['| %s | %s | `%s` | %s | %s | %s | `%s` |' % (\n"
            "                t['base'], t['ver'], t['name'], format(t['lines'], ','), ('`%s`' % t['run']) if not t['app'] else '(an app)',\n", where='md table')
    s = rep(s, "            L += ['| %s | %s | %s | `%s` | bonus, in `%s` (not one of the *Statisticles*) | `%s` |' % (\n"
               "                t['name'], t['ver'], format(t['lines'], ','), t['run'], BONUS_FOLDER, t['sha'])]\n",
            "            L += ['| %s | %s | `%s` | %s | `%s` | bonus, in `%s` (not one of the *Statisticles*) | `%s` |' % (\n"
            "                t['base'], t['ver'], t['name'], format(t['lines'], ','), t['run'], BONUS_FOLDER, t['sha'])]\n", where='md bonus row')
    s = rep(s, "              '`python3 tools/make_starter_pack_v6.py v28 --kit PATH_TO_hp-prime-kit --checked FOLDER` after a '",
            "              '`python3 tools/make_starter_pack_v7.py v31 --kit PATH_TO_hp-prime-kit --checked FOLDER` after a '", where='build again')
    s = rep(s, "                '; '.join('%s %s, a Sudoku puzzle game that keeps a record of the games you finish for a class'\n"
               "                          ' experiment' % (t['name'], t['ver']) if t['name'] == 'Sudoku' else t['name'] for t in bon)),\n",
            "                '; '.join('%s %s, a Sudoku puzzle game that keeps a record of the games you finish for a class'\n"
            "                          ' experiment' % (t['base'], t['ver']) if t['base'] == 'Sudoku' else t['base'] for t in bon)),\n", where='bonus words')
    wr('tools/make_starter_pack_v7.py', s)
    git_rm('tools/make_starter_pack_v6.py')
    print('tools/make_starter_pack_v7.py written (%d replacements), v6 removed' % N[0])


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else ''
    if what == 'pack':
        pack()
    elif what == 'loader':
        import make_loader_r23
        make_loader_r23.main(old, wr, rep, git_rm, N)
    elif what == 'driver':
        import make_driver_r23
        make_driver_r23.main(old, wr, rep, N, ROOT)
    elif what == 'dataloader':
        import make_dataloader_r23
        make_dataloader_r23.main(old, wr, rep, git_rm, N)
    elif what == 'tlg':
        import make_tlg_r23
        make_tlg_r23.main(old, wr, rep, git_rm, N, ROOT, BASE)
    elif what == 'usbtest':
        import make_usbtest_r23
        make_usbtest_r23.main(old, wr, rep, git_rm, N)
    else:
        sys.exit(__doc__)
