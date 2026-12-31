#!/usr/bin/env python3
"""make_site_pages_v6.py -- writes two pages of the GitHub Pages site from the Prime Loader's own catalog, so that they
always name what the Loader carries (18 Dec 2026):

  math-labs/index.html       the Math Labs of math-theory-claude/: a line on each, its web version running on
                             the site (open it in place or on its own page), its program, notes and calculator file,
                             and the Loader's link with the Math Labs already chosen (prime-loader/?labs=1)
  program-index/index.html   the Statisticles as the book groups them: Volume I in its three parts (the Loader's
                             Samples) and Volumes II, III and IV, each program with its name on the calculator, what it
                             does, and its text on GitHub

    python3 tools/make_site_pages_v6.py [prime-loader/PrimeLoader_vNN.html]

v6 (31 Dec 2026, round 152): bigger and brighter Back and Home
buttons (tools/back_home_v2.html).
v5 (30 Dec 2026, round 151): both pages have the disclaimer of tools/disclaimer_v1.txt.
v4 (30 Dec 2026, round 150): a list has a comma before its last "and" or "or", and both pages have a Back button and a
Home button (tools/back_home_v1.html).
v3 (29 Dec 2026, round 149): neither page says how many programs there are, because the number changes.
v2 (29 Dec 2026, round 145): both pages have the icon of the Statisticles (icons/), as every page of the site does.

With no argument it reads the newest prime-loader/PrimeLoader_v*.html.  Run it again whenever the Loader is rebuilt.
The look is the front page's (index.html): the same colours, fonts, cards and footer.
"""
import glob, html, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = 'https://github.com/metcalfdds/hp-prime-statistics'
# A commit that holds the text of every program in the Loader v3u (main when round 134 built it).  It is used only for
# a program whose text is no longer in programs/.  The Loader v4h (round 152) holds today's programs, so every link goes
# to main; when a later round moves a program on before the Loader is built again, put here the commit of main that
# holds the programs of round 150.
LOADER_COMMIT = '36fc23150b0b99eabca63f8009e96ea785bc41ac'

def newest_loader():
    pages = glob.glob(os.path.join(ROOT, 'prime-loader', 'PrimeLoader_v*.html'))
    key = lambda p: [int(x) if x.isdigit() else x for x in re.split(r'(\d+)', os.path.basename(p))]
    return sorted(pages, key=key)[-1]

page = sys.argv[1] if len(sys.argv) > 1 else newest_loader()
t = open(page, encoding='utf-8').read()
m = re.search(r'const CAT = (\{.*?\});\n', t)
if not m:
    sys.exit('STOP: no catalog in %s' % page)
CAT = json.loads(m.group(1))
e = lambda s: html.escape(str(s), quote=True)

HEAD = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<link rel="icon" type="image/png" sizes="32x32" href="../icons/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="../icons/android-icon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="../icons/apple-touch-icon.png">
<!-- Written by tools/make_site_pages_v6.py from the catalog of %(loader)s: edit the script, not this file. -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script id="nowait">/* the page waits for its font no longer than this */setTimeout(()=>{for(const l of document.querySelectorAll('link[rel=stylesheet]'))if(!l.sheet)l.remove();},2500);</script>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Condensed:wght@600&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root { --paper:#f6f8fb; --surface:#ffffff; --ink:#172033; --muted:#5a6478; --line:#d9dfea; --accent:#003cc8; --frame:#c03700;
        --display:"IBM Plex Sans Condensed","Arial Narrow",system-ui,sans-serif; --body:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;
        color-scheme: light; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --paper:#0f1420; --surface:#172033; --ink:#e8edf6; --muted:#9aa6bc;
        --line:#2b3650; --accent:#7d9cff; --frame:#ff8a55; color-scheme: dark; } }
* { box-sizing: border-box; }
html, body { margin: 0; }
body { background: var(--paper); color: var(--ink); font: 16px/1.55 var(--body); }
main { max-width: 860px; margin: 0 auto; padding: 32px 16px 48px; display: grid; gap: 18px; }
h1 { font: 600 2rem/1.15 var(--display); margin: 0; }
h2 { font: 600 1.35rem/1.2 var(--display); margin: 14px 0 0; }
.lead { margin: 0; color: var(--muted); max-width: 68ch; }
.back { margin: 0; font-size: 0.92rem; }
a { color: var(--accent); }
a.card { display: grid; gap: 4px; text-decoration: none; color: var(--ink); background: var(--surface); border: 1.5px solid var(--line);
         border-radius: 10px; padding: 16px 18px; }
a.card:hover, a.card:focus-visible { border-color: var(--accent); outline: none; box-shadow: inset 0 0 0 1.5px var(--accent); }
.card .k { font: 600 0.8rem var(--display); color: var(--frame); letter-spacing: 0.4px; text-transform: uppercase; }
.card .t { font: 600 1.25rem/1.25 var(--display); color: var(--accent); }
.card .d { color: var(--muted); max-width: 70ch; }
.item { background: var(--surface); border: 1.5px solid var(--line); border-radius: 10px; padding: 14px 18px; display: grid; gap: 4px; }
.item .t { font: 600 1.15rem/1.25 var(--display); }
.item .d { color: var(--muted); }
.item .links { font-size: 0.92rem; display: flex; flex-wrap: wrap; gap: 4px 16px; }
.item details { margin-top: 4px; }
.item summary { cursor: pointer; color: var(--accent); font-weight: 500; }
.item iframe { width: 100%%; height: 760px; border: 1.5px solid var(--line); border-radius: 8px; margin-top: 8px; background: #fff; resize: vertical; }
table { border-collapse: collapse; width: 100%%; background: var(--surface); border: 1.5px solid var(--line); border-radius: 10px; overflow: hidden; }
th, td { text-align: left; padding: 8px 12px; border-top: 1px solid var(--line); vertical-align: top; }
th { font: 600 0.8rem var(--display); color: var(--frame); letter-spacing: 0.4px; text-transform: uppercase; border-top: 0; }
td.n { white-space: nowrap; font-weight: 500; }
td.v { white-space: nowrap; color: var(--muted); font-size: 0.9rem; }
@media (max-width: 560px) { th, td { padding: 8px; } td.n, td.v { white-space: normal; } }
@media (max-width: 350px) { td.n { overflow-wrap: anywhere; } }
code { font-size: 0.92em; }
p.note { margin: 0; color: var(--muted); font-size: 0.92rem; max-width: 72ch; }
footer { color: var(--muted); font-size: 0.85rem; max-width: 80ch; }
</style>
</head>
<body>
<main>
  <p class="back"><a href="../">&larr; HP Prime Statistics</a></p>
'''
FOOT = '''
  <footer>Teaching and demonstration aids, provided as-is: not validated for forensic, clinical, or legal use. Free for educational and personal use. &copy; 2026 Roger Metcalf, MBA. Written with AI assistance (Anthropic Claude).
  <p style="margin:.8em 0 0">This page, our books, and our <i>Statisticles</i> are independent works. HP Inc. (formerly Hewlett-Packard Company), Royal Consumer Information Products, Inc., Moravia Consulting spol. s&nbsp;r.o., NumWorks, their affiliates and licensees, and textbook authors and publishers have no affiliation with these works and do not sponsor or endorse them. HP, Hewlett-Packard, and HP Prime are trademarks of HP Development Company, L.P. NumWorks, SPSS, R, Excel, and other product names belong to their respective owners. We use them only to identify the&nbsp;products.</p></footer>
</main>
</body>
</html>
'''
FOOT = FOOT.replace('</body>', open(os.path.join(ROOT, 'tools', 'back_home_v2.html'), encoding='utf-8').read().rstrip() + '\n</body>')      # Back and Home
loader = os.path.basename(page)

def write(rel, body, title):
    out = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # a long program name may break after its underscores, so that the tables fit a phone
    body = re.sub(r'(<td class="n"><a [^>]*>)([^<]+)', lambda m: m.group(1) + m.group(2).replace('_', '_<wbr>'), body)
    open(out, 'w', encoding='utf-8', newline='\n').write(HEAD % {'title': title, 'loader': loader} + body + FOOT)
    print('wrote %s (%s bytes)' % (rel, format(os.path.getsize(out), ',')))

# ---------------------------------------------------------------- the Math Labs
labs = CAT.get('labs') or {}
if not labs:
    sys.exit('STOP: %s carries no Math Labs (it must be v3j or later)' % loader)
LD = 'math-theory-claude'
for k in labs:
    for f in (k + '.txt', k + '_notes.txt', k + '_web.html'):
        if not os.path.exists(os.path.join(ROOT, LD, f)):
            sys.exit('STOP: %s/%s is missing' % (LD, f))
LZ = 'MathLabs_hpprgm.zip'
if sorted(zipfile.ZipFile(os.path.join(ROOT, LD, LZ)).namelist()) != sorted(k + '.hpprgm' for k in labs):
    sys.exit('STOP: %s/%s does not hold exactly the Loader\'s Math Labs' % (LD, LZ))
n = len(labs)
b = []
b.append('  <h1>Math Labs</h1>\n  <p class="note">Part of Volume IV of <i>Statisticles</i>, the advanced programs: number theory, ports to other calculators, and programming.</p>\n')
b.append('  <p class="lead">%d HP Prime programs. %s are on famous problems about whole numbers: ten that nobody has solved yet, and the '
         'Collatz problem, which is unsolved too. LogicLab is a working tool for logic: truth tables, valid arguments, and Venn '
         'diagrams. Each Lab also has a web version that runs right here in your browser, with larger '
         'limits than a calculator allows. Open one under its name, or on a page of its own.</p>\n' % (n, {10: 'Ten', 11: 'Eleven', 12: 'Twelve'}.get(n - ('LogicLab_Claude' in labs), str(n - ('LogicLab_Claude' in labs)))))
b.append('''
  <a class="card" href="../prime-loader/?labs=1">
    <span class="k">Put them on your calculator</span>
    <span class="t">All %d Math Labs, with the HP Prime Loader</span>
    <span class="d">The Loader opens with the Math Labs already chosen. Say which calculator (HP's free Virtual Calculator, or a real HP Prime) and click one button. On a real HP Prime, send the Math Labs by themselves, without any of the book's statistics programs.</span>
  </a>

  <p class="note"><b>Starting a Lab on the calculator:</b> on the Home screen, type its name <b>without parentheses</b>, such as <code>EuclidLab_Claude</code>, and press <kbd>Enter</kbd> (with parentheses the Home screen says Syntax Error). Or press <kbd>Shift</kbd> then <kbd>Program</kbd> (the <kbd>1</kbd> key), move the highlight to the Lab, and tap <b>Run</b>.</p>

  <p class="note">Or by hand: <a href="../%s/%s" download>all %d calculator files in one zip</a>, each already Checked, to copy into the Virtual Calculator's folder or drag onto a calculator in HP's Connectivity Kit.</p>

  <h2>The %d Labs</h2>
''' % (n, LD, LZ, n, n))
for k in sorted(labs, key=str.lower):
    v = labs[k]
    web = '../%s/%s_web.html' % (LD, k)
    b.append('''  <div class="item">
    <span class="t">%(k)s</span>
    <span class="d">%(what)s</span>
    <span class="links"><a href="%(web)s">Web version on its own page</a><a href="%(repo)s/blob/main/%(ld)s/%(k)s.txt">Program (PPL)</a><a href="%(repo)s/blob/main/%(ld)s/%(k)s_notes.txt">Notes and check values</a></span>
    <details><summary>Open the web version here</summary><iframe src="%(web)s" loading="lazy" title="%(k)s, web version"></iframe></details>
  </div>
''' % {'k': e(k), 'what': e(v['what']), 'web': e(web), 'repo': REPO, 'ld': LD})
b.append('''
  <p class="note"><b>Tested:</b> all %d Labs on HP's Virtual Calculator (18 and 19 December 2026; those whose words changed, again on 21 December): each passes Check, every screen was stepped through, and the results match the check values in its notes. They have not yet run on a real G1 or G2. The web versions were checked on 21 December 2026: each was used in a browser at desktop, tablet, and phone sizes, and its numbers were compared with separate calculations.</p>

  <h2>More labs for Volume IV, from ChatGPT and from both of us</h2>
  <p class="note">The same famous problems, written a second and a third way. Roger asked ChatGPT to write its own versions, and then to combine the best of ChatGPT's and Claude's into one program for six of the topics. Comparing the versions is part of Volume IV's lesson on programming: <a href="../math-theory-combined/Statisticles_Three_Versions.pdf">the three-version exercise (PDF)</a> puts one topic on each page. <b>These are still being tested</b>, and they are not in the Loader yet: to try one, open its program below and type or paste it into a new program (the <i>.txt</i> way, below).</p>
  <h3>Combined versions (ChatGPT and Claude)</h3>
  <table>
    <tr><th>Program</th><th>What it does</th></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/CollatzLab_Combined.txt">CollatzLab_Combined</a></td><td>Trace a path, step through the rules, and analyze up to 5,000 starts</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/EuclidLab_Combined.txt">EuclidLab_Combined</a></td><td>Division table, square tiling, B&eacute;zout coefficients, Fibonacci pairs</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/GoldbachLab_Combined.txt">GoldbachLab_Combined</a></td><td>The prime search, both members of each pair, and the comet graph</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/PerfectNumberLab_Combined.txt">PerfectNumberLab_Combined</a></td><td>Divisor ratios, even perfect numbers, amicable pairs, and aliquot chains</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/RiemannLab_Combined.txt">RiemannLab_Combined</a></td><td>Eta and Riemann&ndash;Siegel at a point, candidate zeros, spacings, and prime counts</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/math-theory-combined/programs/TwinPrimeLab_Combined.txt">TwinPrimeLab_Combined</a></td><td>Pair list, prediction, gap histogram, and number grid</td></tr>
  </table>
  <h3>ChatGPT's versions</h3>
  <table>
    <tr><th>Program</th><th>What it does</th></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/CollatzLab_ChatGPT.txt">CollatzLab_ChatGPT</a></td><td>The Collatz problem: single paths, batch runs over many starting numbers</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/EllipticLab_ChatGPT.txt">EllipticLab_ChatGPT</a></td><td>Elliptic curves y&sup2; = x&sup3; + ax + b over a prime field: points and their count</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/EuclidLab_ChatGPT.txt">EuclidLab_ChatGPT</a></td><td>Greatest common divisors and B&eacute;zout coefficients</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/GoldbachLab_ChatGPT.txt">GoldbachLab_ChatGPT</a></td><td>Goldbach's conjecture: list and count the ways to write n = p + q</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/PerfectLab_ChatGPT.txt">PerfectLab_ChatGPT</a></td><td>Divisor sums and perfect numbers</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/PrimeLab_ChatGPT.txt">PrimeLab_ChatGPT</a></td><td>The sieve of Eratosthenes and the prime number theorem</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/RiemannLab_ChatGPT.txt">RiemannLab_ChatGPT</a></td><td>The Riemann zeta function, explored numerically</td></tr>
    <tr><td class="n"><a href="https://github.com/metcalfdds/hp-prime-statistics/blob/main/extras/number-theory-chatgpt/TwinPrimeLab_ChatGPT.txt">TwinPrimeLab_ChatGPT</a></td><td>Twin primes: count the prime pairs two apart</td></tr>
  </table>
  <p class="note">The Math Labs are not among the book's statistics programs; <a href="../program-index/">those are listed here</a>. Their source is in <a href="%s/tree/main/%s">%s/ on GitHub</a>.</p>
''' % (n, REPO, LD, LD))
write('math-labs/index.html', ''.join(b), 'Math Labs: HP Prime Statistics')

# ---------------------------------------------------------------- the programs
P = CAT['programs']
always = CAT.get('always')
parts = [g for g in CAT['groups'] if g['title'].startswith('Volume I (')]
vols = {v['num']: v for v in CAT['volumes']}
seen = set()
b = []
b.append('  <h1>The Statistics Programs</h1>\n')
b.append('  <p class="lead">Every <i>Statisticles</i> program of the book, as the book groups them: Volume I, the course, in the three '
         'parts a typical course takes them in, then Volumes II, III, and IV. Each is listed by the name the calculator\'s Program '
         'Catalog shows; the book leaves off the version label at the end.</p>\n')
b.append('''
  <a class="card" href="../prime-loader/">
    <span class="k">Put them on your calculator</span>
    <span class="t">The HP Prime Loader</span>
    <span class="d">All of them onto the Virtual Calculator at once, or one part of the course (the book calls it a Sample) at a time onto a real HP Prime.</span>
  </a>
''')

def table(names):
    r = ['  <table>\n    <tr><th>On the calculator</th><th>What it does</th><th>Version</th></tr>\n']
    for k in names:
        p = P[k]
        seen.add(k)
        # main keeps only the newest version of a program. When the Loader still holds the one before it, link that very text at the commit that has it.
        at = 'main' if os.path.exists(os.path.join(ROOT, 'programs', p['calc'] + '.txt')) else LOADER_COMMIT
        r.append('    <tr><td class="n"><a href="%s/blob/%s/programs/%s.txt">%s</a></td><td>%s</td><td class="v">%s</td></tr>\n'
                 % (REPO, at, e(p['calc']), e(p['calc']), e(p['what']), e(p['version'])))
    r.append('  </table>\n')
    return ''.join(r)

b.append('\n  <h2>Volume I: %s</h2>\n' % e(vols['I']['words']))
for i, g in enumerate(parts, start=1):
    words = g['title'][len('Volume I ('):-1]
    names = sorted((k for k in g['programs'] if k != always), key=str.lower)
    b.append('  <h2>Volume I, part %d: %s</h2>\n' % (i, e(words)) + table(names))
if always:
    b.append('  <h2>Volume I, every part</h2>\n' + table([always]))
for num in ('II', 'III', 'IV'):
    v = vols[num]
    b.append('  <h2>Volume %s: %s</h2>\n' % (num, e(v['words'])) + table(sorted(v['programs'], key=str.lower)))
if seen != set(P):
    sys.exit('STOP: the index leaves out %s' % sorted(set(P) - seen))
bonus = CAT.get('bonus') or {}
b.append('\n  <p class="note">Each name links to the program\'s text on GitHub. ')
if bonus:
    b.append('Not counted here: the bonus, %s, which the Loader offers under "More choices", and the <a href="../math-labs/">%d Math Labs</a>. '
             % (', '.join('<b>%s</b> (%s)' % (e(v['calc']), e(v['what'])) for v in bonus.values()), n))
b.append('This list is made from the catalog of the Loader, %s.</p>\n' % e(loader))
write('program-index/index.html', ''.join(b), 'The Statistics Programs: HP Prime Statistics')
print('programs listed: %d of %d; Math Labs: %d' % (len(seen), len(P), n))
