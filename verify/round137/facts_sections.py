# facts_sections.py [Name ...]: writes, into each docs/programmer-notes/<Name>.md, the two parts that come
# straight from the repository: its history and its tests.  They stand between the lines
# <!-- facts:begin --> and <!-- facts:end -->; everything else in the file is written by hand and is not touched.
#     python3 verify/round137/gather.py . verify/round137/facts.json     (first: collects the facts; takes a minute)
#     python3 verify/round137/facts_sections.py                          (then: every file that has the two lines)
import datetime, glob, io, json, os, re, subprocess, sys
F = json.load(io.open('verify/round137/facts.json', encoding='utf-8'))
MON = 'January February March April May June July August September October November December'.split()
def day(s, year=True): y, m, d = s[:10].split('-'); return '%d %s%s' % (int(d), MON[int(m) - 1], ' ' + y if year else '')
def git(*a): return subprocess.run(['git'] + list(a), capture_output=True).stdout.decode('utf-8', 'replace')
ALL = [l.split('|', 2) for l in git('log', '--format=%H|%ad|%s', '--date=format:%Y-%m-%d %H:%M').split('\n') if l]
RENAMED = {'FirstDigitLab_Claude': 'BenfordLab_Claude'}
CHK = {}
for l in io.open('verify/round135/all_tests_output.txt', encoding='utf-8'):
    m = re.match(r'(\S+\.py)\s+(\d+) checks, (\d+) failed', l)
    if m: CHK[m.group(1)] = (int(m.group(2)), int(m.group(3)))
def lines(p): return io.open(p, encoding='utf-8', errors='replace').read().count('\n')
def section(name, f, timed=False):
    d = os.path.dirname(f['file']); base = re.sub(r'(_beta_ver\d+|_v\d+[\w.]*|_template_v\d+)$', '', os.path.basename(f['file'])[:-4]); short = base.replace('_Claude', '')
    when, h, subj = f['first'].split('|', 2); o = []; lab = d == 'math-theory-claude'
    o.append('## Its history in the repository\n')
    if name in RENAMED:      # the file's first commit is the renaming; the program came under its first name
        old = RENAMED[name]; w0, h0, s0 = git('log', '--diff-filter=A', '--format=%ad|%h|%s', '--date=format:%Y-%m-%d %H:%M', '--', '%s/%s.txt' % (d, old)).strip().split('\n')[-1].split('|', 2)
        o.append('- **First there:** %s, %s, under its first name, %s (commit `%s`, "%s"). It took its present name on %s (commit `%s`).' % (day(w0), w0[11:], old, h0, s0.lstrip('\ufeff').replace('"', "'"), day(when), h))
        subj = ''
    else:
        subj = subj.lstrip('\ufeff'); o.append('- **First there:** %s, %s (commit `%s`, "%s").' % (day(when), when[11:], h, subj.replace('"', "'")))
    if lab: o.append('- It came into the repository already tested on the Virtual Calculator, as its notes file says, so the repository does not show when work on it began.')
    k = next((i for i, c in enumerate(ALL) if c[0].startswith(h)), None)
    prev = next((c for c in ALL[k + 1:] if not c[2].startswith('Merge ')), None) if k is not None else None
    if prev and short.lower() in subj.lower() and not lab and not timed:     # only where the first commit is this program's own, and the repository is the only record
        a = datetime.datetime.strptime(when, '%Y-%m-%d %H:%M'); b = datetime.datetime.strptime(prev[1], '%Y-%m-%d %H:%M'); g = int((a - b).total_seconds() // 60)
        if 30 <= g < 24 * 60: o.append('- **The commit before it** (merges not counted) was %d h %02d min earlier ("%s"). If work on this program began after that commit, its first version and its tests took at most that long. The repository cannot say more.' % (g // 60, g % 60, prev[2].replace('"', "'")[:110]))
    src = io.open(f['file'], encoding='utf-8').read(); nr = len(re.findall(r'(?m)^BEGIN\b', src)); npy = len(re.findall(r'(?m)^\s*def \w+\(', src))
    o.append('- **Now:** %s, %s lines, %s characters, %d PPL routines%s.' % (f['version'] if f['version'] else 'as its file says', format(f['lines'], ','), format(f['chars'], ','), nr, ' and %d Python functions' % npy if npy else ''))
    o.append('- **Changed on %d days** (%s), in %d commits that touch a file of its name.' % (f['days'], ', '.join(day(x, False) for x in f['day_list']), f['commits']))
    if f['notes']: o.append('- **%d notes of changes**, one for each version: `%s`.' % (len(f['notes']), ('docs/changes/' if os.path.exists('docs/changes/' + f['notes'][-1]) else d + '/') + base + '_*'))
    o.append(('- What was recorded about the time it took is told above.\n' if timed else '- The repository keeps the times of commits, not hours of work. Nobody recorded how long the work took, so no such number is given here.\n'))
    o.append('## Its tests\n')
    main = 'verify/standard/tests/test_%s.py' % short
    if os.path.exists(main):
        c = CHK.get(main); o.append('- **`%s`** (%d lines)%s. It runs the program\'s own text on a PC, key by key, and compares what the screen shows with numbers worked out again in Python.' % (main, lines(main), ': %s checks, %d failed, in the saved run of 23 December 2026' % (format(c[0], ','), c[1]) if c else ''))
    old = sorted(set(glob.glob('verify/round*/test/test_%s*.py' % short) + glob.glob('verify/round*/test_%s*.py' % short)))
    if old: o.append('- **Tests of single rounds** that still run with the others: ' + ', '.join('`%s`%s' % (p.replace('\\', '/'), (' (%d checks)' % CHK[p.replace('\\', '/')][0]) if p.replace('\\', '/') in CHK else '') for p in old) + '.')
    ver = sorted(set(glob.glob('verify/verify_%s_*.py' % short) + glob.glob(d + '/verify_%s*.py' % short)))
    if ver: o.append('- **Older verify scripts**, one for a version, each with its saved output beside it: %d (%s).' % (len(ver), ', '.join('`%s`' % os.path.basename(p) for p in ver[-3:]) + (', the newest three' if len(ver) > 3 else '')))
    mk = sorted(glob.glob('verify/monkey_%s_*' % short) + glob.glob(d + '/monkey_%s_*' % short))
    if mk: o.append('- **Saved runs of random use** (keys, taps, drags and typed values chosen by chance): %d.' % len(mk))
    o.append('- **In the tests of every program:** `verify/standard/tests/test_AllPrograms.py` (random use of each program; no stop, no text over an edge or on another text), `test_FirstRun.py` (the opening page and the first page of Help) and `test_VCCheck.py` (the record of the Check on the Virtual Calculator).')
    v = f.get('virtual'); p = f.get('prime')
    if v: o.append('- **On the Virtual Calculator:** %s.' % v.rstrip('.'))
    if p: o.append('- **On a real HP Prime:** %s.' % p.rstrip('.'))
    return '\n'.join(o) + '\n'
names = sys.argv[1:] or [os.path.basename(p)[:-3] for p in glob.glob('docs/programmer-notes/*.md')]
n = 0
for name in names:
    p = 'docs/programmer-notes/%s.md' % name
    if name not in F or not os.path.exists(p): continue
    t = io.open(p, encoding='utf-8').read()
    if '<!-- facts:begin -->' not in t: continue
    a, b = t.index('<!-- facts:begin -->'), t.index('<!-- facts:end -->')
    t = t[:a] + '<!-- facts:begin -->\n' + section(name, F[name], '## How long it took' in t[:a] or 'how long they took' in t[:a]) + t[b:]
    io.open(p, 'w', encoding='utf-8', newline='\n').write(t); n += 1
# a file about several programs has one pair of lines for each: <!-- facts:begin Name --> and <!-- facts:end Name -->
for p in glob.glob('docs/programmer-notes/*.md'):
    t = io.open(p, encoding='utf-8').read(); t0 = t
    for nm in re.findall(r'<!-- facts:begin (\w+) -->', t):
        if nm not in F: continue
        a = t.index('<!-- facts:begin %s -->' % nm); b = t.index('<!-- facts:end %s -->' % nm)
        s = section(nm, F[nm], True).replace('## Its history in the repository', '## %s: its history in the repository' % nm).replace('## Its tests', '### Its tests')
        t = t[:a] + '<!-- facts:begin %s -->\n' % nm + s + t[b:]
    if t != t0: io.open(p, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('facts_sections: %d files' % n)
