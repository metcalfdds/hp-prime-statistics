#!/usr/bin/env python3
"""apply_wording.py -- puts ChatGPT's 130 replacements for JuryLab into the text inputs of beta ver01, once.

The replacements (chatgpt_wording.json) are JuryLab's part of "Volume_III_Court_Labs_Wording_2026-12-25.json" in the shared log's folder, unchanged.
Each names a line of the ver01 file, the old string and the new one; in the template also which double-quoted string of the line it is.
Every place is found in the ver01 text first, and each old string must stand exactly where the list says.

    python3 verify/jurylab_ver02/apply_wording.py DIR     writes words.py and JuryLab_template.txt, with the new words and nothing else, into DIR"""
import io, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); V1 = os.path.join(os.path.dirname(HERE), 'jurylab_ver01')


def words(which):
    "-> the ver01 file `which` with ChatGPT's words, and how many were put in"
    src = [s for s in json.load(open(os.path.join(HERE, 'chatgpt_wording.json'), encoding='utf-8')) if s['path'].endswith(which)][0]
    L = io.open(os.path.join(V1, which), encoding='utf-8').read().split('\n'); n = 0
    for i in sorted({r['line'] for r in src['replace']}):
        rs = [r for r in src['replace'] if r['line'] == i]; a = L[i - 1]
        if which == 'words.py':
            for r in rs:
                if a.count(r['old']) != 1: sys.exit('line %d: the old string stands %d times' % (i, a.count(r['old'])))
                if '"' in r['new']: sys.exit('line %d: a double quote' % i)
                a = a.replace(r['old'], r['new']); n += 1
        else:
            spans = [m.span(1) for m in re.finditer(r'"([^"]*)"', a)]
            for r in sorted(rs, key=lambda r: -r['literal']):
                s, e = spans[r['literal'] - 1]
                if a[s:e] != r['old']: sys.exit('line %d, string %d is not the old one' % (i, r['literal']))
                a = a[:s] + r['new'] + a[e:]; n += 1
        L[i - 1] = a
    return '\n'.join(L), n


if __name__ == '__main__':
    for w in ('words.py', 'JuryLab_template.txt'):
        t, n = words(w); io.open(os.path.join(sys.argv[1], w), 'w', encoding='utf-8', newline='\n').write(t); print(w, n, 'replacements')
