#!/usr/bin/env python3
"""make_v3s.py -- round 128 (22 Dec 2026): the Prime Loader v3s, v3r's page built from starter pack v48, with every
program and Math Lab in its version of 22 December 2026.  The build and the template are v3r's, by exact replacements:

  their names and the version note;
  LAB_VERSION, which was a table typed by hand, is read from each Math Lab's own "// Version" line, so it cannot fall
  behind;
  CentralLimit was an app up to beta ver04 and has been a program since beta ver05, so three of its older copies are now
  program files (beta ver05 to ver07), which the cable may take off; the page's example of an old app FOLDER must stay
  beta ver04's, where v3r took the newest older copy whatever it was;
  Volume III in two Samples by topic, because its 15 programs that travel together have grown to 1,565,931 characters
  and the hard limit for a Sample is 1,500,000 (LATER_SAMPLES).  So there are ten Samples where there were nine.

Run from the repository's top folder:  python3 verify/round128/make_v3s.py
Then:  python3 prime-loader/build_loader_v3s.py starter-pack/HP_Prime_Statistics_Starter_Pack_v48.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3r's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3s: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3s: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3r.py')
s = rep(s, '"""build_loader_v3r.py -- assembles PrimeLoader_v3r.html:', '"""build_loader_v3s.py -- assembles PrimeLoader_v3s.html:', 'build name')
s = rep(s, '    python3 build_loader_v3r.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3s.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3s (22 Dec 2026, round 128): v3r\'s page built from starter pack v48, with every program and Math Lab in its\n'
        'version of 22 December 2026.  Volume III goes in two Samples by topic (LATER_SAMPLES), because its programs that\n'
        'travel together grew past the limit for a Sample; and LAB_VERSION is read from each Math Lab\'s own version line\n'
        '(verify/round128/make_v3s.py).\n',
        'build usage and v3s')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3r.html')", "os.path.join(HERE, 'PrimeLoader_v3s.html')", 'build out')
s = rep(s, "  'loader': 'v3r',", "  'loader': 'v3s',", 'build version')
s = rep(s, "'loader_template_v3r.html'", "'loader_template_v3s.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3r.py:', '<!-- Written by build_loader_v3s.py:', 'build index note')
s = rep(s, "LAB_VERSION = {'EuclidLab_Claude': '1.01', 'FirstDigitLab_Claude': '1.02', 'LogicLab_Claude': '1.02',\n"
        "               'PerfectNumberLab_Claude': '1.01', 'PiDigitsLab_Claude': '1.01', 'PrimeRaceLab_Claude': '1.01'}\n"
        "# the others are 1.0 (v3r: the six of round 101, whose screens say \"probability\" and \"proportion\")\n",
        "# v3s: LAB_VERSION, below, is read from each lab's own newest \"// Version\" line; until v3r it was typed here by hand.\n",
        'build LAB_VERSION, the table')
s = rep(s, "assert _have == sorted(LABS), 'LABS names every program of %s, and no other: %s' % (LABS_DIR, _have)\n",
        "assert _have == sorted(LABS), 'LABS names every program of %s, and no other: %s' % (LABS_DIR, _have)\n"
        "LAB_VERSION = {}\n"
        "for _k in LABS:                                  # the first \"// Version N.NN\" line of a lab is its newest\n"
        "    _m = re.search(r'^// Version (\\d+\\.\\d+)\\b', open(os.path.join(_labdir, _k + '.txt'), encoding='utf-8').read(), re.M)\n"
        "    if not _m: sys.exit('STOP: %s.txt has no \"// Version\" line' % _k)\n"
        "    LAB_VERSION[_k] = _m.group(1)\n", 'build LAB_VERSION, read')
s = rep(s, "'version': LAB_VERSION.get(k, '1.0'),", "'version': LAB_VERSION[k],", 'build LAB_VERSION, used')
s = rep(s, "ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every Sample of Volume I: it goes with each\n",
        "ALWAYS_OFFERED = 'TestChooser'      # the flowchart fits every Sample of Volume I: it goes with each\n"
        "# v3s (round 128): a later volume whose programs, less those that go alone, no longer fit in one Sample goes in more\n"
        "# than one, by topic, as Volume I does.  Volume III's 15 were 1,460,572 characters in v3r and are 1,565,931 now.\n"
        "LATER_SAMPLES = {\n"
        "  'III': [('evidence and likelihood ratios', ['DNAMixLR', 'GlassLab', 'IDLab', 'LineupLab', 'LRLab', 'NetLab',\n"
        "                                              'ProfileLab', 'TippettLab']),\n"
        "          ('data, error rates, and risk', ['BenfordLab', 'DrugSampLab', 'ErrorRate', 'MetaLab', 'RiskLab', 'SurvLab',\n"
        "                                           'TTestLab'])],\n"
        "}\n", 'build LATER_SAMPLES')
s = rep(s, "    if rest:\n"
        "        GROUPS.append({'title': 'Volume %s (%s)' % (num, words), 'programs': sorted(rest, key=str.lower)})\n",
        "    if num in LATER_SAMPLES:                                   # v3s\n"
        "        assert sorted(p for _, ps in LATER_SAMPLES[num] for p in ps) == sorted(rest), \\\n"
        "            \"Volume %s's Samples hold its programs that do not go alone, each once\" % num\n"
        "        for w, ps in LATER_SAMPLES[num]:\n"
        "            GROUPS.append({'title': 'Volume %s (%s)' % (num, w), 'programs': sorted(ps, key=str.lower)})\n"
        "    elif rest:\n"
        "        GROUPS.append({'title': 'Volume %s (%s)' % (num, words), 'programs': sorted(rest, key=str.lower)})\n",
        'build the groups')
s = rep(s, "assert PROGRAMS['CentralLimit'][0].endswith('.hpprgm') and OLDER_CABLE['CentralLimit'] == [] and \\\n"
        "    OLDER_FILES['CentralLimit'] == ['CentralLimit.hpappdir'] + ['CentralLimit_beta_ver%02d.hpappdir' % j for j in range(1, 5)]\n",
        "# v3s: beta ver05 and later were programs, so since beta ver06 CentralLimit has older copies of both kinds.\n"
        "_app = ['CentralLimit.hpappdir'] + ['CentralLimit_beta_ver%02d.hpappdir' % j for j in range(1, 5)]\n"
        "assert PROGRAMS['CentralLimit'][0].endswith('.hpprgm') and OLDER_FILES['CentralLimit'][:5] == _app and \\\n"
        "    OLDER_FILES['CentralLimit'][5:] == [_n + '.hpprgm' for _n in OLDER_CABLE['CentralLimit']] and \\\n"
        "    OLDER_CABLE['CentralLimit'] == OLDER['CentralLimit'][5:]\n", 'build, CentralLimit')
wr('prime-loader/build_loader_v3s.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3r.html')
t = rep(t, '/* PrimeLoader v3r (21 Dec 2026):', '/* PrimeLoader v3s (22 Dec 2026): v3r\'s page built from starter pack v48, with every program and Math Lab in\n'
        '   its version of 22 December 2026; Volume III goes in two Samples, by topic, because its programs that travel\n'
        '   together grew past the limit for a Sample.\n'
        '   PrimeLoader v3r (21 Dec 2026):', 'template note')
t = rep(t, "const of = olderFiles(['CentralLimit']); put(", "const of = olderFiles(['CentralLimit']).filter(x => /\\.hpappdir$/.test(x)); put(", 'template, the example of an old folder')
t = rep(t, "// which the cable asks the calculator to take off: none of CentralLimit's, which were apps).\n",
        "// which the cable asks the calculator to take off: none of CentralLimit's up to beta ver04, which were apps).\n", 'template, the comment on oldercable')
# Taking the older copies off comes first, 0.3 s a name, the pace both calculators took on 17 Nov.  It was 22 names in the
# logs of 19 Nov (eight programs: 41 s on the G2, 63 s on the G1) and is about 345 now, 104 s by itself.
t = rep(t, 'so a part of the course takes a minute or so, and the bar shows',
        'so, with making room first, a part of the course takes two or three minutes, and the bar shows', 'template, how long a load takes')
wr('prime-loader/loader_template_v3s.html', t, crlf)
print('wrote prime-loader/build_loader_v3s.py and prime-loader/loader_template_v3s.html')
