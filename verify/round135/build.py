#!/usr/bin/env python3
"""build.py [--dry] [Name ...]: round 135, the words that a screen uses and never says in full.

Each program named in words.json is built from the version that round 134 left (taken from git at BASE), so a second run
gives the same files.  Two kinds of change, and no other:

  words   lines put under ChatGPT's sentences on the first page of Help ("Help: reading the result").  ChatGPT's lines
          stay as they are, a blank line follows them where the page has room, then the new lines.  The page holds nine
          lines of 292 pixels in font 2 (verify/round133/build.py draws it), and this script stops if a page would not.
  edits   one piece of a line replaced by another, where a program has no such page or the word is said in one place.
          Each new line is measured against the width that the old line had to keep.
  inserts new lines on a Help page that had room for them (FinanceLab), measured the same way.
  (open_words: as words, on the page at the start; Norm3 only.)

The new file takes the next version number and replaces the old one; the note at its head says what changed.
--dry prints the pages and writes nothing.  built.json: what was done to each program."""
import glob, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'round133'))
import fr                                               # tw (pixel width of a text), wrap (lines of a width)

BASE = '00ef8f2'                                        # round 134: the versions this round starts from
DAY = '23 Dec 2026'
DRY = '--dry' in sys.argv
W = json.load(open(os.path.join(HERE, 'words.json'), encoding='utf-8'))['programs']
ROWS, WIDTH, FONT = 9, 292, 2                           # the page of round 133: nine lines, 292 pixels, font 2


def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, check=True).stdout.decode('utf-8')


OLD = {re.sub(r'_beta_ver\d\d\.txt$', '', os.path.basename(p)): p for p in git('ls-tree', '-r', '--name-only', BASE, 'programs/').split()
       if re.search(r'_beta_ver\d\d\.txt$', p)}


def lit(s):
    assert '"' not in s, s
    return '"' + s + '"'


def add_words(name, L, text, title='Help: reading the result'):
    """the list of a page of round 133: ChatGPT's lines, a blank line if there is room, the new lines"""
    k = [i for i, l in enumerate(L) if 'FrNote("%s", {' % title in l]
    assert len(k) == 1, (name, title, k); a = k[0]; b = a
    while '}, "' not in L[b]: b += 1
    m = re.fullmatch(r'(\s*RETURN \w+FrNote\("[^"]*", )\{(.*)\}, ("[^"]*"\);)', ' '.join(x.strip() if i else x for i, x in enumerate(L[a:b + 1])))
    assert m, (name, L[a:b + 1])
    old = re.findall(r'"([^"]*)"', m[2]); new = fr.wrap(text, FONT, WIDTH)
    gap = [''] if len(old) + 1 + len(new) <= ROWS else []
    rows = old + gap + new
    assert len(rows) <= ROWS, (name, 'lines', len(old), len(new))
    assert all(fr.tw(r, FONT) <= WIDTH for r in rows), (name, [r for r in rows if fr.tw(r, FONT) > WIDTH])
    out = [m[1] + '{' + lit(rows[0]) + ',']
    out += ['    ' + lit(r) + ',' for r in rows[1:-1]]
    out += ['    ' + lit(rows[-1]) + '}, ' + m[3]]
    L[a:b + 1] = out
    return dict(kept=old, added=new, blank=bool(gap))


def code_of(l):
    return '' if l.lstrip().startswith('//') else l


def edit(name, L, old, new, font, limit, sample):
    k = [i for i, l in enumerate(L) if old in code_of(l)]
    assert len(k) == 1, (name, 'edit', old, k); i = k[0]
    shown = sample or new.strip('"')
    if limit: assert fr.tw(shown, font) <= limit, (name, shown, fr.tw(shown, font), limit)
    L[i] = L[i].replace(old, new, 1)
    return dict(line=i + 1, old=old, new=new, widest=shown, pixels=int(fr.tw(shown, font)), limit=limit)


def insert(name, L, after, lines, font, limit, texts):
    k = [i for i, l in enumerate(L) if after in code_of(l)]
    assert len(k) == 1, (name, 'insert', after, k); i = k[0]
    assert all(lit(t) in l for t, l in zip(texts, lines)) and len(texts) == len(lines), (name, texts)
    assert all(fr.tw(t, font) <= limit for t in texts), (name, [(t, fr.tw(t, font)) for t in texts])
    L[i + 1:i + 1] = lines
    return dict(line=i + 2, after=after, lines=lines, texts=texts, pixels=[int(fr.tw(t, font)) for t in texts], limit=limit)


def wrap_note(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 118 and cur.strip('/ '): out.append(cur); cur = '//   ' + w
        else: cur = (cur + ' ' + w) if cur.strip() else cur + w
    out.append(cur); return out


def note_text(e, did):
    p = []
    if 'words' in did:
        p.append('the first page of Help ("Help: reading the result") now says, under its sentences, what the short forms on the screens stand for: "%s"' % e['words'])
    if 'open_words' in did:
        p.append('the page at the start now says what the three numbers are: "%s"' % e['open_words'])
    n = len(did.get('edits', [])) + sum(len(x['lines']) for x in did.get('inserts', []))
    if did.get('inserts') and not did.get('edits'):
        p.append('%d new lines of a Help page say in full what its short forms stand for (verify/round135/README.md lists them)' % n)
    elif did.get('edits'):
        p.append('%d line%s of a page say%s a word in full that stood as a short form, or a rule that the page left out (verify/round135/README.md lists them)'
                 % (n, '' if n == 1 else 's', 's' if n == 1 else ''))
    t = '; '.join(p); t = t[0].upper() + t[1:] + '.'
    return 'EVERY SHORT FORM SAID IN WORDS.  ' + t + '  No calculation, key or other page was changed.'


def bump(name, path, L, e, did):
    m = re.search(r'_beta_ver(\d\d)\.txt$', path); old = int(m[1]); o = 'beta ver%02d' % old; nw = 'beta ver%02d' % (old + 1)
    k = [i for i, l in enumerate(L) if l.startswith('// %s (' % o)]; assert len(k) == 1, (name, 'head', k)
    L[k[0]:k[0]] = wrap_note(note_text(e, did), '// %s (%s): Round 135:' % (nw, DAY))
    for i, l in enumerate(L[:12]):
        if re.match(r'^// .*\S.*%s' % o, l) and not l.startswith('// ' + o): L[i] = l.replace(o, nw, 1); break
    c = 0
    for i, l in enumerate(L):
        if l.lstrip().startswith('//') or re.match(r'\s*# ', l): continue          # a comment, of PPL or of the Python inside: its history stays
        code, sep, rest = l.partition('//')
        if o in code: L[i] = code.replace(o, nw) + sep + rest; c += 1
    return old + 1, c


def build(name):
    e = W[name]; path = OLD[name]; raw = git('show', BASE + ':' + path)
    nl = '\r\n' if '\r\n' in raw else '\n'; L = raw.replace('\r\n', '\n').split('\n'); did = {}
    if 'words' in e: did['words'] = add_words(name, L, e['words'])
    if 'open_words' in e: did['open_words'] = add_words(name, L, e['open_words'], name + ': try this first')
    if 'inserts' in e: did['inserts'] = [insert(name, L, *x) for x in e['inserts']]
    if 'edits' in e: did['edits'] = [edit(name, L, *x) for x in e['edits']]
    v, shown = bump(name, path, L, e, did)
    out = 'programs/%s_beta_ver%02d.txt' % (name, v)
    if not DRY:
        for f in glob.glob(os.path.join(REPO, 'programs', name + '_beta_ver??.txt')): os.remove(f)
        open(os.path.join(REPO, out), 'w', encoding='utf-8', newline='').write('\n'.join(L).replace('\n', nl))
    return dict(old=path, file=out, version='beta ver%02d' % v, shown=shown, **did)


if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if not a.startswith('-')] or list(W); done = {}; bad = []
    for n in names:
        try: done[n] = build(n)
        except (AssertionError, KeyError, ValueError, IndexError) as x: bad.append((n, type(x).__name__ + ' ' + repr(x)[:400]))
    if DRY:
        for n, d in done.items():
            w = d.get('words')
            print('%-13s %s' % (n, d['file']) + ('  %d + %d%s lines' % (len(w['kept']), len(w['added']), ' + blank' if w['blank'] else '') if w else ''))
            for r in (w['added'] if w else []): print('      | ' + r)
            for r in (d['open_words']['added'] if 'open_words' in d else []): print('  open| ' + r)
            for x in d.get('inserts', []):
                for t, q in zip(x['texts'], x['pixels']): print('      %4d px of %s: %s' % (q, x['limit'], t))
            for x in d.get('edits', []): print('      %4d px of %s: %s' % (x['pixels'], x['limit'] or '-', x['widest']))
    else:
        f = os.path.join(HERE, 'built.json'); old = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
        old.update(done); json.dump(old, open(f, 'w', encoding='utf-8', newline='\n'), indent=0, ensure_ascii=False)
    print(len(done), 'built;', len(bad), 'not built')
    for b in bad: print('  !!', b)
