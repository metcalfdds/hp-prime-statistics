"""hlp.py: a help routine that shows its pages one after another becomes one page routine and a loop that starts at any page"""
import re
def split(h, end):
    "h = the old routine's body; returns {page number: its lines}"
    P = re.findall(r'  // ---- (\d+) ----\n(.*?)  (?:hpK := )?%s\(' % end, h, re.S); return {int(k): v for k, v in P}
def join(pg, pre, end, loc='', init=''):
    n = len(pg); o = '// Help page hgI; returns the key that ended it.\n%sHlpPg(hgI)\nBEGIN\n%s%s' % (pre, loc, init)
    for k in sorted(pg): o += '  IF hgI == %d THEN\n%s  END;\n' % (k, ''.join('  ' + l + '\n' for l in pg[k].rstrip('\n').split('\n')))
    return o + '''  RETURN %s(STRING(hgI, 2, 0) + "/%d, right or tap = next page, left = the one before, Esc = back");
END;

// Help opens at page hpP, the one about the screen in sight.
%sHelp(hpP)
BEGIN
  LOCAL hpK;
  WHILE hpP >= 1 AND hpP <= %d DO
    hpK := %sHlpPg(hpP);
    IF hpK == 4 THEN RETURN 0; END;
    IF hpK == 7 THEN hpP := MAX(1, hpP - 1); ELSE hpP := hpP + 1; END;
  END;
  RETURN 0;
END;

''' % (end, n, pre, n, pre)
def loop(S, fn, ok, last, msg, e=None, go=None):
    "the form of routine fn, from its INPUT to the line `last`, comes back after a refusal; ok = the variable that INPUT fills"
    i = S.t.index('\n' + fn + '(') + 1; j = S.t.index('\nEND;\n', i); b = S.t[i:j]; a = b.index('  ' + ok + ' := INPUT('); z = b.index(last, a); m = b[a:z]; pre = ok[:2]; e = e or pre + 'Er'; go = go or pre + 'Go'
    h, t = m.split('  IF ' + ok + ' == 0 THEN RETURN 0; END;\n'); t = re.sub(r'\n    RETURN 0;\n  END;', '\n  END;', t).replace(msg + '(', e + ' := ').replace('");\n', '";\n')
    parts = re.findall(r'  IF (.*?) THEN\n(    .*?;\n)  END;\n', t, re.S); chain = ''.join('  IF DIM(%s) == 0 AND (%s) THEN\n%s  END;\n' % (e, c, x) for c, x in parts)
    assert re.sub(r'  IF .*? THEN\n    .*?;\n  END;\n', '', t, flags=re.S).strip() == '', t
    body = h + '  IF ' + ok + ' == 0 THEN RETURN 0; END;\n  ' + e + ' := "";\n' + chain + '  IF DIM(%s) > 0 THEN %s(%s); ELSE %s := 1; END;\n' % (e, msg, e, go)
    b = b[:a] + '  ' + go + ' := 0;\n  WHILE ' + go + ' == 0 DO\n' + ''.join('  ' + l + '\n' for l in body.rstrip('\n').split('\n')) + '  END;\n' + b[z:]
    k = b.index('BEGIN\n') + 6; b = b[:k] + '  LOCAL %s, %s;\n' % (e, go) + b[k:]; S.t = S.t[:i] + b + S.t[j:]
