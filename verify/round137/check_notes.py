# check_notes.py: checks of docs/programmer-notes/, the notes for programmers of round 137.  From the repository's root:
#     python3 verify/round137/check_notes.py
# A  the index names every page, and every page is in the index
# B  every file or folder that a page names in code type is in the repository
# C  every routine, variable or command that a page names in code type is in that program's own text
#    (or, for the page on the tools and for names of other programs, somewhere in the repository)
# D  the two parts that come from the repository (history, tests) are what facts_sections.py writes today
#    (the check runs that script, so a part that was out of date is also written anew)
# E  no page holds a path of the author's computer or an e-mail address
import glob, io, json, os, re, subprocess, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
D = 'docs/programmer-notes'; F = json.load(io.open('verify/round137/facts.json', encoding='utf-8'))
ok = bad = 0
def chk(cond, what):
    global ok, bad
    if cond: ok += 1
    else: bad += 1; print('FAIL  ' + what)
def rd(p): return io.open(p, encoding='utf-8', errors='replace').read()
pages = sorted(os.path.basename(p) for p in glob.glob(D + '/*.md')); idx = rd(D + '/README.md')
links = set(re.findall(r'\]\(([\w-]+\.md)\)', idx))
chk(links == set(pages) - {'README.md'}, 'A index and pages differ: %s' % sorted(links ^ (set(pages) - {'README.md'})))
tracked = set(subprocess.run(['git', 'ls-files'], capture_output=True).stdout.decode('utf-8', 'replace').split('\n'))
new = set(p.replace('\\', '/') for p in glob.glob('docs/programmer-notes/*') + glob.glob('verify/round137/*'))
dirs = set(); [dirs.add('/'.join(t.split('/')[:i])) for t in tracked | new for i in range(1, t.count('/') + 1)]
TOP = ('programs/', 'extras/', 'cipherlab/', 'math-theory-claude/', 'math-theory-combined/', 'tools/', 'verify/', 'docs/', 'diagnostics/', 'templates/', 'prime-loader/', 'data-loader/', 'starter-pack/')
def there(path):
    p = path.rstrip('/').replace('`', '')
    if '*' in p or 'N_' in p or '<' in p: return bool(glob.glob(p.replace('N_', '?_').replace('<Name>', '*'))) or bool(glob.glob(re.sub(r'<[^>]*>', '*', p)))
    return p in tracked or p in new or p in dirs or os.path.exists(p)
allsrc = {}
def src_of(name):
    if name not in allsrc:
        if name == 'CipherLab': allsrc[name] = ''.join(rd('cipherlab/CipherLab%d_Claude.txt' % i) for i in range(1, 6)) + rd('cipherlab/README.md')
        elif name in F: allsrc[name] = rd(F[name]['file'])
        else: allsrc[name] = ''
    return allsrc[name]
def in_repo(tok):
    r = subprocess.run(['git', 'grep', '-q', '-F', '-e', tok, '--', '*.txt', '*.py', '*.md', '*.js', '*.json'], capture_output=True)
    return r.returncode == 0
nB = nC = 0
for pg in pages:
    if pg == 'README.md': continue
    name = pg[:-3]; t = rd(D + '/' + pg); hand = re.split(r'<!-- facts:begin', t)[0]; s = src_of(name)
    for tok in sorted(set(re.findall(r'`([^`\n]+)`', hand))):
        if tok.startswith('python3 '): tok = tok.split()[1]            # a command line: its script
        if tok.startswith('.') or ' ' in tok: continue                  # an ending such as .txt, or a line of code
        if tok.endswith('...'):                                         # the first letters of a program's names, as in su...
            nC += 1; chk(re.search(r'(?m)^(EXPORT )?%s\w+\(' % re.escape(tok[:-3]), s) or re.search(r'\b%s\w+' % re.escape(tok[:-3]), s) or in_repo(tok[:-3]), 'C %s: no name begins with %s' % (pg, tok)); continue
        if tok.startswith(TOP) or tok.endswith(('.py', '.md', '.txt', '.js', '.json', '.html', '.R', '.zip')):
            nB += 1; cands = [tok] + [os.path.dirname(F[name]['file']) + '/' + tok] if name in F else [tok]
            if name == 'CipherLab': cands.append('cipherlab/' + tok)
            cands += [d + tok for d in (D + '/', 'tools/', 'verify/standard/', 'verify/standard/tests/', 'verify/round105/test/', 'extras/sudoku/', 'extras/sudoku/build/', 'extras/games/', 'extras/games/build/', 'math-theory-claude/', 'docs/')]
            chk(any(there(c) for c in cands), 'B %s: no such file: %s' % (pg, tok))
        elif re.match(r'^[A-Za-z_][A-Za-z0-9_.]*(\(\))?$', tok) and len(tok) > 2:
            nC += 1; w = tok.replace('()', '')
            chk(w in s or w.lower() in s.lower() and name not in F or in_repo(w), 'C %s: name not found: %s' % (pg, tok))
    low = t.lower()
    chk(not re.search(r'[a-z]:[\\/]+users|/users/|/home/|scratchpad|appdata|@gmail|@outlook|@yahoo', low), 'E %s holds a path of the author\'s computer or an e-mail address' % pg)
# D: the generated parts are current
before = {p: rd(D + '/' + p) for p in pages}
subprocess.run([sys.executable, 'verify/round137/facts_sections.py'], capture_output=True, env=dict(os.environ, PYTHONIOENCODING='utf-8'))
for p in pages: chk(rd(D + '/' + p) == before[p], 'D %s: its history or tests are not what facts_sections.py writes today' % p)
print('pages: %d, file names checked: %d, names of routines and commands checked: %d' % (len(pages), nB, nC))
print('%d checks passed, %d failed' % (ok, bad)); sys.exit(1 if bad else 0)
