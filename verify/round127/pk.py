"""pk.py -- exact, counted replacements on a program as it stood at commit 4831c13, main after pull request 135 (round 127)"""
import re, os, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); BASE = '4831c13'
class Text:
    "a file that keeps its name (the CipherLab and Math Theory programs, the notes)"
    def __init__(s, path):
        s.path = path; t = subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + path], capture_output=True, check=True).stdout.decode('utf-8')
        s.nl = '\r\n' if '\r\n' in t else '\n'; s.t = t.replace('\r\n', '\n')
    def r(s, a, b, n=1):
        c = s.t.count(a)
        if c != n: sys.exit('%s: %d found, %d wanted: %s' % (s.path, c, n, a[:110]))
        s.t = s.t.replace(a, b)
    def cut(s, a, z, b):
        "everything from a up to (not including) z becomes b"
        if s.t.count(a) != 1: sys.exit('%s: %d of %s' % (s.path, s.t.count(a), a[:90]))
        i = s.t.index(a); j = s.t.index(z, i + len(a)); s.t = s.t[:i] + b + s.t[j:]
    def save(s, path=None):
        path = path or s.path
        open(os.path.join(REPO, path), 'w', encoding='utf-8', newline='').write(s.t.replace('\n', s.nl)); print(path, len(s.t.split('\n')), 'lines')
class Prg(Text):
    "a program of the folder programs, whose name carries its version"
    def __init__(s, name, old, folder='programs'):
        s.name = name; s.old = old; s.folder = folder; Text.__init__(s, '%s/%s_beta_ver%02d.txt' % (folder, name, old))
    def head(s, text):
        "the change note in front of the newest one"
        a = '\n// beta ver%02d (' % s.old
        if s.t.count(a) != 1: sys.exit('%s: head %d' % (s.name, s.t.count(a)))
        s.t = s.t.replace(a, '\n' + text.rstrip('\n') + a)
    def save(s, label=True):
        "label: the header's title line carries the version (SampDist's does not)"
        h, k = re.subn(r'(?m)^(// [A-Z0-9 ]+ - beta ver)\d\d', lambda m: m[1] + '%02d' % (s.old + 1), s.t[:2500], count=1)
        if k != label: sys.exit(s.name + ': no version in the header')
        s.t = h + s.t[2500:]
        # the version on the screens: inside quotation marks, and not in a comment
        o, w = 'beta ver%02d' % s.old, 'beta ver%02d' % (s.old + 1)
        s.t = '\n'.join(l if l.lstrip().startswith('//') or o not in l else re.sub(r'"[^"]*"', lambda m: m[0].replace(o, w), l) for l in s.t.split('\n'))
        Text.save(s, '%s/%s_beta_ver%02d.txt' % (s.folder, s.name, s.old + 1))
        o = os.path.join(REPO, s.path)
        if os.path.exists(o): os.remove(o)
class Mth(Text):
    "a Math Lab, whose file keeps its name and whose version stands inside"
    def __init__(s, name, old, new):
        s.name = name; s.old = old; s.new = new; Text.__init__(s, 'math-theory-claude/%s_Claude.txt' % name)
    def head(s, text):
        a = '// Version %s, 22 Dec 2026, Roger D. Metcalf and Claude:' % s.old
        if s.t.count(a) != 1: sys.exit('%s: head %d' % (s.name, s.t.count(a)))
        s.t = s.t.replace(a, a.replace(s.old, s.new) + '\n' + text.rstrip('\n') + '\n' + a)
        s.r('"%s version %s, December 2026"' % (s.name, s.old), '"%s version %s, December 2026"' % (s.name, s.new))
