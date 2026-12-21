#!/usr/bin/env python3
"""make_test_v3o.py -- round 98 (20 Dec 2026): prime-loader/tests/test_loader_v3o.js from test_loader_v3n.js.

Every check of v3n's test stays.  What changes:
  - the page's name and version (v3o);
  - CAT.renamed now also has the Math Lab FirstDigitLab_Claude's old name, BenfordLab_Claude, so the test's RENAMED has
    it, the check that a renamed program's older names end with its old names reads a lab's from CAT.labs, and the two
    sentences that the steps done by hand show (Firefox's #manualolder, the Kit's #kitroute) end with the lab's:
      "FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude.hpprgm is an older copy of it too."
  - a new part, 15 (v3o), on the Math Labs: the catalog has FirstDigitLab_Claude 1.01 and no BenfordLab_Claude, and
    only FirstDigitLab_Claude has an older name; the Math Labs alone go onto the Virtual Calculator, each byte for byte
    as math-theory-claude/MathLabs_hpprgm.zip has it, and an old BenfordLab_Claude.hpprgm there goes into a new backup
    folder, byte for byte, which the report names; by the cable, the twelve go on, each source the zip's, character
    for character, and a BenfordLab_Claude on the calculator is taken off.
Run from the repository's top folder:  python3 verify/round98/make_test_v3o.py
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_test_v3o: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_test_v3o: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


LAB_FILES = ' FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude.hpprgm is an older copy of it too.'
LAB_NAMES = ' FirstDigitLab_Claude was called BenfordLab_Claude, so BenfordLab_Claude is an older copy of it too.'

PART15 = r"""  // ---- 15 (v3o). a Math Lab that had another name: FirstDigitLab_Claude was BenfordLab_Claude, whose old copy goes
  // into the backup when the Math Labs go onto the Virtual Calculator, and off a real calculator by the cable ----
  {
    const ltmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pl-labs-'));
    execFileSync('unzip', ['-q', path.join(__dirname, '..', '..', 'math-theory-claude', 'MathLabs_hpprgm.zip'), '-d', ltmp]);
    const labFile = n => fs.readFileSync(path.join(ltmp, n + '.hpprgm'));
    const L = CATALOG.labs || {}, FD = L.FirstDigitLab_Claude, labNames = Object.keys(L).sort((a, b) => a.localeCompare(b));
    const labSrc = n => labFile(n).subarray(L[n].src[0], L[n].src[1]).toString('utf16le').replace(/\0+$/, '');
    check('v3o, the Math Labs: twelve, FirstDigitLab_Claude 1.01 among them, checked, and BenfordLab_Claude not; its older name is BenfordLab_Claude, as a file and for the cable, ' +
          'and CAT.renamed has it; no other lab has an older name; each lab\'s size is its file\'s in math-theory-claude/MathLabs_hpprgm.zip',
          labNames.length === 12 && !!FD && !('BenfordLab_Claude' in L) && FD.version === '1.01' && FD.file === 'FirstDigitLab_Claude.hpprgm' && CATALOG.labs_checked.FirstDigitLab_Claude === true &&
          JSON.stringify(FD.older) === '["BenfordLab_Claude"]' && JSON.stringify(FD.olderfiles) === '["BenfordLab_Claude.hpprgm"]' && JSON.stringify(FD.oldercable) === '["BenfordLab_Claude"]' &&
          JSON.stringify(CATALOG.renamed.FirstDigitLab_Claude) === '["BenfordLab_Claude"]' &&
          labNames.filter(n => n !== 'FirstDigitLab_Claude').every(n => L[n].older.length === 0 && L[n].olderfiles.length === 0 && L[n].oldercable.length === 0) &&
          labNames.every(n => L[n].bytes === labFile(n).length), JSON.stringify(FD));
    // the Virtual Calculator: the Math Labs alone, with an old BenfordLab_Claude.hpprgm in the calculator's folder
    const lp = await ctx.newPage(), lerrs = [];
    lp.on('pageerror', e => lerrs.push(String(e)));
    await lp.goto('http://localhost:8766/');
    await lp.evaluate(async () => {           // the calculator is closed for this part: no lock
      const t = await (await (await navigator.storage.getDirectory()).getDirectoryHandle('HP Prime')).getDirectoryHandle('Temp');
      try { await t.removeEntry('HPEmuInstance.lock'); } catch (e) { }
    });
    await seed('BenfordLab_Claude.hpprgm', [95, 96]);
    await lp.click('#more > summary');
    await lp.check('#w_pick');
    await lp.check('#mathlabs');
    const nb15 = folders(await readTree());
    await lp.click('#load');
    await lp.waitForSelector('#done:not([hidden])', { timeout: 60000 });
    const lt = await readTree(), lrep = await lp.textContent('#report');
    const f15 = folders(lt).filter(f => !nb15.includes(f)), B15 = 'HP Prime/Loader backups/' + f15[0] + '/';
    check('v3o, the Math Labs alone on the Virtual Calculator, with an old BenfordLab_Claude.hpprgm there: the twelve go on, each byte for byte as the Math Labs zip has it, ' +
          'and the old copy is in a new backup folder, alone and byte for byte, and no longer on the calculator',
          labNames.every(n => same(lt[C + n + '.hpprgm'], labFile(n))) && f15.length === 1 && JSON.stringify(inBackup(lt, f15[0])) === '["BenfordLab_Claude.hpprgm"]' &&
          small(lt[B15 + 'BenfordLab_Claude.hpprgm']) === '[95,96]' && !(C + 'BenfordLab_Claude.hpprgm' in lt), JSON.stringify([f15, f15.length && inBackup(lt, f15[0])]));
    check('... and the report names the old copy and says why it was moved', lrep.includes('BenfordLab_Claude.hpprgm') && lrep.includes(WHYOLD), lrep);
    await lp.close();
    // the cable: the Math Labs alone, with an old BenfordLab_Claude on the calculator
    const ul = await usbPage({});
    await ul.p.check('#t_real');
    await ul.p.click('#more > summary');
    await ul.p.check('#w_pick');
    await ul.p.check('#mathlabs');
    await ul.p.evaluate(() => { window.__prime.programs.BenfordLab_Claude = 'OLD BENFORD'; });
    await ul.p.click('#usbsend');
    await usbEnd(ul.p);
    const lst = await state(ul.p), lgot = await prime(ul.p);
    check('v3o, the Math Labs alone by the cable, with an old BenfordLab_Claude on the calculator: the twelve go on, each download verified and each source the Math Labs zip\'s, ' +
          'character for character, and BenfordLab_Claude is taken off',
          lst.done && !lst.fail && labNames.every(n => lgot.programs[n] === labSrc(n)) && !('BenfordLab_Claude' in lgot.programs), JSON.stringify([lst.status, Object.keys(lgot.programs)]));
    check('v3o, the Math Labs: no errors on their pages', lerrs.length === 0 && ul.errs.length === 0, lerrs.concat(ul.errs));
  }

"""

s, crlf = rd('prime-loader/tests/test_loader_v3n.js')
s = rep(s, '// test_loader_v3n.js -- drives PrimeLoader_v3n.html in Chromium', '// test_loader_v3o.js -- drives PrimeLoader_v3o.html in Chromium', 'name')
s = rep(s, '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3n.js PrimeLoader_v3n.html PACK.zip\n',
        '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3o.js PrimeLoader_v3o.html PACK.zip\n'
        '// v3o (20 Dec 2026, round 98): the Math Lab FirstDigitLab_Claude, which was BenfordLab_Claude: CAT.renamed, the sentences\n'
        '// of the steps done by hand, and part 15, its old copy moved into the backup and taken off by the cable\n'
        '// (verify/round98/make_test_v3o.py)\n', 'usage and v3o')
s = rep(s, "older copies of it too.';\n  const RENAMEDNAMES", "older copies of it too." + LAB_FILES + "';\n  const RENAMEDNAMES", 'RENAMEDFILES')
s = rep(s, "ExhibitLab_beta_ver01, ExhibitLab and SeizureLab are older copies of it too.';\n",
        "ExhibitLab_beta_ver01, ExhibitLab and SeizureLab are older copies of it too." + LAB_NAMES + "';\n", 'RENAMEDNAMES')
s = rep(s, "const RENAMED = { DrugSampLab: ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01'] };   // v3l: its old names, oldest first",
        "const RENAMED = { DrugSampLab: ['SeizureLab', 'ExhibitLab', 'ExhibitLab_beta_ver01'], FirstDigitLab_Claude: ['BenfordLab_Claude'] };   // v3l: its old names, oldest first; v3o: and a Math Lab's",
        'RENAMED')
s = rep(s, "CAT0.loader === 'v3n' &&", "CAT0.loader === 'v3o' &&", 'version')
s = rep(s, "Object.keys(RENAMED).every(k => JSON.stringify(CAT0.programs[k].older.slice(-RENAMED[k].length)) === JSON.stringify(RENAMED[k])),",
        "Object.keys(RENAMED).every(k => JSON.stringify((CAT0.programs[k] || CAT0.labs[k]).older.slice(-RENAMED[k].length)) === JSON.stringify(RENAMED[k])),",
        'renamed older names, a lab\'s too')
s = rep(s, "/PrimeLoader_v3n\\.html\\?data=1$/", "/PrimeLoader_v3o\\.html\\?data=1$/", 'index data')
s = rep(s, 'url=PrimeLoader_v3n\\.html"', 'url=PrimeLoader_v3o\\.html"', 'index noscript')
s = rep(s, '/^HP Prime Loader, v3n, straight down the cable\\. /', '/^HP Prime Loader, v3o, straight down the cable\\. /', 'cable log')
s = rep(s, "  check('no errors in the page', errors.length === 0, errors);\n", PART15 + "  check('no errors in the page', errors.length === 0, errors);\n", 'part 15')
assert 'v3n' not in s.replace('v3n (20 Dec 2026', '').replace('make_test_v3n', '').replace('v3n: a renamed', ''), 'a v3n is left'
io.open('prime-loader/tests/test_loader_v3o.js', 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)
print('wrote prime-loader/tests/test_loader_v3o.js')
