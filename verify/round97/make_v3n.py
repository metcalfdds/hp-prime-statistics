#!/usr/bin/env python3
"""make_v3n.py -- round 97 (20 Dec 2026): the Prime Loader v3n, v3m's page with the old names of a renamed program in
the two places where a student takes older copies off by hand.

Codex's review of pull request #113 (round 95, P2, on build_loader_v3l.py line 380): RENAMED put ExhibitLab's and
SeizureLab's names into DrugSampLab's older names, so the Virtual Calculator's load and the cable take those copies off;
but Firefox's unpacking steps (#manualolder) and the Connectivity Kit's paragraph under its steps (#kitroute) describe an
older copy only by OLDERDEF, "a name without its version label, or with an earlier label", which ExhibitLab_beta_ver01
and SeizureLab are not.  A student who follows those steps can keep ExhibitLab_beta_ver01 beside DrugSampLab_beta_ver02,
two programs with the same sz_ routines.  The starter pack's instructions already name them (make_starter_pack_v10.py,
renamed_sentence).

So the build puts RENAMED into the catalog (CAT.renamed), and the template says, after the example in #manualolder (as
file names) and after the Kit's sentence on older copies (as the Program Catalog shows them):
  "DrugSampLab was called ExhibitLab, and SeizureLab before that, so ExhibitLab_beta_ver01.hpprgm, ExhibitLab.hpprgm and
   SeizureLab.hpprgm are older copies of it too."
Everything else is v3m's: the build and the template by exact replacements.  The pack is still v45.
Run from the repository's top folder:  python3 verify/round97/make_v3n.py
Then:  python3 prime-loader/build_loader_v3n.py starter-pack/HP_Prime_Statistics_Starter_Pack_v45.zip --kit KIT
"""
import io, os
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    s = io.open(p, encoding='utf-8', newline='').read()
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3n: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3m.py')
s = rep(s, '"""build_loader_v3m.py -- assembles PrimeLoader_v3m.html:', '"""build_loader_v3n.py -- assembles PrimeLoader_v3n.html:', 'build name')
s = rep(s, '    python3 build_loader_v3m.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3n.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3n (20 Dec 2026, round 97): v3m\'s page with RENAMED in the catalog (CAT.renamed), so that Firefox\'s unpacking\n'
        'steps and the Connectivity Kit\'s steps name a renamed program\'s old names too (Codex\'s review of #113;\n'
        'verify/round97/make_v3n.py).\n',
        'build usage and v3n')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3m.html')", "os.path.join(HERE, 'PrimeLoader_v3n.html')", 'build out')
s = rep(s, "  'loader': 'v3m',", "  'renamed': {k: list(v) for k, v in RENAMED.items()},     # v3n: old names, oldest first\n"
        "  'loader': 'v3n',", 'build version and renamed')
s = rep(s, "'loader_template_v3m.html'", "'loader_template_v3n.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3m.py:', '<!-- Written by build_loader_v3n.py:', 'build index note')
wr('prime-loader/build_loader_v3n.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3m.html')
t = rep(t, '/* PrimeLoader v3m (20 Dec 2026):', '/* PrimeLoader v3n (20 Dec 2026): v3m\'s page, whose steps for taking an older copy off by hand\n'
        '   (Firefox\'s unpacking, #manualolder; the Connectivity Kit, #kitroute) now name a renamed program\'s old\n'
        '   names (CAT.renamed): DrugSampLab\'s ExhibitLab_beta_ver01, ExhibitLab and SeizureLab (Codex, #113).\n'
        '   PrimeLoader v3m (20 Dec 2026):', 'template note')
# Firefox's unpacking: the old names as files, after the example and before "Delete each older copy"
t = rep(t, '(CentralLimit was an app, which is a folder, until it became a program). Delete each older copy from the <b>Prime</b> folder',
        '(CentralLimit was an app, which is a folder, until it became a program).<span class="renamedfiles"></span> Delete each older copy from the <b>Prime</b> folder',
        'manualolder')
# the Kit: the old names as the Program Catalog shows them, after its sentence on older copies
t = rep(t, 'If the catalog lists an older copy of a program you just loaded (<span class="olderdef"></span>), take the older copy off in the same way, <span class="whyold"></span>.</p>',
        'If the catalog lists an older copy of a program you just loaded (<span class="olderdef"></span>), take the older copy off in the same way, <span class="whyold"></span>.<span class="renamednames"></span></p>',
        'kit paragraph')
t = rep(t, "const LABELNOTE = ",
        "// v3n (round 97): a program that had another name.  CAT.renamed holds its old names, oldest first, which the build\n"
        "// also put at the end of its older names; OLDERDEF does not describe them (\"a name without its version label, or\n"
        "// with an earlier label\"), so the steps that have a student take older copies off by hand name them, newest first,\n"
        "// as files (Firefox's unpacking) or as the Program Catalog shows them (the Kit).  Plain text: put() sets textContent.\n"
        "const RENAMED = CAT.renamed || {};\n"
        "function renamedNote(asFiles) {\n"
        "  let out = '';\n"
        "  for (const k of Object.keys(RENAMED).sort((a, b) => a.localeCompare(b))) {\n"
        "    if (!PROGS[k]) continue;\n"
        "    const old = RENAMED[k].slice().reverse();                                     // newest first\n"
        "    const was = [];\n"
        "    for (const n of old) { const p = n.replace(/_beta_ver\\d\\d$/, ''); if (!was.includes(p)) was.push(p); }\n"
        "    const n = old.map(x => asFiles ? x + extOf(k) : x);\n"
        "    out += ' ' + k + ' was called ' + was[0] + (was.length > 1 ? ', and ' + was.slice(1).join(', then ') + ' before that' : '') +\n"
        "           ', so ' + (n.length > 1 ? n.slice(0, -1).join(', ') + ' and ' : '') + n[n.length - 1] + (n.length > 1 ? ' are older copies' : ' is an older copy') + ' of it too.';\n"
        "  }\n"
        "  return out;\n"
        "}\n"
        "const LABELNOTE = ", 'renamedNote')
t = rep(t, "  put('olderdef', OLDERDEF); put('labelnote', LABELNOTE); put('whyold', WHYOLD);\n",
        "  put('olderdef', OLDERDEF); put('labelnote', LABELNOTE); put('whyold', WHYOLD);\n"
        "  put('renamedfiles', renamedNote(true)); put('renamednames', renamedNote(false));       // v3n\n", 'put renamed')
wr('prime-loader/loader_template_v3n.html', t, crlf)
print('wrote prime-loader/build_loader_v3n.py and prime-loader/loader_template_v3n.html')
