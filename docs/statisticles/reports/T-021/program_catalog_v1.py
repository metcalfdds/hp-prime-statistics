#!/usr/bin/env python3
"""T-021: the catalog of every Statisticle, candidate, showcase program and the bonus,
read from the repository's own files, so that the book and its website name each
program, its label and its state exactly as the repository has them.

    python3 program_catalog_v1.py REPO OUTDIR

REPO is a checkout of hp-prime-statistics; the script records its commit and checks
that programs/, candidates/ and extras/ there are the same as on origin/main.  It
writes OUTDIR/program_catalog_v1.csv, .json and .md.  It reads, and changes nothing.

Where each fact comes from:
  label, version, file, size, lines   the program file itself
  entry point typed in Home           the file's EXPORT lines that take brackets; an
                                      app (a START() hook) is started from the
                                      Application Library instead
  MicroPython                         a #PYTHON block in the file
  date of this version                the commit that added the file (git log)
  what it does                        the first sentence of its entry in README.md
                                      (showcase and bonus: their folder's README or
                                      the Prime Loader's BONUS table)
  Samples of the Prime Loader         the "groups" table inside PrimeLoader_v2z.html
  chapters                            the book's table of Draft 142, which the
                                      Loader's chapter lists were built from
                                      (verify/round31/book_table_draft142.json)
  change note                         docs/changes/<label>_CHANGES.md (the bonus: extras/sudoku/)
  checked file                        candidates/<label>_checked.zip
The group of a candidate is the plan it was written for, as CLAUDE.md records it.
"""
import csv, json, os, re, subprocess, sys

REPO, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)


def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True, check=True).stdout


HEAD = git('rev-parse', '--short', 'HEAD').strip()
MAIN = git('rev-parse', '--short', 'origin/main').strip()
SAME = subprocess.run(['git', '-C', REPO, 'diff', '--quiet', 'origin/main', 'HEAD', '--',
                       'programs', 'candidates', 'extras']).returncode == 0
assert SAME, 'programs/, candidates/ or extras/ differ from origin/main'

# The plans that the candidates were written for (CLAUDE.md, "What this is").
GROUPS = [
    ('Second volume: forensic statistics', ['LRLab', 'ProfileLab', 'GlassLab', 'TippettLab', 'LineupLab',
                                            'NetLab', 'BenfordLab', 'MetaLab', 'IDLab', 'FDAES']),
    ('Games that show principles of statistics', ['TankLab', 'DiceLab', 'CoinLab', 'MontyLab', 'FishLab',
                                                  'CorrLab']),
    ('Research methods', ['ConfoundLab', 'RTMLab', 'MeasureLab', 'SeriesLab', 'DesignChooser', 'RateLab',
                          'HotSpotLab', 'NetworkLab', 'RRLab', 'GraphLab', 'CheckLab']),
    ('Beyond the Iconic 12C: Doing Business with the Prime', ['FinanceLab']),
]
OPTIONAL = {'RRLab', 'GraphLab', 'CheckLab'}            # the research-methods plan lists these as optional
SHOWCASE_WHAT = {   # CLAUDE.md, "The showcase programs"
    'FieldLab': 'The electric field of charges that a finger places and moves (physics).',
    'TrussLab': 'The forces in the members of a bridge truss under a load (engineering).',
    'MandelLab': 'The Mandelbrot set, drawn by a MicroPython block, with zooming (mathematics).',
}

LABEL = re.compile(r'^(?P<name>[A-Za-z0-9]+)_beta_ver(?P<ver>\d\d)\.txt$')


def files(folder):
    out = []
    for f in sorted(os.listdir(os.path.join(REPO, folder))):
        m = LABEL.match(f)
        if m:
            out.append((m.group('name'), m.group('ver'), folder + '/' + f))
    return out


# ---- README: the first sentence of each program's entry ----
readme = open(os.path.join(REPO, 'README.md'), encoding='utf-8').read().split('\n')


def first_sentence(text):
    # end at ". " or ".)" followed by an upper-case letter, a star or the end; skip common abbreviations
    for m in re.finditer(r'\.(?=\s+[A-Z*\[(]|\s*$)', text):
        before = text[:m.start()]
        if re.search(r'(\be\.g|\bi\.e|\bvs|\bet al|\bcf|\bNo|\bp)$', before):
            continue
        return text[:m.end()].strip()
    return text.strip()


def readme_what(name):
    alias = {'ErrorRate': 'ErrorRate Lab'}.get(name, name)
    for line in readme:
        if line.startswith('**' + alias + '** ('):
            i = line.index('(')
            depth = 0
            for j in range(i, len(line)):
                if line[j] == '(':
                    depth += 1
                elif line[j] == ')':
                    depth -= 1
                    if depth == 0:
                        break
            rest = line[j + 1:].lstrip(':').strip()
            return first_sentence(rest)
    return ''


# ---- the Prime Loader's Samples ----
html = open(os.path.join(REPO, 'prime-loader', 'PrimeLoader_v2z.html'), encoding='utf-8').read()
k = html.index('"groups": [') + len('"groups": ')
depth = 0
for j in range(k, len(html)):
    if html[j] == '[':
        depth += 1
    elif html[j] == ']':
        depth -= 1
        if depth == 0:
            break
SAMPLES = json.loads(html[k:j + 1])
in_sample = {}
for n, g in enumerate(SAMPLES, 1):
    for p in g['programs']:
        in_sample.setdefault(p, []).append('Sample %d (%s)' % (n, g['title']))

book = json.load(open(os.path.join(REPO, 'verify', 'round31', 'book_table_draft142.json'), encoding='utf-8'))
in_book = {k2: v['in_this_book'] for k2, v in book['table'].items()}


def facts(name, ver, path, group):
    text = open(os.path.join(REPO, path), encoding='utf-8').read()
    exports = [(n, re.sub(r'\s*,\s*', ', ', g.strip())) for n, g in
               re.findall(r'^\s*EXPORT\s+([A-Za-z0-9_]+)\s*\(([^)]*)\)', text, flags=re.M)]
    is_app = re.search(r'^START\s*\(\s*\)', text, flags=re.M) is not None
    label = path.rsplit('/', 1)[1][:-4]
    added = git('log', '--diff-filter=A', '--format=%cs', '-1', '--', path).strip()
    note = 'docs/changes/%s_CHANGES.md' % label
    if path.startswith('extras/sudoku/'):
        note = 'extras/sudoku/%s_CHANGES.md' % label
    checked = 'candidates/%s_checked.zip' % label
    return {
        'group': group,
        'name': name,
        'label': label,
        'version': 'beta ver' + ver,
        'file': path,
        'type_in_home': ('(an app: start it from the Application Library)' if is_app else
                         ', '.join('%s(%s)' % e for e in exports)),
        'lines': text.count('\n') + 1,
        'characters': len(text),
        'micropython': 'yes' if '#PYTHON' in text else 'no',
        'this_version_dated': added,
        'what_it_does': '',
        'prime_loader_samples': '; '.join(in_sample.get(name, [])),
        'chapters_draft142': in_book.get(name, ''),
        'change_note': note if os.path.exists(os.path.join(REPO, note)) else '',
        'checked_file': checked if os.path.exists(os.path.join(REPO, checked)) else '',
    }


rows = []
for name, ver, path in files('programs'):
    r = facts(name, ver, path, 'The Statisticles (programs/)')
    r['what_it_does'] = readme_what(name)
    rows.append(r)
cand = {n: (v, p) for n, v, p in files('candidates')}
placed = set()
for title, names in GROUPS:
    for n in names:
        v, p = cand[n]
        r = facts(n, v, p, 'Candidate: ' + title + (' (optional in its plan)' if n in OPTIONAL else ''))
        r['what_it_does'] = readme_what(n)
        rows.append(r)
        placed.add(n)
assert placed == set(cand), sorted(set(cand) ^ placed)
for n, v, p in files('extras/showcase'):
    r = facts(n, v, p, 'Showcase (extras/showcase/)')
    r['what_it_does'] = SHOWCASE_WHAT.get(n, '')
    rows.append(r)
for n, v, p in files('extras/sudoku'):
    r = facts(n, v, p, 'Bonus (extras/sudoku/)')
    m = re.search(r"'Sudoku': \('[^']*', '[^']*', '([^']*)'", open(os.path.join(REPO, 'prime-loader',
                  'build_loader_v2z.py'), encoding='utf-8').read())
    r['what_it_does'] = (m.group(1)[0].upper() + m.group(1)[1:] + '.') if m else ''
    rows.append(r)

missing = [r['name'] for r in rows if not r['what_it_does']]
assert not missing, missing
fields = list(rows[0])
with open(os.path.join(OUT, 'program_catalog_v1.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    w.writerows(rows)
meta = {'repository': 'metcalfdds/hp-prime-statistics', 'read_at_commit': HEAD, 'origin_main': MAIN,
        'programs_candidates_extras_same_as_main': SAME, 'samples': SAMPLES, 'rows': rows}
json.dump(meta, open(os.path.join(OUT, 'program_catalog_v1.json'), 'w', encoding='utf-8'), indent=1,
          ensure_ascii=False)


def cm(n):
    return '{:,}'.format(n)


counts = {}
for r in rows:
    counts[r['group'].split(':')[0].split(' (')[0]] = counts.get(r['group'].split(':')[0].split(' (')[0], 0) + 1
md = []
md.append('Read from `metcalfdds/hp-prime-statistics` at commit `%s`, whose `programs/`, `candidates/` and '
          '`extras/` are the same as `main` at `%s`. %d programs in all: %d *Statisticles* in `programs/`, '
          '%d candidates, %d showcase programs and %d bonus.' % (
              HEAD, MAIN, len(rows), counts.get('The Statisticles', 0), counts.get('Candidate', 0),
              counts.get('Showcase', 0), counts.get('Bonus', 0)))
md.append('')
last = None
for r in rows:
    if r['group'] != last:
        last = r['group']
        md += ['', '### ' + last, '',
               '| Program | Label (its name in the Program Catalog) | Type in Home | Size | This version | What it does |',
               '|---|---|---|---|---|---|']
    size = '%s characters, %s lines%s' % (cm(r['characters']), cm(r['lines']),
                                         '; MicroPython' if r['micropython'] == 'yes' else '')
    home = r['type_in_home'] if r['type_in_home'].startswith('(') else '`%s`' % r['type_in_home']
    md.append('| %s | `%s` | %s | %s | %s | %s |' % (r['name'], r['label'], home.strip('()') if home.startswith('(') else home, size,
                                                        r['this_version_dated'],
                                                        r['what_it_does'].replace('|', '/')))
open(os.path.join(OUT, 'program_catalog_v1_tables.md'), 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print('rows', len(rows), counts, 'head', HEAD, 'main', MAIN)
for r in rows:
    if r['group'].startswith('The Statisticles') and not r['prime_loader_samples']:
        print('NOT IN A SAMPLE:', r['name'])
    if not r['change_note']:
        print('no change note under its label:', r['label'])
    if r['group'].startswith('Candidate') and not r['checked_file']:
        print('no checked file:', r['label'])
