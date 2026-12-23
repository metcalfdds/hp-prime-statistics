"""pk.py -- exact, counted replacements on a main program at commit e6c783d or later"""
import re, os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
class Prg:
    def __init__(s, name, old, base='427e68d', d='programs', repo=REPO):
        s.name = name; s.old = old; s.d = d; s.t = subprocess.run(['git', '-C', repo, 'show', '%s:%s/%s_beta_ver%02d.txt' % (base, d, name, old)], capture_output=True, check=True).stdout.decode('utf-8')
        s.nl = '\r\n' if '\r\n' in s.t else '\n'; s.t = s.t.replace('\r\n', '\n')
    def r(s, a, b, n=1):
        c = s.t.count(a)
        if c != n: sys.exit('%s: %d found, %d wanted: %s' % (s.name, c, n, a[:110]))
        s.t = s.t.replace(a, b)
    def cut(s, a, z, b):
        if s.t.count(a) != 1: sys.exit('%s: %d of %s' % (s.name, s.t.count(a), a[:90]))
        i = s.t.index(a); j = s.t.index(z, i + len(a)); s.t = s.t[:i] + b + s.t[j:]
    def head(s, text):
        "the change note in front of the newest one"
        a = '\n// beta ver%02d (' % s.old
        if s.t.count(a) != 1: sys.exit('%s: head %d' % (s.name, s.t.count(a)))
        s.t = s.t.replace(a, '\n' + text.rstrip('\n') + a)
    def save(s):
        s.t = re.sub(r'(// [A-Z0-9 ]+ - beta ver)\d\d', lambda m: m[1] + '%02d' % (s.old + 1), s.t[:700], count=1) + s.t[700:]     # the version in the header comment
        f = '%s_beta_ver%02d.txt' % (s.name, s.old + 1)
        open(os.path.join(REPO, s.d, f), 'w', encoding='utf-8', newline='').write(s.t.replace('\n', s.nl))
        print(f, len(s.t.split('\n')), 'lines')
