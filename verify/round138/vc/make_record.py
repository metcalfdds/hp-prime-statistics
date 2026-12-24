#!/usr/bin/env python3
"""make_record.py LOGDIR BUILT CHECKED -- round 138 (as round 136 did): prints the table of vc_record.txt from the five calculators' logs
(log_1.txt to log_5.txt: name | time | closed | built N | written back M | ...) and from the files themselves: the size
before, the size after and the SHA-256 of the file that the calculator wrote back.  It stops if a file is missing, is
not larger than the one that went in (then it has no compiled block), or does not have the sizes that its log line has."""
import glob, hashlib, os, re, sys
logs, built, checked = sys.argv[1:4]
when = {}
for p in sorted(glob.glob(os.path.join(logs, 'log_[1-5].txt'))):
    c = os.path.basename(p)[4]
    for l in open(p, encoding='utf-8', errors='replace'):
        m = re.match(r'(\w+) \| (\d\d:\d\d:\d\d) \| closed True \| built (\d+) \| written back (\d+) \|', l)
        if m:
            when[m.group(1)] = (m.group(2), int(m.group(3)), int(m.group(4)), c)
print('%-26s %-4s %-9s %9s %8s  %s' % ('program', 'calc', 'done at', 'before', 'after', 'SHA-256 of the file written back'))
n = 0
for f in sorted(os.listdir(checked), key=str.lower):
    k = f[:-7]
    d = open(os.path.join(checked, f), 'rb').read()
    b = os.path.getsize(os.path.join(built, f))
    t = when[k]
    if not (len(d) > b and t[1] == b and t[2] == len(d)):
        sys.exit('STOP: %s: %s' % (k, (b, len(d), t)))
    print('%-26s %-4s %-9s %9d %8d  %s' % (k, t[3], t[0], b, len(d), hashlib.sha256(d).hexdigest()))
    n += 1
print('%d files' % n)
