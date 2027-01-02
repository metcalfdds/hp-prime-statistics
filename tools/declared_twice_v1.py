#!/usr/bin/env python3
"""declared_twice_v1.py -- names that a program file declares twice outside its routines (round 155, 2 January 2027).

    python3 tools/declared_twice_v1.py FILE [FILE ...]        0 names is the pass; the exit code is 1 when there is one

WHY.  AlarmLab's first file had   LOCAL awMn;   among the colors (the minus sign) and   LOCAL awMn, ...;   again among the numbers of
the chart.  Check on the Virtual Calculator said "Syntax Error", while the harness ran the file, the gate passed it, and case_scan_v3
--strict, which compares names that differ in case, found nothing.  Five small files tried on the same calculator: LOCAL twice, in two
statements or in one, EXPORT and LOCAL, and EXPORT twice are each "Syntax Error"; the same letters in another case pass, so only names
that are spelled exactly alike are reported here.

WHAT IT READS.  Every LOCAL and EXPORT statement that stands outside a routine: the variables of the file, and those that it exports.
A routine's head is no declaration of a variable.  Comments, texts in quotation marks, and #PYTHON blocks are left out.
tools/prime_facts_v1.py (fact 31) uses dup() to refuse such a file in the harness."""
import io, re, sys


def _strip(line):
    """a line without its comment, and with its texts emptied"""
    out, i = '', 0
    while i < len(line):
        if line[i] == '"':
            j = line.find('"', i + 1); j = len(line) - 1 if j < 0 else j
            out += '""'; i = j + 1; continue
        if line.startswith('//', i): break
        out += line[i]; i += 1
    return out


def dup_text(text):
    """([(name, the line of its first declaration, the line of the next one), ...], the number of names declared)"""
    depth, seen, bad, buf, first, py = 0, {}, [], '', 0, False
    for n, raw in enumerate(text.replace('\r\n', '\n').replace('\r', '\n').split('\n'), 1):
        if re.match(r'\s*#PYTHON', raw): py = True
        if py:
            if re.match(r'\s*#END', raw, re.I): py = False
            continue
        s = _strip(raw)
        if depth == 0 and (buf or re.match(r'\s*(LOCAL|EXPORT)\b', s)):
            if not buf: first = n
            buf += ' ' + s
            head = 'EXPORT' in buf and '(' in buf.split(':=')[0]                       # EXPORT Name(...): a routine, not a variable
            if ';' in s or re.search(r'\bBEGIN\b', s) or (head and re.search(r'\)\s*$', s)):
                if not head:
                    body = re.sub(r'^\s*(LOCAL|EXPORT)\s+', '', buf.split(';')[0])
                    while re.search(r'\{[^{}]*\}', body): body = re.sub(r'\{[^{}]*\}', '', body)
                    while re.search(r'\([^()]*\)', body): body = re.sub(r'\([^()]*\)', '', body)
                    for v in body.split(','):
                        v = v.split(':=')[0].strip()
                        if re.fullmatch(r'\w+', v):
                            if v in seen: bad.append((v, seen[v], first))
                            seen.setdefault(v, first)
                buf = ''
        for w in re.findall(r'\b(BEGIN|CASE|IF|IFERR|FOR|WHILE|REPEAT|END|UNTIL)\b', s):
            depth += -1 if w in ('END', 'UNTIL') else 1
    return bad, len(seen)


def dup(path):
    return dup_text(io.open(path, encoding='utf-8', newline='').read())


if __name__ == '__main__':
    total = 0
    for p in sys.argv[1:]:
        bad, n = dup(p); total += len(bad)
        for v, a, b in bad: print('%s: %s is declared on line %d and again on line %d ("Syntax Error" at Check)' % (p.split('/')[-1], v, a, b))
    print('%d files, %d names declared twice' % (len(sys.argv) - 1, total)); sys.exit(1 if total else 0)
