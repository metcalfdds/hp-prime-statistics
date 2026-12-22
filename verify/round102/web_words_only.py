"""web_words_only.py [OLD NEW] -- round 102: for each lab web page that differs between two commits (266ae8e, main
before pull request #120, and the working tree by default): was only wording changed?

Each page is cut into its style sheet, its scripts and its HTML.
  style     must be the same, byte for byte.
  scripts   with every quoted text, every template text and every comment taken out, must be the same: the code.
            (Code inside a template's ${...} is code, and is kept.)
  HTML      with the text between tags taken out, and the wording attributes (aria-label, title, alt, placeholder,
            and the content of a <meta>) blanked, must be the same: the tags, ids, classes and handlers.
What it cannot see by itself: a quoted text that the code uses as a name (a key, an id, a class).  So every changed
quoted text of one word is listed, for a person to read.

    python verify/round102/web_words_only.py 266ae8e e56cb61     # what pull request #120 did to the pages
    python verify/round102/web_words_only.py e56cb61             # what round 102 did to them since
"""
import difflib, os, re, subprocess, sys
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OLD = sys.argv[1] if len(sys.argv) > 1 else '266ae8e'
NEW = sys.argv[2] if len(sys.argv) > 2 else None        # None: the working tree
KEYWORDS = {'return', 'typeof', 'case', 'do', 'else', 'in', 'of', 'void', 'delete', 'throw', 'new', 'yield', 'await'}


def git(*a):
    return subprocess.run(['git'] + list(a), cwd=REPO, capture_output=True).stdout


def read(rev, path):
    if rev is None:
        return open(os.path.join(REPO, path.replace('/', os.sep)), 'rb').read().decode('utf-8').replace('\r\n', '\n')
    return git('show', '%s:%s' % (rev, path)).decode('utf-8').replace('\r\n', '\n')


def strip_js(s):
    """-> (code, texts): the code with quoted texts, template texts and comments taken out; and those texts in order."""
    out, texts = [], []
    modes, braces = ['code'], [0]
    i, n = 0, len(s)
    last_sig, word = '', ''          # the last character of code that is not a space; the identifier it ends, if any

    def emit(t):
        nonlocal last_sig, word
        out.append(t)
        for ch in t:
            if ch.isspace():
                continue
            if ch.isalnum() or ch in '_$':
                word = word + ch if (last_sig.isalnum() or last_sig in '_$') and last_sig != '' and prev_adjacent[0] else ch
            else:
                word = ''
            last_sig = ch
            prev_adjacent[0] = True
        if t and t[-1].isspace():
            prev_adjacent[0] = False
    prev_adjacent = [False]

    while i < n:
        if modes[-1] == 'tpl':
            j = i
            while j < n:
                if s[j] == '\\':
                    j += 2
                    continue
                if s[j] == '`' or (s[j] == '$' and s[j + 1:j + 2] == '{'):
                    break
                j += 1
            texts.append(('template', s[i:j]))
            if j >= n:
                break
            if s[j] == '`':
                modes.pop(); emit('`'); i = j + 1
            else:
                modes.append('code'); braces.append(0); emit('${'); i = j + 2
            continue
        c = s[i]
        if c == '/' and s[i + 1:i + 2] == '/':
            j = s.find('\n', i); j = n if j == -1 else j
            texts.append(('comment', s[i:j])); i = j
            continue
        if c == '/' and s[i + 1:i + 2] == '*':
            j = s.find('*/', i + 2); j = n if j == -1 else j + 2
            texts.append(('comment', s[i:j])); i = j
            continue
        if c in '\'"':
            j = i + 1
            while j < n and s[j] != c and s[j] != '\n':
                if s[j] == '\\':
                    j += 1
                j += 1
            texts.append(('quoted', s[i + 1:j])); emit(c + c); i = j + 1
            continue
        if c == '`':
            modes.append('tpl'); emit('`'); i += 1
            continue
        if c == '}' and len(modes) > 1 and braces[-1] == 0:
            modes.pop(); braces.pop(); emit('}'); i += 1
            continue
        if c == '{':
            braces[-1] += 1
        elif c == '}':
            braces[-1] -= 1
        if c == '/':
            is_regex = last_sig == '' or last_sig in '(,=:[!&|?{};+-*%<>~^' or (word in KEYWORDS)
            if is_regex:
                j, cls = i + 1, False
                while j < n and s[j] != '\n':
                    if s[j] == '\\':
                        j += 2
                        continue
                    if s[j] == '[':
                        cls = True
                    elif s[j] == ']':
                        cls = False
                    elif s[j] == '/' and not cls:
                        break
                    j += 1
                emit(s[i:j + 1]); i = j + 1
                last_sig, word = ')', ''          # after a regular expression a slash divides
                continue
        emit(c); i += 1
    return ''.join(out), texts


SCRIPT = re.compile(r'(<script\b[^>]*>)(.*?)(</script>)', re.S | re.I)
STYLE = re.compile(r'(<style\b[^>]*>)(.*?)(</style>)', re.S | re.I)
WORDY = re.compile(r'\b(aria-label|title|alt|placeholder|content)=("[^"]*"|\'[^\']*\')', re.I)


def parts(doc):
    scripts = [m.group(2) for m in SCRIPT.finditer(doc)]
    rest = SCRIPT.sub(lambda m: m.group(1) + m.group(3), doc)
    styles = [m.group(2) for m in STYLE.finditer(rest)]
    rest = STYLE.sub(lambda m: m.group(1) + m.group(3), rest)
    tags, texts, attrs = [], [], []
    for m in re.finditer(r'<!--.*?-->|<[^>]+>|[^<]+', rest, re.S):
        t = m.group(0)
        if t.startswith('<!--'):
            texts.append(('html comment', t))
        elif t.startswith('<'):
            for a in WORDY.finditer(t):
                attrs.append((a.group(1).lower(), a.group(2)[1:-1]))
            tags.append(WORDY.sub(lambda a: a.group(1) + '=""', t))
        else:
            texts.append(('text', t))
    return styles, scripts, tags, texts, attrs


def changed(a, b):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag != 'equal':
            out.append((a[i1:i2], b[j1:j2]))
    return out


names = [n for n in git('diff', '--name-only', OLD, *([NEW] if NEW else [])).decode().split('\n')
         if n.endswith('.html') and (n.startswith('cipherlab/') or n.startswith('math-theory-claude/'))]
print('Lab web pages that differ between %s and %s: %d' % (OLD, NEW or 'the working tree', len(names)))
bad = 0
for path in names:
    o, w = read(OLD, path), read(NEW, path)
    so, jo, to, xo, ao = parts(o)
    sn, jn, tn, xn, an = parts(w)
    print('\n== ' + path)
    ok = True
    if so != sn:
        ok = False; print('  STYLE DIFFERS, in these rules:')
        for x, y in changed('\n'.join(so).replace('}', '}\n').split('\n'), '\n'.join(sn).replace('}', '}\n').split('\n')):
            for r in x:
                print('     - ' + r.strip()[:300])
            for r in y:
                print('     + ' + r.strip()[:300])
    else:
        print('  style: the same (%d sheet%s, %d bytes)' % (len(so), '' if len(so) == 1 else 's', sum(map(len, so))))
    if len(jo) != len(jn):
        ok = False; print('  NUMBER OF SCRIPTS DIFFERS: %d, %d' % (len(jo), len(jn)))
    n_q = n_c = n_t = 0
    oneword = []
    for k, (a, b) in enumerate(zip(jo, jn)):
        ca, ta = strip_js(a)
        cb, tb = strip_js(b)
        if ca != cb:
            ok = False
            print('  CODE DIFFERS in script %d:' % (k + 1))
            for x, y in changed(ca.split('\n'), cb.split('\n'))[:8]:
                print('     - ' + ' | '.join(x)[:300]); print('     + ' + ' | '.join(y)[:300])
        else:
            print('  script %d: the code is the same (%d bytes of code; %d quoted or template texts and comments set aside)' % (k + 1, len(ca), len(ta)))
        if [t[0] for t in ta] != [t[0] for t in tb]:
            ok = False; print('  THE KINDS OF TEXT DIFFER in script %d' % (k + 1))
        for (kind, x), (_, y) in zip(ta, tb):
            if x != y:
                n_q += kind == 'quoted'; n_c += kind == 'comment'; n_t += kind == 'template'
                if kind == 'quoted' and not re.search(r'\s', x.strip()):
                    oneword.append((x, y))
    if to != tn:
        ok = False
        print('  TAGS DIFFER:')
        for x, y in changed(to, tn)[:10]:
            print('     - ' + ' '.join(x)[:300]); print('     + ' + ' '.join(y)[:300])
    else:
        print('  HTML: the %d tags are the same (ids, classes, handlers and all but the wording attributes)' % len(to))
    n_x = sum(1 for p, q in zip(xo, xn) if p != q) if len(xo) == len(xn) else -1
    n_a = sum(1 for p, q in zip(ao, an) if p != q) if len(ao) == len(an) else -1
    print('  wording changed in: %d text runs of the HTML, %d wording attributes, %d quoted texts, %d template texts, %d comments of the scripts' % (n_x, n_a, n_q, n_t, n_c))
    for p, q in zip(ao, an):
        if p != q and p[0] not in ('aria-label', 'content', 'title', 'alt', 'placeholder'):
            print('     attribute', p, '->', q)
    for x, y in oneword:
        print('  ONE-WORD QUOTED TEXT CHANGED (is it a name the code uses?): %r -> %r' % (x, y))
    print('  ' + ('ONLY WORDING CHANGED' if ok else '**** MORE THAN WORDING CHANGED ****'))
    bad += not ok
print('\n%d of %d pages: only wording changed.  %d: more than wording.' % (len(names) - bad, len(names), bad))
sys.exit(1 if bad else 0)
