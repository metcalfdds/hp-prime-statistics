# rounding_scan.py: round 141.  Every ROUND( and TRUNCATE( in the 65 programs whose number of decimals is worked out (a variable or an
# expression), not written as a plain number from -12 to 12.  The Prime takes 12 decimals at most (tools/prime_facts_v1.py, fact 24).
#     python3 verify/round141/rounding_scan.py > verify/round141/rounding_scan_output.txt      (from the top folder)
# It lists the calls; it does not say which of them can be given more than 12.  ResampLab's, mended in this round, is the one the
# saved tests reached.
import re, glob, os, sys
def args(s, i):                      # the arguments of the call that opens at s[i] == '('
    d = 0; a = []; st = i + 1; q = False
    for j in range(i, len(s)):
        c = s[j]
        if c == '"': q = not q
        if q: continue
        if c in '([{': d += 1
        elif c in ')]}':
            d -= 1
            if d == 0: a.append(s[st:j]); return a
        elif c == ',' and d == 1: a.append(s[st:j]); st = j + 1
    return a
tot = 0; out = {}
for p in sorted(glob.glob('programs/*_beta_ver*.txt')):
    t = open(p, encoding='utf-8').read(); n = os.path.basename(p).split('_beta')[0]
    for ln, line in enumerate(t.split('\n'), 1):
        code = line.split('//')[0]
        for m in re.finditer(r'\b(ROUND|TRUNCATE)\(', code):
            a = args(code, m.end() - 1)
            if len(a) < 2: continue
            d = a[1].strip()
            if re.fullmatch(r'-?\d+', d) and abs(int(d)) <= 12: continue
            out.setdefault(n, []).append((ln, m.group(1), d)); tot += 1
for n in out: print(n, len(out[n]), '; '.join('%d:%s' % (l, d[:28]) for l, f, d in out[n]))
print(tot, 'calls in', len(out), 'programs')
