#!/usr/bin/env python3
"""make_v3u.py -- round 134 (23 Dec 2026): the Prime Loader v3u, v3t's page built from starter pack v50, with the
programs and Math Labs of round 133 (the first activity, and the page on how to read the result).  The build and the
template are v3t's, by exact replacements: their names, the version note, and one sentence of the page.

The sentence: before a part of the course goes down the cable, the page takes off every older name a program has had,
one every 0.3 s.  Round 133 gave all 64 programs a new version, so there are 458 names now (394 in v3t), and making
room before Sample 1 takes 445 x 0.3 s = 2 minutes 14 seconds before the first program is sent.  The page said that a
part of the course "takes two or three minutes"; it now says "three or four minutes".  Nothing the page does has
changed, and the ten Samples hold the programs they held.

Run from the repository's top folder:  python3 verify/round134/make_v3u.py
Then:  python3 prime-loader/build_loader_v3u.py starter-pack/HP_Prime_Statistics_Starter_Pack_v50.zip --kit KIT
"""
import io, os, subprocess
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def rd(p):
    if os.path.exists(p):
        s = io.open(p, encoding='utf-8', newline='').read()
    else:                                                   # after the merge v3t's files are gone: read them from git
        for c in subprocess.run(['git', 'log', '--format=%H', '--', p], capture_output=True, text=True).stdout.split():
            r = subprocess.run(['git', 'show', '%s:%s' % (c, p)], capture_output=True)
            if r.returncode == 0 and r.stdout:
                s = r.stdout.decode('utf-8')
                break
        else:
            raise SystemExit('make_v3u: %s is neither here nor in git' % p)
    return s.replace('\r\n', '\n'), '\r\n' in s           # git may check text files out with CRLF (core.autocrlf)


def wr(p, s, crlf):
    io.open(p, 'w', encoding='utf-8', newline='').write(s.replace('\n', '\r\n') if crlf else s)


def rep(s, a, b, where, n=1):
    c = s.count(a)
    if c != n:
        raise SystemExit('make_v3u: %s: the old text stands %d times, not %d: %r' % (where, c, n, a[:90]))
    return s.replace(a, b)


s, crlf = rd('prime-loader/build_loader_v3t.py')
s = rep(s, '"""build_loader_v3t.py -- assembles PrimeLoader_v3t.html:', '"""build_loader_v3u.py -- assembles PrimeLoader_v3u.html:', 'build name')
s = rep(s, '    python3 build_loader_v3t.py PACK.zip [OUT.html] [--kit PATH]\n',
        '    python3 build_loader_v3u.py PACK.zip [OUT.html] [--kit PATH]\n'
        'v3u (23 Dec 2026, round 134): v3t\'s page built from starter pack v50, with the programs and Math Labs of round\n'
        '133 (verify/round134/make_v3u.py).\n', 'build usage and v3u')
s = rep(s, "os.path.join(HERE, 'PrimeLoader_v3t.html')", "os.path.join(HERE, 'PrimeLoader_v3u.html')", 'build out')
s = rep(s, "  'loader': 'v3t',", "  'loader': 'v3u',", 'build version')
s = rep(s, "'loader_template_v3t.html'", "'loader_template_v3u.html'", 'build template')
s = rep(s, '<!-- Written by build_loader_v3t.py:', '<!-- Written by build_loader_v3u.py:', 'build index note')
wr('prime-loader/build_loader_v3u.py', s, crlf)

t, crlf = rd('prime-loader/loader_template_v3t.html')
t = rep(t, '/* PrimeLoader v3t (23 Dec 2026):', '/* PrimeLoader v3u (23 Dec 2026): v3t\'s page built from starter pack v50, with the programs and Math Labs of round\n'
        '   133.\n'
        '   The page says that a part of the course takes "three or four minutes" by the cable, where it said "two or three":\n'
        '   there are 458 older and newer names to make room for now, 0.3 s each.\n'
        '   PrimeLoader v3t (23 Dec 2026):', 'template note')
t = rep(t, 'so, with making room first, a part of the course takes two or three minutes,',
        'so, with making room first, a part of the course takes three or four minutes,', 'the time a part takes')
wr('prime-loader/loader_template_v3u.html', t, crlf)
print('wrote prime-loader/build_loader_v3u.py and prime-loader/loader_template_v3u.html')
