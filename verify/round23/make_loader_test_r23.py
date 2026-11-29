#!/usr/bin/env python3
"""make_loader_test_r23.py -- Round 23 (28 Nov 2026): prime-loader/tests/test_loader_v2u.js from test_loader_v2t.js, by
exact replacements (each found the number of times it says).  Called by make_loader_r23.py.

Every check of v2t's is kept.  Where a check read a program's name off the calculator, its folder or the cable, the
name is now the labeled one (CN(n), the catalog's `calc`; F(n), its file); where it read the page's own lists, the
name is the book's, as before.  New checks, each a slip or a state that the label brings with it:
  - the Virtual Calculator: the mock folder's old ChiTable and old app are OLDER COPIES now (other names than the new
    files), and the page moves them into the backup and says so; an older copy of a program ticked by itself is moved,
    and an older copy of a program that is NOT being loaded stays;
  - the cable: what is taken off is counted and read name by name (the other programs under both of their names, the
    older copies of the programs sent, nothing of the student's own); older copies seeded on the pretend calculator
    are gone afterwards; programs ticked one by one take off only the older copies of themselves; the bonus's older
    copy goes only when the bonus is sent;
  - the Kit's and Firefox's steps name the programs as the Program Catalog shows them and say how to take an older
    copy out by hand; the label is explained wherever the page sends a student to the catalog.
"""

HEAD = '''// v2u (28 Nov 2026, round 23): THE LABEL.  test_loader_v2t.js with the labeled names: a program's file in the pack, its
// name down the cable and its name wherever the page sends a student to the Program Catalog end in _beta_verNN (CN(n)
// and F(n) below), and the page's own lists keep the book's names.  With the version in the name a new version no
// longer replaces the old one by itself, so the checks of the OLDER COPIES are new: the mock folder's old ChiTable and
// old app, which v2t's page replaced, now have other names than the new files, and the page moves them into the
// backup; on the pretend calculator the older copy of a program sent is taken off, and so are the other programs of
// the book under both of their names, and nothing of the student's own.  The cable's counted numbers are new, because
// each name is 11 characters longer and each program has seven lines more in its header: the 30 programs that travel
// by cable are 4,112,451 characters, 130,597 reports of a G1 and 8,058 of a G2 (README, v2u).  Starter pack v30.
// verify/round23/make_loader_test_r23.py made this file from v2t's.
'''

EARLY = '''  // v2u: a program's name on the calculator (the catalog's `calc`) and its file or folder there
  const CAT0 = await page.evaluate(() => CAT);
  const CN = n => (CAT0.programs[n] || CAT0.bonus[n]).calc, F = n => (CAT0.programs[n] || CAT0.bonus[n]).file;
  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';
  const WHYOLD = 'because two copies of one program can get in each other\\'s way on a calculator';
  const LABELNOTE = 'Each name ends in a version label (_beta_ver01 is the first version), so that you can always see which version of a program you have, and the book simply leaves the label off.';
  const EFFECT_VC = 'They are added: programs already on the calculator stay. The one exception is an older copy of a program being loaded (' + OLDERDEF + '), which is moved into a backup folder, ' + WHYOLD + '.';
  check('v2u, the label: every program, the app and the bonus has a name for the calculator, <Name>_beta_verNN, which is its file\\'s name in the pack; its older names begin with the plain name; and the page\\'s own names are the book\\'s',
        names.every(n => new RegExp('^' + n + '_beta_ver\\\\d\\\\d$').test(CN(n)) && F(n) === CN(n) + (n === 'CentralLimit' ? '.hpappdir' : '.hpprgm') && CAT0.programs[n].older[0] === n &&
                         CAT0.programs[n].older.length === Number(CN(n).slice(-2)) && CAT0.programs[n].files.every(f => f.split('/')[0] === F(n))) &&
        Object.keys(CAT0.bonus).every(n => new RegExp('^' + n + '_beta_ver\\\\d\\\\d$').test(CN(n)) && F(n) === CN(n) + '.hpprgm' && CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v2u',
        JSON.stringify(names.map(n => [CN(n), CAT0.programs[n].older])).slice(0, 300));
'''

PART5B = '''
  // ---- 5b (v2u). an older copy of a program ticked by itself is moved into the backup; an older copy of a program
  // that is NOT being loaded stays where it is ----
  await page.reload();
  const seed = (name, bytes) => page.evaluate(async a => {
    const r = await navigator.storage.getDirectory();
    const d = await (await (await r.getDirectoryHandle('HP Prime')).getDirectoryHandle('Calculators')).getDirectoryHandle('Prime');
    const w = await (await d.getFileHandle(a[0], { create: true })).createWritable();
    await w.write(new Uint8Array(a[1])); await w.close();
  }, [name, bytes]);
  await seed('Norm3.hpprgm', [77, 78]);                 // Norm3 as a Loader before this one named it
  await seed('NormExplorer.hpprgm', [79]);              // and an older copy of a program that will not be ticked
  await page.locator('#more > summary').click();
  await page.check('#w_pick');
  await page.check('#p_Norm3');
  const nb5 = folders(t);
  await page.click('#load');
  t = await loaded();
  {
    const f5 = folders(t).filter(f => !nb5.includes(f)), rep5 = await page.textContent('#report'), nx5 = await page.textContent('#nextsteps');
    check('v2u, an older copy of a program ticked by itself (Norm3.hpprgm beside ' + F('Norm3') + '): the older copy is in a new backup folder byte for byte, with the file that was replaced, and is no longer on the calculator; the new one is the pack\\'s',
          f5.length === 1 && JSON.stringify(inBackup(t, f5[0])) === JSON.stringify(['Norm3.hpprgm', F('Norm3')].sort()) && small(t['HP Prime/Loader backups/' + f5[0] + '/Norm3.hpprgm']) === '[77,78]' &&
          !(C + 'Norm3.hpprgm' in t) && same(t[C + F('Norm3')], packFile(F('Norm3'))), f5.length && inBackup(t, f5[0]));
    check('... an older copy of a program that was NOT loaded (NormExplorer.hpprgm) stays where it is, and so does the student\\'s own program',
          small(t[C + 'NormExplorer.hpprgm']) === '[79]' && small(t[C + 'OldHomework.hpprgm']) === '[11,12,13]' && JSON.stringify(onCalc(t)) === JSON.stringify(ALLCALC.concat(['NormExplorer.hpprgm']).sort()), onCalc(t));
    check('... the report says which file was the older copy, why it was moved, and where both files are',
          rep5.includes('The programs that were already on the calculator were left where they are, except an older copy of what was just loaded (Norm3.hpprgm), which was moved into the backup, ' + WHYOLD + '.') &&
          /The files that were replaced, and the older copy, are in Documents\\\\HP Prime\\\\Loader backups\\\\/.test(rep5) && /not deleted/.test(rep5), rep5);
    check('... and the next steps name the program as the Program Catalog shows it, ' + CN('Norm3') + ', and say what the label is', nx5.includes('Yours are: ' + CN('Norm3') + '. ' + LABELNOTE), nx5);
  }
  await strip(['NormExplorer.hpprgm']);
'''

ROOM = '''  {
    // v2u: what the page takes off before a Sample goes on, read name by name from the details
    const line = st.log.split('\\n').find(l => /Making room: /.test(l)) || '', room = line.replace(/^.*\\): /, '').replace(/\\.$/, '').split(', ');
    const cable = Object.keys(CATALOG.programs).filter(n => CATALOG.programs[n].src), others = cable.filter(n => !ch12.includes(n));
    check('v2u, the cable, what is taken off before Chapters 1–3 goes on (' + room.length + ' names): each other program of the book under its name of today and its older name, the older copy of each program being sent, ' +
          'never the name being sent, never the app, the bonus or anything else',
          new RegExp('Making room: taking off the book\\'s programs that are not in this choice, if they are there \\\\(' + (60 - ch12.length) + '\\\\): ').test(st.log) && room.length === 60 - ch12.length && cable.length === 30 &&
          others.every(n => room.includes(CN(n)) && room.includes(n)) && ch12.every(n => room.includes(n) && !room.includes(CN(n))) &&
          room.every(x => cable.includes(x) || cable.map(CN).includes(x)) && new Set(room).size === room.length, line.slice(0, 400));
  }
'''

PICK = '''  // v2u: programs ticked one by one, by the cable: the older copy of each program sent is taken off, and nothing else
  u = await usbPage({});
  await u.p.check('#t_real');
  await u.p.click('#more > summary'); await u.p.check('#w_pick'); await u.p.check('#p_Norm3'); await u.p.check('#p_ChiTable');
  await u.p.evaluate(() => { const m = window.__prime.programs; m.MyOwn = 'EXPORT MyOwn()\\nBEGIN\\nEND;'; m.Norm3 = 'OLD NORM3'; m.BayesTree = 'OLD BAYESTREE'; });
  check('v2u, programs ticked one by one for a real HP Prime where the cable works: the page says that what is there stays, but for an older copy of a program that goes down the cable',
        (await u.p.textContent('#effect')) === 'Programs already on your calculator stay there. All the Statisticles programs do not fit in a calculator\\'s memory at one time, so tick only a few. ' +
        'The one exception is an older copy of a program that goes down the cable (' + OLDERDEF + '), which is taken off, ' + WHYOLD + '.', await u.p.textContent('#effect'));
  await u.p.click('#usbsend'); await usbEnd(u.p);
  st = await state(u.p); got = await prime(u.p);
  {
    const line = st.log.split('\\n').find(l => /Making room: /.test(l)) || '';
    check('... sent: the two programs are on the calculator under their labeled names, the older copy of one of them (Norm3) is gone, an older copy of a program that was not ticked (BayesTree) and the student\\'s own program are still there; ' +
          'two deletes were sent, for the two older names; and the page says what stayed and what it asked the calculator to take off',
          st.done && st.list.join() === ['ChiTable', 'Norm3'].map(n => 'ok:' + CN(n)).join() && got.programs[CN('Norm3')] === packSource('Norm3') && got.programs[CN('ChiTable')] === packSource('ChiTable') &&
          !('Norm3' in got.programs) && got.programs.BayesTree === 'OLD BAYESTREE' && got.programs.MyOwn === 'EXPORT MyOwn()\\nBEGIN\\nEND;' && Object.keys(got.programs).length === 4 &&
          /if they are there \\(2\\): ChiTable, Norm3\\.$/.test(line) && st.report[1] === 'The programs that were already on the calculator were left where they are. One with the same name as a program sent was replaced by it.' &&
          st.report[2] === 'The page also asked the calculator to take off any older copy of a program that it sent (' + OLDERDEF + '), ' + WHYOLD + '.' &&
          st.next[1].includes('Yours are: ' + CN('ChiTable') + ', ' + CN('Norm3') + '. ' + LABELNOTE), JSON.stringify([st.list, Object.keys(got.programs), line, st.report, st.next[1]]));
    check('... no errors in the page', u.errs.length === 0, u.errs);
  }
'''


def main(old, wr, rep):
    s = old('prime-loader/tests/test_loader_v2t.js')
    R = lambda a, b, n=1, w='': rep(s, a, b, count=n, where='test ' + w)

    # ---- the head ----
    s = R("// test_loader_v2t.js -- drives PrimeLoader_v2t.html in Chromium", "// test_loader_v2u.js -- drives PrimeLoader_v2u.html in Chromium", w='head 1')
    s = R("node tests/test_loader_v2t.js PrimeLoader_v2t.html PACK.zip\n//\n", "node tests/test_loader_v2u.js PrimeLoader_v2u.html PACK.zip\n//\n" + HEAD, w='head 2')

    # ---- the Virtual Calculator ----
    s = R("  const steps = async p => p.$$eval('.step:not([hidden]) > h2', e => e.map(x => x.textContent.trim()));\n",
          EARLY + "  const steps = async p => p.$$eval('.step:not([hidden]) > h2', e => e.map(x => x.textContent.trim()));\n", w='early')
    s = R("'They are added: programs already on the calculator stay.'", "EFFECT_VC", 4, 'effect vc')
    s = R("  const APP = ['CentralLimit.hpappdir/CentralLimit.hpapp', 'CentralLimit.hpappdir/CentralLimit.hpappnote', 'CentralLimit.hpappdir/CentralLimit.hpappprgm'];\n",
          "  const APPDIR = F('CentralLimit'), APP = fs.readdirSync(path.join(tmp, 'Copy these into Prime', APPDIR)).map(f => APPDIR + '/' + f).sort();      // v2u: the app's folder carries the label, and so do its three files\n", w='app')
    s = R("packPrg.length === 30 && packPrg.every(n => same(t[C + n], packFile(n))) && APP.every(n => same(t[C + n], packFile(n))) &&\n"
          "        Object.keys(t).filter(k => k.startsWith(C + 'CentralLimit.hpappdir/')).length === 3);",
          "packPrg.length === 30 && packPrg.every(n => same(t[C + n], packFile(n))) && APP.length === 3 && APP.every(n => same(t[C + n], packFile(n))) &&\n"
          "        Object.keys(t).filter(k => k.startsWith(C + APPDIR + '/')).length === 3 && JSON.stringify(packPrg) === JSON.stringify(names.filter(n => n !== 'CentralLimit').map(F).sort()));", w='all programs')
    s = R("  check('the backup holds exactly what was replaced, byte for byte: the old ChiTable and the old app',\n",
          "  check('the backup holds exactly the older copies, byte for byte: the old ChiTable and the old app, which a Loader before this one named without a label, and neither is on the calculator any more',\n"
          "        !(C + 'ChiTable.hpprgm' in t) && !Object.keys(t).some(k => k.startsWith(C + 'CentralLimit.hpappdir/')) &&\n", w='backup older')
    s = R("  check('next steps: the Program Catalog, and CentralLimit as an app', /Your programs are all listed there/.test(nx) && /CentralLimit is an app/.test(nx), nx);\n",
          "  check('next steps: the Program Catalog, what the label at the end of each name is, and CentralLimit as an app, by the name that stands under its icon',\n"
          "        nx.includes('Your programs are all listed there. ' + LABELNOTE) && /CentralLimit is an app/.test(nx) && nx.includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'), nx);\n", w='next steps')
    s = R("  check('the report: 33 files, the programs already there left, the replaced files in the backup and not deleted', /^33 files went onto the calculator, and each was read back and checked\\./.test(rep) &&\n"
          "        /already on the calculator were left where they are/.test(rep) && /The files that were replaced are in Documents\\\\HP Prime\\\\Loader backups\\\\/.test(rep) && /not deleted/.test(rep), rep);\n",
          "  check('the report: 33 files, the programs already there left but for the two older copies, which are named, in the backup and not deleted', /^33 files went onto the calculator, and each was read back and checked\\./.test(rep) &&\n"
          "        /The programs that were already on the calculator were left where they are, except the older copies of what was just loaded \\((CentralLimit\\.hpappdir, ChiTable\\.hpprgm|ChiTable\\.hpprgm, CentralLimit\\.hpappdir)\\), which were moved into the backup, because two copies of one program can get in each other's way on a calculator\\./.test(rep) &&\n"
          "        /The older copies are in Documents\\\\HP Prime\\\\Loader backups\\\\/.test(rep) && /not deleted/.test(rep), rep);\n", w='report')
    s = R("  check('next steps: CentralLimit is an app; the data and DataLoad', /CentralLimit is an app/.test(nx) && /Statistics 1Var/.test(nx), nx);\n",
          "  check('next steps: CentralLimit is an app; the data and DataLoad, by its name in the Program Catalog', /CentralLimit is an app/.test(nx) && /Statistics 1Var/.test(nx) && nx.includes('then run ' + CN('DataLoad') + ' to put the columns into its lists.'), nx);\n", w='next data')
    s = R("  await strip(['ChiTable.hpprgm', 'Norm3.hpprgm']);\n", "  await strip([F('ChiTable'), F('Norm3')]);\n", 2, 'strip')
    s = R("same(t[C + 'ChiTable.hpprgm'], packFile('ChiTable.hpprgm')) && same(t[C + 'Norm3.hpprgm'], packFile('Norm3.hpprgm')) &&\n        !(await page.isDisabled('#load'))",
          "same(t[C + F('ChiTable')], packFile(F('ChiTable'))) && same(t[C + F('Norm3')], packFile(F('Norm3'))) &&\n        !(await page.isDisabled('#load'))", w='4b files')
    s = R("same(t[C + 'ChiTable.hpprgm'], packFile('ChiTable.hpprgm')) &&\n        same(t[C + 'Norm3.hpprgm'], packFile('Norm3.hpprgm')) && APP.every",
          "same(t[C + F('ChiTable')], packFile(F('ChiTable'))) &&\n        same(t[C + F('Norm3')], packFile(F('Norm3'))) && APP.every", w='5 files')
    s = R("\n  // ---- 6. a data file on its own: it is added, with DataLoad ----\n", PART5B + "\n  // ---- 6. a data file on its own: it is added, with DataLoad ----\n", w='5b')
    s = R("same(t[C + 'DataLoad.hpprgm'], packFile('DataLoad.hpprgm'))", "same(t[C + F('DataLoad')], packFile(F('DataLoad')))", 2, 'dataload files')
    s = R("same(t[C + 'AnovaLab.hpprgm'], packFile('AnovaLab.hpprgm'))", "same(t[C + F('AnovaLab')], packFile(F('AnovaLab')))", w='anovalab file')

    # ---- a real HP Prime by the Kit ----
    s = R("then More, then Delete. You can leave any programs of your own right where they are.', await page.textContent('#effect'));",
          "then More, then Delete. You can leave any programs of your own right where they are. If the catalog lists an older copy of a program you are loading (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.', await page.textContent('#effect'));", w='kit effect')
    s = R("        await page.isVisible('#realapp2') && /press Apps/.test(await page.textContent('#realapp2')));\n",
          "        await page.isVisible('#realapp2') && /press Apps/.test(await page.textContent('#realapp2')) &&\n"
          "        (await page.textContent('#realapp')).includes('so it is a folder: ' + F('CentralLimit') + '.') && (await page.textContent('#realapp2')).includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'),\n"
          "        await page.textContent('#realapp'));\n", w='kit app')
    s = R("(await page.textContent('#realprogs')) === 'ChiTable, DataLoad, FitCheck, PowerViz, ResampLab, TDist3D, TestChooser, TTestLabG' &&",
          "(await page.textContent('#realprogs')) === ['ChiTable', 'DataLoad', 'FitCheck', 'PowerViz', 'ResampLab', 'TDist3D', 'TestChooser', 'TTestLabG'].map(CN).join(', ') &&", w='realprogs')
    s = R("  [dl] = await Promise.all([page.waitForEvent('download'), page.click('#download3')]);\n  const zc = path.join(tmp, 'c10.zip');",
          "  check('v2u, the Kit\\'s steps: the last one says what the label at the end of each name is, and the paragraph under the steps says how to take an older copy of a program off by hand, and why',\n"
          "        (await page.textContent('#kitroute ol.steps > li:last-child')).includes('Your programs are listed: ' + (await page.textContent('#realprogs')) + '. ' + LABELNOTE + ' Tap one, then tap Run.') &&\n"
          "        (await page.textContent('#kitroute')).includes('If the catalog lists an older copy of a program you just loaded (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.'),\n"
          "        await page.textContent('#kitroute ol.steps > li:last-child'));\n"
          "  [dl] = await Promise.all([page.waitForEvent('download'), page.click('#download3')]);\n  const zc = path.join(tmp, 'c10.zip');", w='kit label')
    s = R("&& /DataLoad/.test(await page.textContent('#realprogs')) &&", "&& (await page.textContent('#realprogs')).split(', ').includes(CN('DataLoad')) && (await page.textContent('#realdata')).includes('then run ' + CN('DataLoad') + ' to put its columns into the lists.') &&", w='kit dataload')
    s = R("        /On the Virtual Calculator: loading never deletes a program\\./.test(await page.textContent('.help')) &&",
          "        /On the Virtual Calculator: loading never deletes a program\\. One that it replaced, or an older copy that it moved out, is in Documents\\\\HP Prime\\\\Loader backups/.test(await page.textContent('.help')) &&\n"
          "        (await page.textContent('.help')).includes('An older copy of a program that was sent (' + OLDERDEF + ') is taken off too, because the new copy takes its place.') &&", w='help gone')
    s = R("    check('v2t: wherever the page tells the student", "    check('v2u, the help: a student who typed a name in Home is told that the Home name is not the catalog\\'s name, with one program under both names',\n"
          "          src.includes('<code class=\"excat\">') && (await page.textContent('.help')).includes('so that ' + CN('TTestLabG') + ' in the catalog is ' + CAT0.programs.TTestLabG.home + ' in Home.') && CAT0.programs.TTestLabG.home === 'TTESTLABG' &&\n"
          "          !/exactly as listed/.test(await page.textContent('.help')), (await page.textContent('.help')).match(/If you typed[^.]*\\.[^.]*\\./));\n"
          "    check('v2t: wherever the page tells the student", w='help home')
    s = R("/PrimeLoader_v2t\\.html\\?data=1$/", "/PrimeLoader_v2u\\.html\\?data=1$/", w='index 1')
    s = R("content=\"0; url=PrimeLoader_v2t\\.html\"", "content=\"0; url=PrimeLoader_v2u\\.html\"", w='index 2')

    # ---- Firefox ----
    s = R("        (await p2.textContent('#effect')) === 'Programs already on your calculator stay there.');\n",
          "        (await p2.textContent('#effect')) === 'Programs already on your calculator stay there. An older copy of a program you are loading (' + OLDERDEF + ') stays there too, and the steps below tell you how to take the older copy out, ' + WHYOLD + '.');\n"
          "  check('v2u, Firefox\\'s steps: the programs are named as the Program Catalog shows them, the label is explained, and the step that unpacks says how to take an older copy out of the folder, with one program under both file names',\n"
          "        (await p2.textContent('#manualprogs')) === names.filter(n => CAT0.programs[n].home).map(CN).join(', ') && (await p2.textContent('#step3manual ol.steps > li:last-child')).includes(LABELNOTE) &&\n"
          "        (await p2.textContent('#manualolder')) === 'If you loaded these programs before, the Prime folder may still hold an older copy of one of them, which is ' + OLDERDEF + ': AnovaLab.hpprgm beside the new ' + F('AnovaLab') +\n"
          "        ', for example, or the folder CentralLimit.hpappdir beside the new ' + F('CentralLimit') + '. Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder'),\n"
          "        await p2.textContent('#manualolder'));\n", w='firefox')
    s = R("  check('Firefox: the app note shows, since all the programs include the app', await p2.isVisible('#manualapp'));\n",
          "  check('Firefox: the app note shows, since all the programs include the app, and names the app as the Application Library shows it', await p2.isVisible('#manualapp') &&\n"
          "        (await p2.textContent('#manualapp')).includes('move to ' + CN('CentralLimit') + ' without touching it (its name is on two lines under its icon)'), await p2.textContent('#manualapp'));\n", w='firefox app')
    s = R("  check('Firefox: the data note shows when data is picked', await p2.isVisible('#manualdata'), await p2.textContent('#manualprogs'));\n",
          "  check('Firefox: the data note shows when data is picked, and names DataLoad as the Program Catalog shows it', await p2.isVisible('#manualdata') &&\n"
          "        (await p2.textContent('#manualdata')).includes('then run ' + CN('DataLoad') + ' to put the columns into its lists.'), await p2.textContent('#manualdata'));\n", w='firefox data')

    # ---- the cable ----
    s = R(".map(n => 'ok:' + n)", ".map(n => 'ok:' + CN(n))", 5, 'cable list')
    s = R("got.programs[n]", "got.programs[CN(n)]", 9, 'cable got')
    s = R("m.programs[n] === packSource(n)", "m.programs[CN(n)] === packSource(n)", w='cable groups got')
    s = R("JSON.stringify(Object.keys(m.programs).sort()) === JSON.stringify(want.concat(['MyOwn']).sort())", "JSON.stringify(Object.keys(m.programs).sort()) === JSON.stringify(want.map(CN).concat(['MyOwn']).sort())", w='cable groups keys')
    s = R("        st.next.length === 4 && st.next[0] === 'Unplug the cable from the calculator, because a calculator runs slowly while it is plugged into a computer.' &&\n"
          "        /Shift, then Program/.test(st.next[1]) && ch12.every(n => st.next[1].includes(n)) && /tap Run/.test(st.next[2]) && /^Occasionally",
          "        st.next.length === 5 && st.next[0] === 'Unplug the cable from the calculator, because a calculator runs slowly while it is plugged into a computer.' &&\n"
          "        /Shift, then Program/.test(st.next[1]) && st.next[1].includes('Yours are: ' + ch12.map(CN).join(', ') + '. ' + LABELNOTE) && /tap Run/.test(st.next[2]) &&\n"
          "        st.next[3] === 'Look in the catalog for an older copy of a program that was just sent (' + OLDERDEF + '). The page asked the calculator to take the older copies off, and if one is still listed, take it off yourself (tap its name, tap More, then Delete), ' + WHYOLD + '.' && /^Occasionally", w='cable next')
    s = R("we're working on it\\.$/.test(st.next[3]) &&\n        /went down the cable/.test(st.report[0]) &&",
          "we're working on it\\.$/.test(st.next[4]) &&\n        st.report[0].includes(' programs went down the cable: ' + ch12.map(CN).join(', ') + '. ') &&", w='cable report 0')
    s = R("choose that Sample in step 2 and click Send again\\.$/.test(st.report[1]) && /^It took \\d+(\\.\\d)? seconds\\.$/.test(st.report[2]),\n",
          "choose that Sample in step 2 and click Send again\\.$/.test(st.report[1]) &&\n"
          "        st.report[2] === 'The page also asked the calculator to take off any older copy of a program that it sent (' + OLDERDEF + '), ' + WHYOLD + '.' && /^It took \\d+(\\.\\d)? seconds\\.$/.test(st.report[3]),\n", w='cable report 2')
    s = R("/^HP Prime Loader, v2t, straight down the cable\\. /", "/^HP Prime Loader, v2u, straight down the cable\\. /", w='cable log name')
    s = R("' programs, [\\\\d,]+ characters: ' + ch12.join(', ') + '\\\\.\\\\n').test(st.log)", "' programs, [\\\\d,]+ characters: ' + ch12.map(CN).join(', ') + '\\\\.\\\\n').test(st.log)", w='cable log chosen')
    s = R("ch12.every(n => new RegExp('\\\\n +\\\\d+\\\\.\\\\d\\\\d  ' + n + ': [\\\\d,]+ characters\\\\.\\\\n').test(st.log))", "ch12.every(n => new RegExp('\\\\n +\\\\d+\\\\.\\\\d\\\\d  ' + CN(n) + ': [\\\\d,]+ characters\\\\.\\\\n').test(st.log))", w='cable log lines')
    s = R("  await u.p.click('#usbdetails > summary');\n  const [dlLog] =", ROOM + "  await u.p.click('#usbdetails > summary');\n  const [dlLog] =", w='cable room')
    s = R("  await u.p.evaluate(() => { window.__prime.programs.MyOwn = 'EXPORT MyOwn()\\nBEGIN\\nEND;'; });\n  await u.p.selectOption('#group', 'a1');\n",
          "  // (v2u: and two older copies, one of the program about to be sent and one of a program of another Sample)\n"
          "  await u.p.evaluate(() => { window.__prime.programs.MyOwn = 'EXPORT MyOwn()\\nBEGIN\\nEND;'; window.__prime.programs.EpiStats = 'OLD EPISTATS'; window.__prime.programs.Norm3 = 'OLD NORM3'; });\n"
          "  await u.p.selectOption('#group', 'a1');\n", w='cable seed older')
    s = R("Any programs of your own are left right where they are.' &&\n        (await u.p.locator('#effect i').allTextContents()).join() === 'Statisticles,Statisticles'",
          "Any programs of your own are left right where they are. An older copy of a program in your choice (' + OLDERDEF + ') is taken off as well, ' + WHYOLD + '.' &&\n"
          "        (await u.p.locator('#effect i').allTextContents()).join() === 'Statisticles,Statisticles'", w='cable effect')
    s = R("ch12.every(n => !(n in got.programs)) &&", "ch12.every(n => !(CN(n) in got.programs) && !(n in got.programs)) && !('EpiStats' in got.programs) && !('Norm3' in got.programs) &&", w='cable second group')
    s = R("if they are there \\\\(' + (30 - ch5.length) + '\\\\): ')", "if they are there \\\\(' + (60 - ch5.length) + '\\\\): ')", w='cable deletes')
    s = R("st.next.length === 5 && /^Unplug the cable/.test(st.next[0]) && st.next[3] === 'EpiStats shows a list of two names when you run it, and the one to choose is the first, EpiStats.' && /^Occasionally a program will start on the Check screen/.test(st.next[4]) &&",
          "st.next.length === 6 && /^Unplug the cable/.test(st.next[0]) && st.next[3] === 'EpiStats shows a list of two names when you run it, and the one to choose is the first, EpiStats.' && /^Look in the catalog for an older copy of a program that was just sent/.test(st.next[4]) && /^Occasionally a program will start on the Check screen/.test(st.next[5]) &&", w='cable epistats')
    s = R("'^Giving the calculator [23] seconds to get ' + ch12[k] + ' ready", "'^Giving the calculator [23] seconds to get ' + CN(ch12[k]) + ' ready", w='cable rests')
    s = R("'\\\\(' + ch12[k] + ' was left alone for", "'\\\\(' + CN(ch12[k]) + ' was left alone for", w='cable left')
    s = R("list.reduce((s, n) => s + 1 + Math.ceil((10 + 2 * n.length + 2 * packSource(n).length - first) / each), 0);",
          "list.reduce((s, n) => s + 1 + Math.ceil((10 + 2 * CN(n).length + 2 * packSource(n).length - first) / each), 0);      // v2u: the name that travels carries the label", w='cable reports')
    s = R("the 30 programs that travel by cable are 4,091,012 characters, which would be 129,905 reports of a G1 and 8,012 of a G2;",
          "the 30 programs that travel by cable are 4,112,451 characters, which would be 130,597 reports of a G1 and 8,058 of a G2;", w='cable counted words')
    s = R("chars30 === 4091012 && reportsOf(names30, 55, 63) === 129905 && reportsOf(names30, 1015, 1023) === 8012 &&",
          "chars30 === 4112451 && reportsOf(names30, 55, 63) === 130597 && reportsOf(names30, 1015, 1023) === 8058 &&", w='cable counted')
    s = R("[chars30, CATALOG.groups.map(g => g.chars)].join(' '));", "[chars30, reportsOf(names30, 55, 63), reportsOf(names30, 1015, 1023), CATALOG.groups.map(g => g.chars)].join(' '));", w='cable counted detail')
    s = R("  u = await usbPage({ drop: [ch12[1]] });\n", "  u = await usbPage({ drop: [CN(ch12[1])] });\n", w='cable drop')
    s = R("st.failh === 'The download of ' + ch12[1] + ' did not verify'", "st.failh === 'The download of ' + CN(ch12[1]) + ' did not verify'", w='cable drop head')
    s = R("'ok:' + ch12[0]", "'ok:' + CN(ch12[0])", 4, 'cable ok first')
    s = R("'bad:' + ch12[1]", "'bad:' + CN(ch12[1])", 3, 'cable bad second')
    s = R("'bad:' + ch12[0]", "'bad:' + CN(ch12[0])", w='cable bad first')
    s = R("'bad:' + ch12[2]", "'bad:' + CN(ch12[2])", w='cable bad third')
    s = R("for ' + ch12[1] + ' and the programs after it\\\\.$'", "for ' + CN(ch12[1]) + ' and the programs after it\\\\.$'", w='cable drop todo')
    s = R("  const first12 = 1 + Math.ceil((10 + 2 * ch12[0].length + 2 * packSource(ch12[0]).length - 1015) / 1023);\n",
          "  const first12 = 1 + Math.ceil((10 + 2 * CN(ch12[0]).length + 2 * packSource(ch12[0]).length - 1015) / 1023);\n", w='cable first12')
    s = R("6 + (30 - ch12.length) + first12 + 2 + 30", "6 + (60 - ch12.length) + first12 + 2 + 30", 2, 'cable die at')
    s = R("new RegExp(ch12[1] + ' and the programs after it are not\\\\.').test(st.failp)", "new RegExp(CN(ch12[1]) + ' and the programs after it are not\\\\.').test(st.failp)", w='cable pulled')
    # the deletes come first, 0.3 s apart (prime_usb_v3d.js: nothing shorter was tried on a calculator), and there are 60 - c of
    # them now where there were 30 - c: the bound of 12 s on "within seconds" grows by what the 30 more take
    s = R("got.arrived.length === 1 && Date.now() - tS < 12000 && !st.sendOff", "got.arrived.length === 1 && Date.now() - tS < (60 - ch12.length) * 300 + 4200 && !st.sendOff", w='cable pulled time')
    s = R("the page says so within seconds (' + ((Date.now() - tS) / 1000).toFixed(1) +\n        ' s here), counts",
          "the page says so within seconds (' + ((Date.now() - tS) / 1000).toFixed(1) +\n        ' s here, of which the ' + (60 - ch12.length) + ' deletes that go before the programs take ' + ((60 - ch12.length) * 0.3).toFixed(1) + '), counts", w='cable pulled words')
    s = R("got.programs[ch12[0]] === packSource(ch12[0])", "got.programs[CN(ch12[0])] === packSource(ch12[0])", w='cable stop')
    s = R("  // nothing chosen yet\n  u = await usbPage({});\n", PICK + "  // nothing chosen yet\n  u = await usbPage({});\n", w='cable pick')
    s = R("new RegExp('It took ' + ch12[2] + ' in and kept only its name')", "new RegExp('It took ' + CN(ch12[2]) + ' in and kept only its name')", w='cable full 1')
    s = R("new RegExp('Tap ' + ch12[2] + ' \\\\(it shows 0 KB\\\\), tap More, then Delete\\\\.')", "new RegExp('Tap ' + CN(ch12[2]) + ' \\\\(it shows 0 KB\\\\), tap More, then Delete\\\\.')", w='cable full 2')
    s = R("new RegExp('NOT KEPT: the calculator took all of ' + ch12[2])", "new RegExp('NOT KEPT: the calculator took all of ' + CN(ch12[2]))", w='cable full 3')

    # ---- the bonus ----
    s = R("    const bonusFile = fs.readFileSync(path.join(tmp, 'Bonus (optional)', 'Sudoku.hpprgm'));\n    const B = CATALOG.bonus && CATALOG.bonus.Sudoku;\n",
          "    const B = CATALOG.bonus && CATALOG.bonus.Sudoku;\n    const bonusFile = fs.readFileSync(path.join(tmp, 'Bonus (optional)', B.file));      // v2u: Sudoku_beta_verNN.hpprgm\n", w='bonus file')
    s = R("/^Sudoku_beta[^_]+\\.txt$/", "/^Sudoku_beta_ver\\d\\d\\.txt$/", w='bonus source')
    s = R("B.files.length === 1 && B.files[0] === 'Sudoku.hpprgm' &&", "B.files.length === 1 && B.files[0] === B.file && /^Sudoku_beta_ver\\d\\d\\.hpprgm$/.test(B.file) && B.calc + '.hpprgm' === B.file && B.older[0] === 'Sudoku' &&", w='bonus catalog')
    s = R("    const had = (await readTree())[C + 'Sudoku.hpprgm'];\n", "    const had = (await readTree())[C + B.file];\n", w='bonus had')
    s = R("same(bt[C + 'Sudoku.hpprgm'], bonusFile)", "same(bt[C + B.file], bonusFile)", 2, 'bonus written')
    s = R("    await ub.p.check('#b_Sudoku');\n    const c1 =",
          "    await ub.p.check('#b_Sudoku');\n    await ub.p.evaluate(() => { window.__prime.programs.Sudoku = 'OLD SUDOKU'; });      // v2u: an older copy of the bonus, which goes when the bonus is sent\n    const c1 =", w='bonus seed 1')
    s = R("bgot.programs.Sudoku === bsrc && canon(bgot.programs.Sudoku) === exSrc &&", "bgot.programs[B.calc] === bsrc && canon(bgot.programs[B.calc]) === exSrc && !('Sudoku' in bgot.programs) &&", w='bonus cable 1')
    s = R("    await ub.p.uncheck('#b_Sudoku');\n", "    await ub.p.uncheck('#b_Sudoku');\n    await ub.p.evaluate(() => { window.__prime.programs.Sudoku = 'OLD SUDOKU'; });      // v2u: and one that stays, because the bonus is not sent this time\n", w='bonus seed 2')
    s = R("    check('bonus, cable: a later Sample without it leaves Sudoku on the calculator (the page never takes it off), while the Statisticles not in that Sample are taken off',\n"
          "          bst.done && bgot.programs.Sudoku === bsrc && c4.every(n => bgot.programs[CN(n)] === packSource(n)) &&\n"
          "          Object.keys(bgot.programs).filter(n => n !== 'Sudoku').every(n => c4.includes(n)), JSON.stringify(Object.keys(bgot.programs)));",
          "    check('bonus, cable: a later Sample without it leaves Sudoku on the calculator, under its labeled name and under an older name too (the page never takes the bonus off unless it is sending the bonus), while the Statisticles not in that Sample are taken off',\n"
          "          bst.done && bgot.programs[B.calc] === bsrc && bgot.programs.Sudoku === 'OLD SUDOKU' && c4.every(n => bgot.programs[CN(n)] === packSource(n)) &&\n"
          "          Object.keys(bgot.programs).filter(n => n !== B.calc && n !== 'Sudoku').every(n => c4.map(CN).includes(n)), JSON.stringify(Object.keys(bgot.programs)));", w='bonus later')
    assert 'v2t' not in s.split('// v2t (28 Nov 2026, round 22)')[1].split('const { chromium }')[1].replace("check('v2t: wherever", ''), 'a v2t left in the code'
    wr('prime-loader/tests/test_loader_v2u.js', s)
