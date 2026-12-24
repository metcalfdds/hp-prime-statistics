import io, json, re, sys, zipfile, math
page, pack = sys.argv[1], sys.argv[2]
h = io.open(page, encoding='utf-8').read()
i = h.index('const CAT = ') + len('const CAT = ')
cat, _ = json.JSONDecoder().raw_decode(h[i:])
z = zipfile.ZipFile(pack)
names = {n.split('/')[-1]: n for n in z.namelist()}
def src(n):
    p = cat['programs'][n]
    f = z.read(names[p['files'][0]])
    return f[p['src'][0]:p['src'][1]].decode('utf-16-le').rstrip('\0')
progs = sorted(n for n in cat['programs'] if cat['programs'][n].get('src'))
L = {n: len(src(n)) for n in progs}
CN = lambda n: cat['programs'][n]['calc']
rep = lambda first, each: sum(1 + math.ceil((10 + 2 * len(CN(n)) + 2 * L[n] - first) / each) for n in progs)
room = sum(1 + len(cat['programs'][n]['oldercable']) for n in progs)
out = {'loader': cat['loader'], 'programs': len(progs), 'chars': sum(L.values()), 'g1': rep(55, 63), 'g2': rep(1015, 1023), 'room': room,
       'groups': [[g['id'], g['title'], len(g['programs']), g['chars']] for g in cat['groups']],
       'volumes': [[v['num'], len(v['programs'])] for v in cat['volumes']]}
for n in sys.argv[3:]:
    out[n] = {'chars': L[n], 'calc': CN(n), 'older': cat['programs'][n]['oldercable'], 'what': cat['programs'][n].get('what'),
              'g1': 1 + math.ceil((10 + 2 * len(CN(n)) + 2 * L[n] - 55) / 63), 'g2': 1 + math.ceil((10 + 2 * len(CN(n)) + 2 * L[n] - 1015) / 1023)}
print(json.dumps(out, indent=1))
