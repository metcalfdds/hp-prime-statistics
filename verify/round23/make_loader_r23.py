#!/usr/bin/env python3
"""make_loader_r23.py -- Round 23 (28 Nov 2026): the Prime Loader v2u from v2t, by exact replacements (each found the
number of times it says, or the script stops).  Called by make_tools_r23.py:

    python3 verify/round23/make_tools_r23.py loader

WHAT CHANGES, AND WHY.  From this round a program's name on the calculator ends in its version label
(AnovaLab_beta_ver01): Roger, 28 Nov 2026, "we need to now label our programs as '_beta' with a version number so we
can start keeping up with them"; "show the _beta label in the catalog so they know what they've got".  So:

  build_loader_v2u.py      reads each program's label from programs/<Name>_beta_verNN.txt; the catalog gives each
                           program its name on the calculator (calc) and the names an older copy of it may have
                           (older: the plain name that every Loader before this one gave it, and each earlier label).
  loader_template_v2u.html the page's own lists keep the book's names; what goes to the calculator carries the label
                           (the file in the pack, the name the cable sends), and wherever the page sends a student to
                           the Program Catalog it names a program as the catalog shows it.  WITH THE VERSION IN THE
                           NAME, A NEW VERSION NO LONGER REPLACES THE OLD ONE BY ITSELF: the page moves an older copy of
                           a program it loads into the backup (the Virtual Calculator), asks the calculator to take it
                           off (the cable), or tells the student how (the Kit; Firefox's unpacking), and says so.
  tests/test_loader_v2u.js every check of v2t's with the labeled names, and the checks of the older copies.

loader_core_v3.js and usb/prime_usb_v3d.js do not change: planAdd moves whatever has one of the names it is given, and
load deletes the names it is given.
"""

V2U_BUILD_HEAD = '''v2u (28 Nov 2026, round 23): THE LABEL.  A program's file is programs/<Name>_beta_verNN.txt, and <Name>_beta_verNN is
its name on the calculator: the name of its file in the pack (starter pack v30, tools/make_starter_pack_v7.py), the
name the cable sends and the name the Program Catalog shows (Roger, 28 Nov 2026: "show the _beta label in the catalog
so they know what they've got").  The catalog gains two things for each program, the app and the bonus: calc, that
name, and older, the names an older copy may have on a calculator (the plain name, and each earlier label), which the
page takes off or moves to the backup when the new one goes on, because a new version no longer replaces the old one
by itself.  The keys of the catalog stay the book's names.  verify/round23/make_loader_r23.py made this file.
'''

V2U_PAGE_HEAD = '''/* PrimeLoader v2u (28 Nov 2026, round 23).  THE LABEL: on the calculator a program's name ends in its version label
   (AnovaLab_beta_ver01; Roger: "show the _beta label in the catalog so they know what they've got").  The page's own
   lists keep the book's names; the file, the name the cable sends and every name that sends a student to the Program
   Catalog carry the label.  With the version in the name a new version no longer replaces the old one by itself, so
   an older copy of a program being loaded (the plain name, or an earlier label) is moved into the backup on the
   Virtual Calculator and taken off by the cable, and the Kit's and Firefox's steps say how to take it out by hand,
   because two copies of one program share one pool of routine names on a calculator (verify/round23). */
'''

NAMES_JS = '''// v2u (28 Nov 2026, round 23): THE LABEL.  On the calculator a program's name ends in its version label
// (AnovaLab_beta_ver01): that is the name of its file in the pack, the name the cable sends and the name the Program
// Catalog shows.  The page's own lists keep the book's names (AnovaLab), which are the keys of CAT.programs.
//   calcName(k)     the program's name on the calculator
//   olderNames(ks)  the names an OLDER copy of each program may have: the plain name, which every Loader before this
//                   one gave it, and each earlier label.  With the version in the name, a new version no longer
//                   replaces the old one by itself, so the page takes the older copy off a real calculator, and moves
//                   it into the backup on the Virtual Calculator, when the new one goes on.
//   olderFiles(ks)  the same as file or folder names (AnovaLab.hpprgm, CentralLimit.hpappdir)
function calcName(k) { return PROGS[k].calc; }
function extOf(k) { const f = PROGS[k].file; return f.slice(f.lastIndexOf('.')); }
function olderNames(ks) { const o = []; for (const k of ks) for (const n of PROGS[k].older) o.push(n); return o; }
function olderFiles(ks) { const o = []; for (const k of ks) for (const n of PROGS[k].older) o.push(n + extOf(k)); return o; }
// two sentences that the page says in more than one place, each kept in one place here
const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';
// why an older copy must go: every program's routines live in one pool on the calculator, matched without regard to capitals
// (Lessons Learned, section 5: found on a calculator on 10 Oct 2026, when a call from one program ran another's routine of
// the same name), and two versions of one program have every routine's name in common
const WHYOLD = 'because two copies of one program can get in each other\\'s way on a calculator';
const LABELNOTE = 'Each name ends in a version label (_beta_ver01 is the first version), so that you can always see which version of a program you have, and the book simply leaves the label off.';
'''

INIT_JS = '''  // v2u: the names that stand in the page's fixed sentences, as the calculator and its folder show them
  const put = (cls, text) => document.querySelectorAll('.' + cls).forEach(x => { x.textContent = text; });
  put('olderdef', OLDERDEF); put('labelnote', LABELNOTE); put('whyold', WHYOLD);
  if (PROGS.CentralLimit) { put('appcalc', calcName('CentralLimit')); put('appdir', PROGS.CentralLimit.file); put('appold', PROGS.CentralLimit.older[PROGS.CentralLimit.older.length - 1] + extOf('CentralLimit')); }
  if (PROGS[DATAPROG]) put('datacalc', calcName(DATAPROG));
  if (PROGS.AnovaLab) { put('exnew', PROGS.AnovaLab.file); put('exold', PROGS.AnovaLab.older[PROGS.AnovaLab.older.length - 1] + extOf('AnovaLab')); }
  if (PROGS.TTestLabG) { put('excat', calcName('TTestLabG')); put('exhome', PROGS.TTestLabG.home); }
'''


def build(old, wr, rep):
    s = old('prime-loader/build_loader_v2t.py')
    s = rep(s, '"""build_loader_v2t.py -- assembles PrimeLoader_v2t.html:', '"""build_loader_v2u.py -- assembles PrimeLoader_v2u.html:', where='build head')
    s = rep(s, '    python3 build_loader_v2t.py PACK.zip [OUT.html] [--kit PATH]\n',
            '    python3 build_loader_v2u.py PACK.zip [OUT.html] [--kit PATH]\n' + V2U_BUILD_HEAD, where='build usage')
    s = rep(s, "os.path.join(HERE, 'PrimeLoader_v2t.html')", "os.path.join(HERE, 'PrimeLoader_v2u.html')", where='build out')
    s = rep(s, '''# v1r: each program's version is read from the repository's programs/ folder (the file name after _beta or _v), so
# the catalog cannot fall behind a program again.  A program with no file there, or with two, stops the build.
import glob, re
for _k in sorted(PROGRAMS):
    _m = [re.match('^' + re.escape(_k) + r'_(beta|v)(.+)\\.txt$', os.path.basename(_p))
          for _p in glob.glob(os.path.join(os.path.dirname(HERE), 'programs', _k + '_*.txt'))]
    _m = [_x for _x in _m if _x]
    if len(_m) != 1: sys.exit('STOP: programs/ holds %d files for %s' % (len(_m), _k))
    PROGRAMS[_k] = (PROGRAMS[_k][0], ('beta ' + _m[0].group(2)) if _m[0].group(1) == 'beta' else 'v' + _m[0].group(2)) + PROGRAMS[_k][2:]
''', '''# v1r: each program's version is read from the repository's programs/ folder, so the catalog cannot fall behind a
# program again.  A program with no file there, or with two, stops the build.
# v2u (round 23): the file is programs/<Name>_beta_verNN.txt, and <Name>_beta_verNN is the program's name on the
# calculator (CALC): the name of its file in the pack, the name the cable sends and the name the Program Catalog
# shows.  OLDER: the names an older copy of it may have on a calculator, which are the plain name (every pack and
# Loader before this one gave it that) and each earlier label; the page takes those off, or moves them to the backup,
# when the new one goes on.  The table above keeps the plain file name, and the label is put on here.
import glob, re
CALC, OLDER = {}, {}
def _label(k, folder):
    m = [re.match('^' + re.escape(k) + r'_beta_ver(\\d\\d)\\.txt$', os.path.basename(p))
         for p in glob.glob(os.path.join(os.path.dirname(HERE), folder, k + '_*.txt'))]
    m = [x for x in m if x]
    if len(m) != 1: sys.exit('STOP: %s holds %d files for %s' % (folder, len(m), k))
    n = int(m[0].group(1))
    if n < 1: sys.exit('STOP: %s carries the label ver00; the first label is ver01' % k)
    CALC[k] = '%s_beta_ver%02d' % (k, n)
    OLDER[k] = [k] + ['%s_beta_ver%02d' % (k, j) for j in range(1, n)]
    return 'beta ver%02d' % n
for _k in sorted(PROGRAMS):
    _ext = os.path.splitext(PROGRAMS[_k][0])[1]
    assert PROGRAMS[_k][0] == _k + _ext and _ext in ('.hpprgm', '.hpappdir'), _k
    _ver = _label(_k, 'programs')
    PROGRAMS[_k] = (CALC[_k] + _ext, _ver) + PROGRAMS[_k][2:]
''', where='build versions')
    s = rep(s, '''BONUS_VER = {}
for _k, _v in BONUS.items():
    _m = [re.match('^' + re.escape(_k) + r'_(beta|v)([^_]+)\\.txt$', os.path.basename(_p))
          for _p in glob.glob(os.path.join(os.path.dirname(HERE), _v[4], _k + '_*.txt'))]
    _m = [_x for _x in _m if _x]
    if len(_m) != 1: sys.exit('STOP: %s holds %d files for %s' % (_v[4], len(_m), _k))
    BONUS_VER[_k] = ('beta ' + _m[0].group(2)) if _m[0].group(1) == 'beta' else 'v' + _m[0].group(2)
    assert _k not in PROGRAMS, _k
''', '''BONUS_VER = {}
for _k, _v in list(BONUS.items()):               # v2u: the bonus carries its label as a program does
    assert _k not in PROGRAMS, _k
    assert _v[0] == 'Bonus (optional)/' + _k + '.hpprgm' and _v[1] == _k + '.hpprgm', _k
    BONUS_VER[_k] = _label(_k, _v[4])
    BONUS[_k] = ('Bonus (optional)/' + CALC[_k] + '.hpprgm', CALC[_k] + '.hpprgm') + _v[2:]
''', where='build bonus version')
    s = rep(s, "    # (blank space after a program's last line does not count: make_starter_pack_v6.py compares the same way, and\n",
            "    # (blank space after a program's last line does not count: make_starter_pack_v7.py compares the same way, and\n", where='build pack name')
    s = rep(s, "    mine = [p for p in mine if re.match('^' + re.escape(k) + r'_(beta|v)[^_]+\\.txt$', os.path.basename(p))]\n",
            "    mine = [p for p in mine if re.match('^' + re.escape(k) + r'_beta_ver\\d\\d\\.txt$', os.path.basename(p))]\n", where='build bonus file')
    s = rep(s, "  'programs': {k: {'file': v[0], 'version': v[1], 'what': v[2], 'home': v[3],\n",
            "  'programs': {k: {'file': v[0], 'version': v[1], 'what': v[2], 'home': v[3], 'calc': CALC[k], 'older': OLDER[k],\n", where='build catalog programs')
    s = rep(s, "  'bonus': {k: {'file': v[1], 'version': BONUS_VER[k], 'what': v[2], 'home': v[3], 'files': [v[1]],\n",
            "  'bonus': {k: {'file': v[1], 'version': BONUS_VER[k], 'what': v[2], 'home': v[3], 'files': [v[1]], 'calc': CALC[k], 'older': OLDER[k],\n", where='build catalog bonus')
    s = rep(s, "  'loader': 'v2t',\n", "  'loader': 'v2u',\n", where='build loader name')
    s = rep(s, "t = open(os.path.join(HERE, 'loader_template_v2t.html'), encoding='utf-8').read()\n",
            "t = open(os.path.join(HERE, 'loader_template_v2u.html'), encoding='utf-8').read()\n", where='build template')
    s = rep(s, "<!-- Written by build_loader_v2t.py: sends", "<!-- Written by build_loader_v2u.py: sends", where='build redirect')
    s = rep(s, "DL_URL = SITE + 'data-loader/' + os.path.basename(_dl[-1])\n",
            "DL_URL = SITE + 'data-loader/' + os.path.basename(_dl[-1])\n"
            "# v2u: the Data Loader sends a student to tap DataLoad in the Program Catalog, by the name the catalog shows: that name\n"
            "# must be this pack's, or a student is sent to a name that is not there\n"
            "if CALC['DataLoad'] not in open(_dl[-1], encoding='utf-8').read():\n"
            "    sys.exit('STOP: %s does not name %s. Rebuild the Data Loader (data-loader/build_page_v*.py) and build this page again.'\n"
            "             % (os.path.basename(_dl[-1]), CALC['DataLoad']))\n", where='build data loader name')
    wr('prime-loader/build_loader_v2u.py', s)


def page(old, wr, rep):
    s = old('prime-loader/loader_template_v2t.html')
    s = rep(s, "/* PrimeLoader v2t (28 Nov 2026, round 22).  v2s's page with", V2U_PAGE_HEAD + "/* PrimeLoader v2t (28 Nov 2026, round 22).  v2s's page with", where='page head')

    # ---- the script ----
    s = rep(s, "const BOOKTOPS = NAMES.map(p => CAT.programs[p].file);       // every file or folder name the page can load\n",
            NAMES_JS + "const BOOKTOPS = NAMES.map(p => CAT.programs[p].file).concat(olderFiles(NAMES));       // every file or folder name the page can load, and the names of their older copies\n",
            where='page names')
    s = rep(s, "  $('nall').textContent = String(NAMES.length);\n", "  $('nall').textContent = String(NAMES.length);\n" + INIT_JS, where='page init')
    # what Load will do, said before it is clicked
    s = rep(s, "because all the <i>Statisticles</i> programs do not fit in a calculator\\'s memory at one time. Any programs of your own are left right where they are.';\n",
            "because all the <i>Statisticles</i> programs do not fit in a calculator\\'s memory at one time. Any programs of your own are left right where they are. An older copy of a program in your choice (' + OLDERDEF + ') is taken off as well, ' + WHYOLD + '.';\n",
            where='page effect cable')
    s = rep(s, "then More, then Delete. You can leave any programs of your own right where they are.';\n",
            "then More, then Delete. You can leave any programs of your own right where they are. If the catalog lists an older copy of a program you are loading (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.';\n",
            where='page effect kit')
    s = rep(s, "    else if (real) e = 'Programs already on your calculator stay there. All the <i>Statisticles</i> programs do not fit in a calculator\\'s memory at one time, so tick only a few.';\n",
            "    else if (real) e = 'Programs already on your calculator stay there. All the <i>Statisticles</i> programs do not fit in a calculator\\'s memory at one time, so tick only a few.' +\n"
            "      (usbOn && sel.some(p => PROGS[p].src) ? ' The one exception is an older copy of a program that goes down the cable (' + OLDERDEF + '), which is taken off, ' + WHYOLD + '.'\n"
            "                                            : ' If the catalog lists an older copy of a program you are loading (' + OLDERDEF + '), take the older copy off (in the calculator\\'s Program Catalog, tap its name, then More, then Delete), ' + WHYOLD + '.');\n",
            where='page effect real pick')
    s = rep(s, "    else if (!canWrite) e = 'Programs already on your calculator stay there.';\n",
            "    else if (!canWrite) e = 'Programs already on your calculator stay there. An older copy of a program you are loading (' + OLDERDEF + ') stays there too, and the steps below tell you how to take the older copy out, ' + WHYOLD + '.';\n",
            where='page effect manual')
    s = rep(s, "    else e = 'They are added: programs already on the calculator stay.';\n",
            "    else e = 'They are added: programs already on the calculator stay. The one exception is an older copy of a program being loaded (' + OLDERDEF + '), which is moved into a backup folder, ' + WHYOLD + '.';\n",
            where='page effect vc')
    # the names in step 3's fixed sentences
    s = rep(s, "  const listed = progs.length ? progs.join(', ') : '(choose your programs in step 2)';\n",
            "  const listed = progs.length ? progs.map(calcName).join(', ') : '(choose your programs in step 2)';      // v2u: as the Program Catalog shows them\n",
            where='page listed')
    # the Virtual Calculator: the older copies go into the backup with what is replaced
    s = rep(s, "await LoaderCore.planAdd(loc.calc, paths);\n", "await LoaderCore.planAdd(loc.calc, paths.concat(olderFiles(sel)));      // v2u: and the older copies of what is loaded\n", where='page planAdd')
    s = rep(s, "       (progs.length <= 8 ? 'Yours are: <b>' + esc(progs.join(', ')) + '</b>.' : 'Your programs are all listed there.') +\n",
            "       (progs.length <= 8 ? 'Yours are: <b>' + esc(progs.map(calcName).join(', ')) + '</b>.' : 'Your programs are all listed there.') + ' ' + LABELNOTE +\n", where='page done list')
    s = rep(s, "li('<b>CentralLimit</b> is an app: press <kbd>Apps</kbd>, move to CentralLimit without touching it, and tap <b>Start</b>. Then press <kbd>View</kbd> for its menu.');\n",
            "li('<b>CentralLimit</b> is an app: press <kbd>Apps</kbd>, move to ' + esc(calcName('CentralLimit')) + ' without touching it (its name is on two lines under its icon), and tap <b>Start</b>. Then press <kbd>View</kbd> for its menu.');\n",
            where='page done app')
    s = rep(s, "then run <b>DataLoad</b> to put the columns into its lists.');\n", "then run <b>' + esc(calcName(DATAPROG)) + '</b> to put the columns into its lists.');\n", where='page done data')
    s = rep(s, "  else r('The programs that were already on the calculator were left where they are.');\n"
               "  if (b.folder) r((off ? 'What was moved off, and any file that was replaced, is' : 'The files that were replaced are') + ' in <code>",
            "  else if (old.length) r('The programs that were already on the calculator were left where they are, except ' + (old.length === 1 ? 'an older copy' : 'the older copies') + ' of what was just loaded (' + esc(old.join(', ')) +\n"
            "                         '), which ' + (old.length === 1 ? 'was' : 'were') + ' moved into the backup, ' + WHYOLD + '.');\n"
            "  else r('The programs that were already on the calculator were left where they are.');\n"
            "  if (b.folder) r((off ? 'What was moved off, and any file that was replaced, is' : !old.length ? 'The files that were replaced are' :\n"
            "                   b.moved.length > old.length ? 'The files that were replaced, and the older ' + (old.length === 1 ? 'copy' : 'copies') + ', are' : old.length === 1 ? 'The older copy is' : 'The older copies are') + ' in <code>",
            where='page done report')
    s = rep(s, "  if (off) r('The book\\'s other programs were moved off, so that the calculator lists this chapter\\'s.",
            "  // v2u: which of the files that were moved are older copies of what was loaded\n"
            "  const oldSet = olderFiles(sel).map(x => x.toLowerCase()), old = b.moved.filter(n => oldSet.includes(n.toLowerCase()));\n"
            "  if (off) r('The book\\'s other programs were moved off, so that the calculator lists this chapter\\'s.", where='page done old')
    # the cable: the labeled name goes down it, and the older copies come off
    s = rep(s, "    const programs = names.map(n => ({ name: n, source: sourceOf(pf, n) }));\n",
            "    const programs = names.map(n => ({ name: calcName(n), source: sourceOf(pf, n) }));      // v2u: the name on the calculator carries the label\n", where='page cable programs')
    s = rep(s, "PrimeUSB.num(total) + ' characters: ' + names.join(', ') + '.'", "PrimeUSB.num(total) + ' characters: ' + programs.map(p => p.name).join(', ') + '.'", where='page cable chosen')
    s = rep(s, "    const off = takeOff();\n    const res = await PrimeUSB.load(link, programs, {\n      remove: off,\n",
            "    const off = takeOff();                                  // the book's programs that are not in this choice\n"
            "    // v2u: off the calculator go those programs, under their names of today and of before, and the older copies of the\n"
            "    // programs being sent.  A name that is not there costs nothing (prime_usb_v3d.js).\n"
            "    const res = await PrimeUSB.load(link, programs, {\n      remove: off.map(calcName).concat(olderNames(off), olderNames(names)),\n", where='page cable remove')
    s = rep(s, "    const done = res.done.length, first = names[done], f = res.failed;\n",
            "    const done = res.done.length, first = done < programs.length ? programs[done].name : undefined, f = res.failed;\n", where='page cable first')
    s = rep(s, "      usbDone(names, rest, res);\n", "      usbDone(names, rest, res, off.length > 0);\n", where='page cable done call')
    s = rep(s, "function usbDone(names, rest, res) {\n", "function usbDone(names, rest, res, madeRoom) {\n", where='page cable done def')
    s = rep(s, "     (names.length <= 8 ? 'Yours are: <b>' + esc(names.join(', ')) + '</b>.' : 'Your programs are all listed there.'));\n",
            "     (names.length <= 8 ? 'Yours are: <b>' + esc(names.map(calcName).join(', ')) + '</b>.' : 'Your programs are all listed there.') + ' ' + LABELNOTE);\n", where='page cable done list')
    s = rep(s, "  li('<span class=\"note\" style=\"color:inherit\">Occasionally a program will start on the Check screen,",
            "  li('Look in the catalog for an older copy of a program that was just sent (' + OLDERDEF + '). The page asked the calculator to take the older copies off, and if one is still listed, take it off yourself (tap its name, tap <b>More</b>, then <b>Delete</b>), ' + WHYOLD + '.');\n"
            "  li('<span class=\"note\" style=\"color:inherit\">Occasionally a program will start on the Check screen,", where='page cable done older step')
    s = rep(s, "  r(plural(names.length, 'program') + ' went down the cable' + (names.length <= 12 ? ': ' + esc(names.join(', ')) : '') + '.",
            "  r(plural(names.length, 'program') + ' went down the cable' + (names.length <= 12 ? ': ' + esc(names.map(calcName).join(', ')) : '') + '.", where='page cable report names')
    s = rep(s, "  if (res.removed && res.removed.length) r('To make room,", "  if (madeRoom) r('To make room,", where='page cable report room')
    s = rep(s, "  else r('The programs that were already on the calculator were left where they are. One with the same name as a program sent was replaced by it.');\n",
            "  else r('The programs that were already on the calculator were left where they are. One with the same name as a program sent was replaced by it.');\n"
            "  r('The page also asked the calculator to take off any older copy of a program that it sent (' + OLDERDEF + '), ' + WHYOLD + '.');\n",
            where='page cable report older')

    # ---- the fixed sentences ----
    s = rep(s, "If one of them has the same name as a program being loaded, it is replaced by this page's copy.</p>",
            "If one of them has the same name as a program being loaded, it is replaced by this page's copy. An older copy of a program being loaded (<span class=\"olderdef\"></span>) is moved out as well, <span class=\"whyold\"></span>.</p>",
            where='page what load does')
    s = rep(s, "Nothing is ever deleted, because whatever is replaced is kept in", "Nothing is ever deleted, because whatever is replaced or moved out is kept in", where='page nothing deleted')
    s = rep(s, "the new ones are the up-to-date programs. A window showing the folder may pop up afterwards; you can close it.</p></li>",
            "the new ones are the up-to-date programs. A window showing the folder may pop up afterwards; you can close it.</p>\n"
            "        <p class=\"why\" id=\"manualolder\">If you loaded these programs before, the <b>Prime</b> folder may still hold an older copy of one of them, which is <span class=\"olderdef\"></span>: <code class=\"exold\">AnovaLab.hpprgm</code> beside the new <code class=\"exnew\">AnovaLab_beta_ver01.hpprgm</code>, for example, or the folder <code class=\"appold\">CentralLimit.hpappdir</code> beside the new <code class=\"appdir\">CentralLimit_beta_ver01.hpappdir</code>. Delete each older copy from the <b>Prime</b> folder (click the older copy once, and then press the <kbd>Delete</kbd> key), <span class=\"whyold\"></span>.</p></li>",
            where='page manual older')
    s = rep(s, "Your programs are listed there: <b id=\"manualprogs\">…</b>. Tap the one you want,",
            "Your programs are listed there: <b id=\"manualprogs\">…</b>. <span class=\"labelnote\"></span> Tap the one you want,", where='page manual label')
    s = rep(s, "move to CentralLimit without touching it, and tap <b>Start</b>, and then press <kbd>View</kbd> to see its menu.",
            "move to <span class=\"appcalc\">CentralLimit</span> without touching it (its name is on two lines under its icon), and tap <b>Start</b>, and then press <kbd>View</kbd> to see its menu.",
            count=2, where='page app sentences')
    s = rep(s, "then run <b>DataLoad</b> to put the columns into its lists.</p></li>", "then run <b class=\"datacalc\">DataLoad</b> to put the columns into its lists.</p></li>", where='page manual data')
    s = rep(s, "then run <b>DataLoad</b> to put its columns into the lists.", "then run <b class=\"datacalc\">DataLoad</b> to put its columns into the lists.", where='page real data')
    s = rep(s, "<code>CentralLimit.hpappdir</code>", "<code class=\"appdir\">CentralLimit.hpappdir</code>", where='page app folder')
    s = rep(s, "Your programs are listed: <b id=\"realprogs\">…</b>. Tap one, then tap <b>Run</b>.",
            "Your programs are listed: <b id=\"realprogs\">…</b>. <span class=\"labelnote\"></span> Tap one, then tap <b>Run</b>.", where='page real label')
    s = rep(s, "to take a program off, open the Program Catalog, tap its name, tap <b>More</b>, then <b>Delete</b>.</p>",
            "to take a program off, open the Program Catalog, tap its name, tap <b>More</b>, then <b>Delete</b>. If the catalog lists an older copy of a program you just loaded (<span class=\"olderdef\"></span>), take the older copy off in the same way, <span class=\"whyold\"></span>.</p>",
            where='page kit older')
    s = rep(s, "a program that has the same name as one being sent is replaced by this page's copy.</p>",
            "a program that has the same name as one being sent is replaced by this page's copy. An older copy of a program being sent (<span class=\"olderdef\"></span>) is taken off as well, <span class=\"whyold\"></span>.</p>",
            where='page what send does')
    s = rep(s, "<p>If you typed the program's name in the calculator's Home screen instead, type it exactly as listed, capitals included (for example <code>TTESTLABG</code>). Tapping it in the program list is easier.</p>",
            "<p>If you typed the program's name in the calculator's Home screen instead, tapping the program in the Program Catalog and then tapping <b>Run</b> is easier, because the name to type in Home is not the catalog's name: the Home name has no version label, and its capitals can differ, so that <code class=\"excat\">TTestLabG_beta_ver01</code> in the catalog is <code class=\"exhome\">TTESTLABG</code> in Home.</p>",
            where='page help home name')
    s = rep(s, "To get a program back, choose its Sample in step 2 and send that Sample again. A program of your own is never taken off the calculator.</p>",
            "To get a program back, choose its Sample in step 2 and send that Sample again. A program of your own is never taken off the calculator. An older copy of a program that was sent (<span class=\"olderdef\"></span>) is taken off too, because the new copy takes its place.</p>",
            where='page help gone real')
    s = rep(s, "loading never deletes a program. One that it replaced is in <code>", "loading never deletes a program. One that it replaced, or an older copy that it moved out, is in <code>", where='page help gone vc')
    wr('prime-loader/loader_template_v2u.html', s)


def main(old, wr, rep, git_rm, N):
    n0 = N[0]
    build(old, wr, rep)
    n1 = N[0]
    page(old, wr, rep)
    n2 = N[0]
    import make_loader_test_r23
    make_loader_test_r23.main(old, wr, rep)
    for p in ('prime-loader/build_loader_v2t.py', 'prime-loader/loader_template_v2t.html', 'prime-loader/tests/test_loader_v2t.js',
              'prime-loader/tests/test_loader_v2t_output.txt', 'prime-loader/PrimeLoader_v2t.html'):
        git_rm(p)
    print('prime-loader: build_loader_v2u.py (%d replacements), loader_template_v2u.html (%d), tests/test_loader_v2u.js (%d); '
          'the v2t files removed' % (n1 - n0, n2 - n1, N[0] - n2))
