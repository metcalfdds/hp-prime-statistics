#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""make_beta_bundle_v1.py -- (29 Dec 2026, round 147) ONE ZIP WITH EVERYTHING A STUDENT DOWNLOADS.

Roger, 29 Dec 2026: "just increment each time for a new bundle...next up would be Beta Bundle 3...and the bundle should
contain EVERYTHING a student needs to download".  This tool puts together files that are already in the repository, and
changes none of them:

    starter-pack/HP_Prime_Statistics_Starter_Pack_v*.zip   the programs of the book, Sudoku and the practice data set
    math-theory-claude/MathLabs_hpprgm.zip                 the Math Labs
    cipherlab/CipherLab_hpprgm.zip                         CipherLab
    extras/*/*_checked.zip                                 the casino games, RetroRPN and the showcase programs
    other-calculators/hp50g/Statisticles_Lite_HP50g.zip    the HP 50g programs, with their READ ME FIRST.txt
    other-calculators/numworks/Statisticles_NumWorks.zip   the NumWorks scripts, with theirs
    prime-loader/ and data-loader/                         the pages that their index.html files name
    LICENSE.txt

and it writes the one page of directions, START_HERE.html, from tools/beta_bundle_start_here_v1.html.  It writes
beta-bundle/Statisticles_Beta_Bundle_N.zip, beta-bundle/index.html (a fixed address for the newest bundle, as
starter-pack/index.html is for the pack) and beta-bundle/README.md.  The same sources give the same zip, byte for byte.

    python3 tools/make_beta_bundle_v1.py 3 "29 December 2026"    make bundle 3, after moving the older zip away
    python3 tools/make_beta_bundle_v1.py --check                 is the bundle in beta-bundle/ made of today's files?

A new starter pack or a new Prime Loader or Data Loader takes the next bundle number in the same round; --check fails until then.
"""
import base64, datetime, glob, hashlib, html, io, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = lambda *a: os.path.join(ROOT, *a)
OUT = p('beta-bundle')
SITE = 'https://metcalfdds.github.io/hp-prime-statistics/'
ZIPNAME = re.compile(r'Statisticles_Beta_Bundle_(\d+)\.zip$')


def die(msg):
    sys.exit('make_beta_bundle_v1: ' + msg)


def rd(*a):
    return open(p(*a), 'rb').read()


def text(*a):          # a text file as git keeps it, whatever the checkout did to its line ends
    return rd(*a).replace(b'\r\n', b'\n')


def one(pattern):
    f = sorted(glob.glob(p(*pattern.split('/'))))
    if len(f) != 1:
        die('%s should be one file, and it is %d' % (pattern, len(f)))
    return f[0]


def unzip(path):
    z = zipfile.ZipFile(path)
    if z.testzip():
        die('damaged: ' + path)
    return {i.filename: z.read(i) for i in z.infolist() if not i.is_dir()}


def page_of(folder):   # the page that the folder's index.html sends the browser to
    return re.search(r'([A-Za-z]+Loader_v[0-9a-z]+\.html)', text(folder, 'index.html').decode('utf-8')).group(1)


# where the checked programs of extras/ go, and what the page says of each.  A folder or a program that is not here stops the
# tool, so that no finished program is left out by mistake.
FUN, SHOW = 'Just for fun (optional)', 'Showcase (optional)'
EXTRAS = {'games': FUN, 'retro': FUN, 'showcase': SHOW}
WORDS = {'Roulette': 'every bet’s expected value, and a test of the wheel', 'Blackjack': 'hints for basic strategy, and what it is worth',
         'Keno': 'what its pay table gives back in the long run', 'RetroRPN': 'an old-time calculator, with a stack and a dot-matrix screen',
         'FieldLab': 'the electric field of charges that you drag', 'TrussLab': 'the forces in a truss bridge as a load moves across it',
         'MandelLab': 'the Mandelbrot set, which you zoom in on with a tap', 'SpatterLab': 'bloodstains on a floor, and the lines that lead back to their source',
         'ChaosLab': 'the chaos game: a pattern that random moves draw', 'LorenzLab': 'the Lorenz attractor, and the butterfly effect'}


def need(name, got, want):
    if got != want:
        die('%s: %s expected, %s found' % (name, want, got))


def gather():
    """{name in the bundle: bytes}, without START_HERE.html, and what the directions and the README say about them"""
    files = {}
    packname = one('starter-pack/HP_Prime_Statistics_Starter_Pack_v*.zip')
    loader, data = page_of('prime-loader'), page_of('data-loader')
    page = text('prime-loader', loader)
    s = page.decode('utf-8')
    cat = json.JSONDecoder().raw_decode(s[re.search(r'const CAT\s*=\s*', s).end():])[0]
    need('the pack inside ' + loader, cat['pack'], os.path.basename(packname))
    if not hashlib.sha256(open(packname, 'rb').read()).hexdigest().startswith(cat['pack_sha256']):
        die('the pack inside %s is not the pack in starter-pack/' % loader)

    pack = unzip(packname)
    main = {f: b for f, b in pack.items() if f.startswith('Copy these into Prime/')}
    need('programs of the book', sorted(f.split('/')[1] for f in main), sorted(q['file'] for q in cat['programs'].values()))
    bonus = {f: b for f, b in pack.items() if f.startswith('Bonus (optional)/')}
    sample = {f: b for f, b in pack.items() if f.startswith('Sample data (optional)/')}
    need('files of the pack that have a place in the bundle', len(main) + len(bonus) + len(sample) + 1, len(pack))   # 1: its READ_ME_FIRST.txt
    for f, b in main.items():
        files['HP Prime/' + f] = b
    for f, b in sample.items():
        files['HP Prime/' + f] = b
    for f, b in bonus.items():
        files['HP Prime/%s/%s' % (FUN, f.split('/')[1])] = b
    extra = {}
    for g in sorted(glob.glob(p('extras', '*', '*_checked.zip'))):
        folder = os.path.basename(os.path.dirname(g))
        name = os.path.basename(g).split('_')[0]
        if folder not in EXTRAS or name not in WORDS or name in extra:
            die('a checked program with no place in the bundle: extras/%s/%s' % (folder, os.path.basename(g)))
        extra[name] = EXTRAS[folder]
        for f, b in unzip(g).items():
            if f.endswith('.hpprgm'):
                files['HP Prime/%s/%s' % (EXTRAS[folder], f)] = b
    need('checked programs of extras/', sorted(extra), sorted(WORDS))
    labs = unzip(p('math-theory-claude', 'MathLabs_hpprgm.zip'))
    need('Math Labs', sorted(labs), sorted(q['file'] for q in cat['labs'].values()))
    for f, b in labs.items():
        files['HP Prime/Math Labs (optional)/' + f] = b
    cipher = unzip(p('cipherlab', 'CipherLab_hpprgm.zip'))
    need('CipherLab', sorted(cipher), ['CipherLab%d_Claude.hpprgm' % i for i in range(1, 6)])
    for f, b in cipher.items():
        files['HP Prime/CipherLab (optional)/' + f] = b
    files['HP Prime/Prime Loader.html'] = page
    files['HP Prime/Data Loader.html'] = text('data-loader', data)
    for folder, z, n in (('HP 50g', p('other-calculators', 'hp50g', 'Statisticles_Lite_HP50g.zip'), 7),
                         ('NumWorks', p('other-calculators', 'numworks', 'Statisticles_NumWorks.zip'), 8)):
        got = unzip(z)
        need('files for the ' + folder, len(got), n)
        for f, b in got.items():
            files[folder + '/' + f] = b
    files['LICENSE.txt'] = text('LICENSE.txt').replace(b'\n', b'\r\n')      # for Notepad
    return files, {'cat': cat, 'pack': os.path.basename(packname), 'loader': loader, 'data': data, 'main': len(main), 'extra': extra}


def cipher_words():    # what each part is, from the table in cipherlab/README.md: its first clause
    out = []
    for m in re.finditer(r'^\| \d \| (CipherLab\d)_Claude \| [\d.]+ \| (.+?) \|', text('cipherlab', 'README.md').decode('utf-8'), re.M):
        out.append((m.group(1) + '_Claude', m.group(2)))
    need('parts of CipherLab in its README', len(out), 5)
    return out


def lists(info):
    cat = info['cat']
    esc = lambda t: html.escape(t, quote=False).replace("'", '’')
    cap = lambda t: t[:1].upper() + t[1:]

    def fold(title, rows):
        return '<details>\n<summary>%s</summary>\n<ul>\n%s\n</ul>\n</details>' % (title, '\n'.join('<li><b>%s:</b> %s</li>' % (n, cap(esc(w))) for n, w in rows))
    out, seen = [], 0
    for v in cat['volumes']:
        rows = [(n, cat['programs'][n]['what']) for n in sorted(v['programs'], key=str.lower)]
        seen += len(rows)
        out.append(fold('Volume %s: %d programs' % (v['num'], len(rows)), rows))
    need('programs in the four volumes', seen, info['main'])
    out.append(fold('Math Labs: %d programs' % len(cat['labs']), [(n, q['what']) for n, q in sorted(cat['labs'].items())]))
    out.append(fold('CipherLab: 5 programs', cipher_words()))
    rows = lambda where: [(n, WORDS[n]) for n in WORDS if info['extra'][n] == where]
    out.append(fold('Showcase: %d programs' % len(rows(SHOW)), rows(SHOW)))
    out.append(fold('Just For Fun: %d programs' % (len(rows(FUN)) + 1), [('Sudoku', cat['bonus']['Sudoku']['what'])] + rows(FUN)))
    return '\n'.join(out)


def no_orphans(page):
    """The house style: never one word alone on a last line.  The last two words of each block are joined by a space that
    does not break, unless together they are too long for a phone."""
    def join(seg):
        plain = re.sub(r'<[^>]+>', lambda m: '\x00' * len(m.group(0)), seg)       # tags blanked, places kept
        end = len(plain.rstrip('\x00 \n'))
        k = max(plain.rfind(' ', 0, end), plain.rfind('\n', 0, end))
        if k < 0:
            return seg
        words = html.unescape(plain.replace('\x00', '')).split()
        if len(words) < 3 or len(words[-1]) + len(words[-2]) > 28:
            return seg
        return seg[:k] + '&nbsp;' + seg[k + 1:]

    def block(m):
        return m.group(1) + '<br>'.join(join(x) for x in m.group(3).split('<br>')) + m.group(4)
    return re.sub(r'(<(p|li|dd|dt|td|h1|h2|h3|summary|th)\b[^>]*>)((?:(?!<(?:p|li|dd|dt|td|h1|h2|h3|summary|th|ul|ol)\b).)*?)(</\2>)', block, page, flags=re.S)


def start_here(num, date, info):
    t = text('tools', 'beta_bundle_start_here_v1.html').decode('utf-8')
    for k, v in {'N': num, 'DATE': date, 'P': str(info['main']), 'ICON': base64.b64encode(rd('icons', 'favicon-32.png')).decode(),
                 'LOADER': 'HP%20Prime/Prime%20Loader.html', 'DATALOADER': 'HP%20Prime/Data%20Loader.html', 'LISTS': lists(info)}.items():
        t = t.replace('@@%s@@' % k, v)
    if '@@' in t:
        die('a mark was left in the directions: ' + t[t.index('@@'):][:30])
    head, body = t.split('<body>')
    return (head + '<body>' + no_orphans(body)).encode('utf-8')


def pack_up(files, date):
    when = datetime.datetime.strptime(date, '%d %B %Y').timetuple()[:3] + (12, 0, 0)
    order = lambda f: (f != 'START_HERE.html', f.count('/') == 0 and f != 'START_HERE.html', f.lower())
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in sorted(files, key=order):
            i = zipfile.ZipInfo(f, when)
            i.compress_type = zipfile.ZIP_DEFLATED
            i.create_system = 0
            z.writestr(i, files[f], compresslevel=9)
    return b.getvalue()


INDEX = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Statisticles Beta Bundle %(num)s</title>
<link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="../icons/android-icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">
<meta http-equiv="refresh" content="0; url=%(name)s">
<link rel="canonical" href="%(site)sbeta-bundle/">
<style>body{font:16px/1.5 system-ui,sans-serif;margin:2rem;max-width:44rem;color:#172033;background:#f6f8fb}a{color:#003cc8}p{text-wrap:pretty}@media (prefers-color-scheme:dark){body{color:#e8edf6;background:#0f1420}a{color:#8fabff}}</style>
</head>
<body>
<!-- Written by tools/make_beta_bundle_v1.py: sends the browser on to the newest bundle, so the address .../beta-bundle/ never changes. -->
<h1><i>Statisticles</i> Beta Bundle %(num)s</h1>
<p>The download should start by itself, and the file will be in your Downloads folder. If it doesn’t start, click its&nbsp;name:</p>
<p><a href="%(name)s">%(name)s</a> (%(mb)s&nbsp;MB)</p>
<p>When you have it, right-click it, choose Extract All, and open START_HERE in the new&nbsp;folder.</p>
</body>
</html>
'''

README = '''# *Statisticles* Beta Bundle %(num)s

**[Download the newest bundle](%(site)sbeta-bundle/)** (one zip file, %(mb)s MB). Unzip it with Extract All, and open `START_HERE.html` in the new folder: one page of directions for every calculator we have programs for.

Roger asked for it on 29 December 2026: "the bundle should contain EVERYTHING a student needs to download". So one download holds all of these:

| Folder in the bundle | What it holds | Where it comes from |
|---|---|---|
| `START_HERE.html` | The directions, which also work with no internet | `tools/beta_bundle_start_here_v1.html` |
| `HP Prime/` | `Prime Loader.html` and `Data Loader.html`, which can be opened straight from the folder | [`%(loader)s`](../prime-loader/%(loader)s), [`%(data)s`](../data-loader/%(data)s) |
| `HP Prime/Copy these into Prime/` | The %(main)d *Statisticles*, ready to run | [`%(pack)s`](../starter-pack/) |
| `HP Prime/Math Labs (optional)/` | The twelve Math Labs | [math-theory-claude/](../math-theory-claude/) |
| `HP Prime/CipherLab (optional)/` | The five parts of CipherLab | [cipherlab/](../cipherlab/) |
| `HP Prime/Showcase (optional)/` | The six showcase programs of the programmers' section | [extras/showcase/](../extras/showcase/) |
| `HP Prime/Just for fun (optional)/` | Sudoku, Roulette, Blackjack, Keno and RetroRPN | the starter pack, [extras/games/](../extras/games/) and [extras/retro/](../extras/retro/) |
| `HP Prime/Sample data (optional)/` | `M1.hpmat`, the practice data set | the starter pack |
| `HP 50g/` | Six small programs, with their own `READ ME FIRST.txt` | [other-calculators/hp50g/](../other-calculators/hp50g/) |
| `NumWorks/` | Five small programs in seven files, with their own `READ ME FIRST.txt` | [other-calculators/numworks/](../other-calculators/numworks/) |
| `LICENSE.txt` | The terms of use | [LICENSE.txt](../LICENSE.txt) |

Every file is the one already published in those folders, byte for byte. `python3 tools/make_beta_bundle_v1.py --check` compares them again.

## What is not in it

- **HP's own software.** The Virtual Calculator and the Connectivity Kit belong to HP, so the directions link to them.
- **What needs no download:** the web versions of the Math Labs and CipherLab.
- **What is for programmers:** the program text, the Python tools, the templates, the test scripts and the diagnostics.
- **Work still under review:** the candidates, ChatGPT's number-theory labs and the labs that combine two versions.
- **The launcher for Windows**, because browsers often block a download that holds script files.

## The number

Each new bundle takes the next number and holds everything, so a student needs only the newest one. A new starter pack, Prime Loader or Data Loader takes the next bundle number in the same round. The address [%(site)sbeta-bundle/](%(site)sbeta-bundle/) always gives the newest bundle.

| | |
|---|---|
| Bundle | %(num)s, %(date)s |
| File | `%(name)s`, %(size)s bytes, %(count)d files |
| SHA-256 | `%(sha)s` |
'''


def check():
    z = one('beta-bundle/Statisticles_Beta_Bundle_*.zip')
    num = ZIPNAME.search(z).group(1)
    got, bad = unzip(z), []
    files, info = gather()
    date = re.search(r'made on (\d+ \w+ \d{4})', re.sub(r'&nbsp;', ' ', got['START_HERE.html'].decode('utf-8'))).group(1)
    files['START_HERE.html'] = start_here(num, date, info)
    for f in sorted(set(files) | set(got)):
        if f not in got:
            bad.append('not in the bundle: ' + f)
        elif f not in files:
            bad.append('no source for: ' + f)
        elif got[f] != files[f]:
            bad.append('differs from its source: ' + f)
    sha = hashlib.sha256(open(z, 'rb').read()).hexdigest()
    if os.path.basename(z) not in text('beta-bundle', 'index.html').decode('utf-8'):
        bad.append('beta-bundle/index.html names another file')
    if sha not in text('beta-bundle', 'README.md').decode('utf-8'):
        bad.append('beta-bundle/README.md has another SHA-256')
    for b in bad:
        print('FAIL', b)
    print('Beta Bundle %s: %d files compared with their sources, %d wrong' % (num, len(got), len(bad)))
    sys.exit(1 if bad else 0)


def main():
    if '--check' in sys.argv:
        check()
    if len(sys.argv) != 3 or not sys.argv[1].isdigit():
        die('give the number and the date, as in: 3 "29 December 2026"')
    num, date = sys.argv[1], sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    name = 'Statisticles_Beta_Bundle_%s.zip' % num
    other = [f for f in os.listdir(OUT) if f.endswith('.zip') and f != name]
    if other:
        die('move the older bundle away first: ' + ', '.join(other))
    files, info = gather()
    files['START_HERE.html'] = start_here(num, date, info)
    blob = pack_up(files, date)
    d = dict(info, num=num, date=date, name=name, site=SITE, mb='%.1f' % (len(blob) / 1e6), size=format(len(blob), ','), count=len(files), sha=hashlib.sha256(blob).hexdigest())
    open(os.path.join(OUT, name), 'wb').write(blob)
    for f, t in (('index.html', INDEX), ('README.md', README)):
        with open(os.path.join(OUT, f), 'w', encoding='utf-8', newline='\n') as h:
            h.write(t % d)
    print('%s: %d files, %s bytes, SHA-256 %s' % (name, len(files), d['size'], d['sha']))


main()
