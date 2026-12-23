#!/usr/bin/env python3
"""make_record.py LOG BUILT CHECKED -- round 130: prints the table of vc_record.txt from the run's log (time, name, title,
sizes) and the files themselves: the size before, the size after and the SHA-256 of the file that the calculator wrote back.
It stops if a file is missing, or is not larger than the one that went in (then it has no compiled block)."""
import hashlib, os, re, sys
log, built, checked = sys.argv[1:4]
when = {}
for l in open(log, encoding='utf-8', errors='replace'):
    m = re.match(r"(\d\d:\d\d:\d\d) (\w+) \| '([^']*)' \| built (\d+) \| written back (\d+) \|", l)
    if m:
        when[m.group(2)] = m.groups()
print('%-26s %-9s %9s %8s  %s' % ('program', 'done at', 'before', 'after', 'SHA-256 of the file written back'))
n = 0
for f in sorted(os.listdir(checked), key=str.lower):
    k = f[:-7]
    d = open(os.path.join(checked, f), 'rb').read()
    b = os.path.getsize(os.path.join(built, f))
    t = when[k]
    if not (len(d) > b and int(t[3]) == b and int(t[4]) == len(d)):
        sys.exit('STOP: %s: %s' % (k, (b, len(d), t)))
    print('%-26s %-9s %9d %8d  %s' % (k, t[0], b, len(d), hashlib.sha256(d).hexdigest()))
    n += 1
print('%d files' % n)
