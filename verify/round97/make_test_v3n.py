#!/usr/bin/env python3
"""make_test_v3n.py -- round 97 (20 Dec 2026): prime-loader/tests/test_loader_v3n.js from test_loader_v3m.js, by exact
replacements, each old text found exactly as often as the table says.

What the page v3n changes, and so what its test must expect:
  - the page's version: v3n (CAT.loader, index.html's redirect and its noscript line, the details' first line);
  - CAT.renamed: DrugSampLab's old names, oldest first, the same three that end its older names;
  - Firefox's unpacking step (#manualolder) now says, after the example and before "Delete each older copy",
    "DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm
    and SeizureLab.hpprgm are older copies of it too.", so the check that reads that paragraph word for word expects it;
  - the Connectivity Kit's paragraph under its steps (#kitroute) ends with the same sentence in the Program Catalog's
    names (ExhibitLab_beta_ver01, ExhibitLab and SeizureLab), which the check of that paragraph now asks for too.
No program changed, so the cable's counts are v3m's.  No check is dropped or loosened.
Run from the repository's top folder:  python3 verify/round97/make_test_v3n.py
"""
import io, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
SRC = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3m.js')
DST = os.path.join(ROOT, 'prime-loader', 'tests', 'test_loader_v3n.js')
s = io.open(SRC, encoding='utf-8', newline='').read()
CRLF = '\r\n' in s
s = s.replace('\r\n', '\n')


def rep(a, b, what, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit('make_test_v3n: %s: the old text stands %d times, not %d: %r' % (what, c, n, a[:90]))
    s = s.replace(a, b)


rep('// test_loader_v3m.js -- drives PrimeLoader_v3m.html in Chromium', '// test_loader_v3n.js -- drives PrimeLoader_v3n.html in Chromium', 'the name')
rep('// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3m.js PrimeLoader_v3m.html PACK.zip\n',
    '// Roger Metcalf & Claude, 18 Nov 2026.   node tests/test_loader_v3n.js PrimeLoader_v3n.html PACK.zip\n'
    '// v3n (20 Dec 2026, round 97): CAT.renamed, and DrugSampLab\'s old names in Firefox\'s unpacking step and the Kit\'s\n'
    '// paragraph on older copies (Codex\'s review of #113; verify/round97/make_test_v3n.py)\n', 'the usage')
rep("CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3m',",
    "CAT0.bonus[n].older[0] === n) && CAT0.loader === 'v3n' &&\n"
    "        JSON.stringify(CAT0.renamed) === JSON.stringify(RENAMED) && Object.keys(RENAMED).every(k => JSON.stringify(CAT0.programs[k].older.slice(-RENAMED[k].length)) === JSON.stringify(RENAMED[k])),",
    'v2u, the version; v3n, CAT.renamed')
rep('/PrimeLoader_v3m\\.html\\?data=1$/.test(ipg.url())', '/PrimeLoader_v3n\\.html\\?data=1$/.test(ipg.url())', 'index ?data=1')
rep('content="0; url=PrimeLoader_v3m\\.html"><\\/noscript>', 'content="0; url=PrimeLoader_v3n\\.html"><\\/noscript>', 'noscript')
rep('/^HP Prime Loader, v3m, straight down the cable\\. /', '/^HP Prime Loader, v3n, straight down the cable\\. /', 'the details')
# the sentence the page now adds, in the test's own words
rep("  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';\n",
    "  const OLDERDEF = 'the same program under a name without its version label, or with an earlier label';\n"
    "  // v3n: a renamed program's old names, newest first, as files (Firefox's unpacking) and as the Program Catalog shows them (the Kit)\n"
    "  const RENAMEDFILES = ' DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and SeizureLab.hpprgm are older copies of it too.';\n"
    "  const RENAMEDNAMES = ' DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01, ExhibitLab and SeizureLab are older copies of it too.';\n",
    'v3n sentences')
rep("' (CentralLimit was an app, which is a folder, until it became a program). Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder') &&",
    "' (CentralLimit was an app, which is a folder, until it became a program).' + RENAMEDFILES + ' Delete each older copy from the Prime folder (click the older copy once, and then press the Delete key), ' + WHYOLD + '.' && await p2.isVisible('#manualolder') &&",
    'v3n, manualolder word for word')
rep("(await page.textContent('#kitroute')).includes('If the catalog lists an older copy of a program you just loaded (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.'),",
    "(await page.textContent('#kitroute')).includes('If the catalog lists an older copy of a program you just loaded (' + OLDERDEF + '), take the older copy off in the same way, ' + WHYOLD + '.' + RENAMEDNAMES),",
    'v3n, the Kit paragraph')
io.open(DST, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if CRLF else s)
print('make_test_v3n: wrote', os.path.relpath(DST, ROOT))
