"""new_words.py: since round 148 a line that tells a student what to do is a whole sentence. The tests of round 105 run an older version of a
program beside the one of today and ask whether a page is the same. source(path, raw) gives the older version the words of today
(verify/round148/lines.json), so that such a test still compares everything but those words. today(name, words) does the same for the approved
paragraphs of the Help pages (verify/<name>_verNN/words.py), which are whole sentences there and lines on the screen."""
import glob, json, os, re, runpy
_J = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'round148', 'lines.json'); _T = json.load(open(_J, encoding='utf-8'))

_W = {}                                                              # the lines that one program has, as pieces of code: verify/round148/words_*.py
for _f in sorted(glob.glob(os.path.join(os.path.dirname(_J), 'words_*.py'))):
    for _k, _v in runpy.run_path(_f)['W'].items(): _W.setdefault(_k, []).extend((e[0], e[1]) for e in _v)


def _cut(l):
    q = False
    for i, c in enumerate(l):
        if c == '"': q = not q
        elif not q and l.startswith('//', i): return l[:i], l[i:]
    return l, ''


def source(path, raw):
    n = re.sub(r'(_beta_ver\d+)?\.txt$', '', os.path.basename(path)); D = {a: b for a, b in _T.get(n, []) if len(a) > 7 and ' | ' not in a + b}; out = []
    for l in raw.decode('utf-8').split('\n'):
        c, k = _cut(l)
        for a, b in _W.get(n, []):
            if a in c and len(a) > 7: c = c.replace(a, b)
        out.append(re.sub(r'"([^"]*)"', lambda m: '"' + D.get(m[1], m[1]) + '"', c) + k)
    return '\n'.join(out).encode('utf-8')


HELP = {
 'DamagesLab': [('1. Press Up or Down to change pay growth. Press Left or Right to change the discount rate. You can also tap the minus or plus box. Tap Case to enter your own figures.',
                 '1. The up and down arrow keys change pay growth. The left and right arrow keys change the discount rate. Or tap the minus or plus box. Tap Case to type your own figures.')],
 'DisparityLab': [('2. Press Right to make the groups larger. The rates stay the same.', '2. Press the right arrow key for larger groups. The rates stay the same.'),
                  ('3. Press Up or Down to change the number picked in group 2 by one.', '3. The up and down arrow keys change the number for group 2 by one.'),
                  ('Press Right a few times. The rates stay at 50% and 35%.', 'Press the right arrow key a few times. The rates stay the same.'),
                  ('Press Up once.', 'Press the up arrow key once.'), ('Press Up twice.', 'Press the up arrow key twice.')],
 'EyewitnessLab': [('Press Left or Right to change the confidence level.', 'Press the left or right arrow key to change the confidence level.'),
                   ('before the lineup? Press Up or Down.', 'before the lineup? Press the up or down arrow key.'),
                   ('Up and Down change the probability before the lineup.', 'The up and down arrow keys set the probability before the lineup.')],
 'JuryLab': [('Choose Menu, Cases, Flowers and then Jury.', 'Tap Menu, choose Cases, choose Flowers, and tap Jury.'),
             ('You can also use Left and Right.', 'You can also use the left and right arrow keys.'),
             ('2. Change the observed count with Up and Down or tap the minus or plus box.', '2. The up and down arrow keys, or the minus and plus boxes, change the observed count.')],
 'MatchLab': [('1. Use Up or Down to change the number of people. Use Left or Right to change the match rate. You can also tap the minus or plus boxes or enter values in City.',
               '1. Up and down arrow keys change the number of people. Left and right change the match rate. You can also tap the minus or plus boxes, or type values in City.')],
}


def today(name, w):
    if isinstance(w, str):
        for a, b in HELP[name]: w = w.replace(a, b)
        return re.sub(re.escape(name) + r' beta ver\d\d', name + ' beta ver' + LAB(name), w)
    return type(w)(today(name, z) for z in w) if isinstance(w, (list, tuple)) else w


def LAB(name): return json.load(open(_J.replace('lines.json', 'built.json'), encoding='utf-8'))[name]['version'][-2:]
