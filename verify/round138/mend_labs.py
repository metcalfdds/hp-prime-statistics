#!/usr/bin/env python3
"""mend_labs.py [--dry]: round 138, the code faults that the check of 22 December found in ChatGPT's number-theory labs
(extras/number-theory-chatgpt/) and left.  Seven of the eight labs change; TwinPrimeLab had no fault of this kind.

Each lab is built from the file that main held when the round began (git BASE), so a second run gives the same files.
A change is an exact piece of text replaced by another; each must be found once.  A note at the head of each file says
what changed.  The labs keep ChatGPT's own mark, "Revision 2".  Every message is measured: a message box shows five
lines (tools/msgbox_fit_v1.py); the label of a field of a form may be 98 pixels wide in font 3 (verify/round100)."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'round133')); sys.path.insert(0, os.path.join(REPO, 'tools'))
import fr, msgbox_fit_v1 as mb
BASE = '5a741b1'; DRY = '--dry' in sys.argv; D = 'extras/number-theory-chatgpt/'
WAIT = '  TEXTOUT_P("Please wait; ON aborts.",G1,7,42,1,RGB(23,59,85)); BLIT_P(G0,0,0,G1); WAIT(0.05);\n'

LABS = {
 'CollatzLab': dict(note='999,995,001 was written as "10.000E8": a number is now rounded first and its power of ten chosen after, so it reads "1.000E9". The two shapes and the scale of the Burr XII fit are shown to three significant figures (they were shown to four decimals): the search ends with steps of 0.1%, so further figures are not settled. CL2Fit keeps every figure.', edits=[
  ('  LOCAL ntclv3ex;\n  IF ntclv3v==0 THEN RETURN "0"; END;\n  IF (ABS(ntclv3v)>=10000000) OR (ABS(ntclv3v)<0.001) THEN\n    ntclv3ex:=FLOOR(LOG(ABS(ntclv3v)));\n    RETURN STRING(ROUND(ntclv3v/10^ntclv3ex,3),2,3)+"E"+STRING(ntclv3ex,2,0);\n  END;\n  RETURN STRING(ROUND(ntclv3v,4),2,4);\nEND;\n',
   '  LOCAL ntclv3ex,ntclv3man;\n  IF ntclv3v==0 THEN RETURN "0"; END;\n  IF (ABS(ntclv3v)>=10000000) OR (ABS(ntclv3v)<0.001) THEN\n    ntclv3ex:=FLOOR(LOG(ABS(ntclv3v)));\n    ntclv3man:=ROUND(ntclv3v/10^ntclv3ex,3);\n    // round 138: 999,995,001 rounds to 10.000 here, which is 1.000 with the next power of ten\n    IF ABS(ntclv3man)>=10 THEN ntclv3man:=ntclv3man/10; ntclv3ex:=ntclv3ex+1; END;\n    RETURN STRING(ntclv3man,2,3)+"E"+STRING(ntclv3ex,2,0);\n  END;\n  RETURN STRING(ROUND(ntclv3v,4),2,4);\nEND;\n\n'
   '// round 138: three significant figures, for the shapes and the scale of the Burr XII fit. The pattern\n// search of ntclCL2Estimate ends with steps of 0.1%, so further figures are not settled.\nntclCL2Sig(ntclv26v)\nBEGIN\n  LOCAL ntclv26ex,ntclv26man,ntclv26dec;\n  IF ntclv26v==0 THEN RETURN "0"; END;\n  ntclv26ex:=FLOOR(LOG(ABS(ntclv26v)));\n  ntclv26man:=ROUND(ntclv26v/10^ntclv26ex,2);\n  IF ABS(ntclv26man)>=10 THEN ntclv26man:=ntclv26man/10; ntclv26ex:=ntclv26ex+1; END;\n  IF (ntclv26ex>=7) OR (ntclv26ex<-3) THEN\n    RETURN STRING(ntclv26man,2,2)+"E"+STRING(ntclv26ex,2,0);\n  END;\n  ntclv26dec:=MAX(0,2-ntclv26ex);\n  RETURN STRING(ROUND(ntclv26man*10^ntclv26ex,ntclv26dec),2,ntclv26dec);\nEND;\n'),
  ('"Shape c = "+ntclCL2Fmt(ntclv23fit(1))', '"Shape c = "+ntclCL2Sig(ntclv23fit(1))'),
  ('"Shape k = "+ntclCL2Fmt(ntclv23fit(2))', '"Shape k = "+ntclCL2Sig(ntclv23fit(2))'),
  ('"Scale = "+ntclCL2Fmt(ntclv23fit(3))', '"Scale = "+ntclCL2Sig(ntclv23fit(3))')]),
 'EllipticLab': dict(note='the screen stayed empty while the points were counted (5 to 21 seconds on the older calculator, by the simulation). A page with the title and "Please wait; ON aborts." now stands there; the words are those of the other labs.', edits=[
  ('  ntelv4pts:={};\n  // Enumerate all finite-field affine solutions.\n',
   '  // round 138: a page while the points are counted (the screen stayed empty)\n  DIMGROB_P(G1,320,240,RGB(255,255,255));\n  RECT_P(G1,0,0,319,25,RGB(23,59,85),RGB(23,59,85));\n  TEXTOUT_P("Elliptic curve: finite field",G1,7,3,2,RGB(255,255,255));\n' + WAIT + '  ntelv4pts:={};\n  // Enumerate all finite-field affine solutions.\n')]),
 'EuclidLab': dict(note='modular exponentiation refused a number with "Values outside allowed range." and named no range; the message now names the three ranges of the form. "Fermat tests can be fooled by composites." stood under every answer; it now stands only where the exponent is the modulus less 1, which is the case that is a Fermat test (the example of the form, 7^560 mod 561, is one).', edits=[
  ('MSGBOX("Values outside allowed range.");', 'MSGBOX("Use whole numbers: base 0 to 1000000, exponent 0 to 1000000000 and modulus 2 to 1000000.");'),
  ('  TEXTOUT_P("Fermat tests can be fooled by composites.",G1,7,188,1,RGB(23,59,85));\n',
   '  // round 138: only where the calculation is a Fermat test, a^(n-1) mod n (it stood under every answer)\n  IF nteuv5ex==nteuv5md-1 THEN\n    TEXTOUT_P("Fermat tests can be fooled by composites.",G1,7,188,1,RGB(23,59,85));\n  END;\n')]),
 'GoldbachLab': dict(note='one even integer showed nothing while the primes were found (about 42 seconds for 50,000 on the older calculator, by the simulation): the page "Please wait; ON aborts." now stands there. In a batch that page came after the primes were found; it now comes before.', edits=[
  ('  ntgbv6primes:=ntgbGBSieve(ntgbv6n); ntgbv6nn:=ntgbGBCount(ntgbv6n,ntgbv6primes,1);\n',
   '  // round 138: a page while the primes are found (the screen showed nothing)\n  ntgbGBHead("Goldbach partitions");\n' + WAIT + '  ntgbv6primes:=ntgbGBSieve(ntgbv6n); ntgbv6nn:=ntgbGBCount(ntgbv6n,ntgbv6primes,1);\n'),
  ('  ntgbv7nn:=(ntgbv7hi-ntgbv7lo)/2+1; ntgbv7mat:=MAKEMAT(0,ntgbv7nn,2); ntgbv7primes:=ntgbGBSieve(ntgbv7hi);\n  ntgbv7top:=0; ntgbv7minc:=ntgbv7hi; ntgbv7zeros:=0; ntgbv7maxn:=ntgbv7lo;\n  ntgbGBHead("Counting prime pairs");\n' + WAIT,
   '  // round 138: this page now comes before the primes are found, not after\n  ntgbGBHead("Counting prime pairs");\n' + WAIT + '  ntgbv7nn:=(ntgbv7hi-ntgbv7lo)/2+1; ntgbv7mat:=MAKEMAT(0,ntgbv7nn,2); ntgbv7primes:=ntgbGBSieve(ntgbv7hi);\n  ntgbv7top:=0; ntgbv7minc:=ntgbv7hi; ntgbv7zeros:=0; ntgbv7maxn:=ntgbv7lo;\n')]),
 'PerfectLab': dict(note='the search of odd integers showed no count of its progress (about 16 minutes near 1,000,000 on the older calculator, by the simulation). The page now says "Checked 250 of 5000" after every 250 integers.', edits=[
  ('    IF ntpfv7rel<ntpfv7best THEN ntpfv7best:=ntpfv7rel; ntpfv7at:=ntpfv7n; END;\n  END;\n',
   '    IF ntpfv7rel<ntpfv7best THEN ntpfv7best:=ntpfv7rel; ntpfv7at:=ntpfv7n; END;\n    // round 138: a count of the progress\n    IF (ntpfv7i MOD 250)==0 THEN\n      RECT_P(G1,7,59,311,79,RGB(255,255,255),RGB(255,255,255));\n      TEXTOUT_P("Checked "+STRING(ntpfv7i,2,0)+" of "+STRING(ntpfv7nn,2,0),G1,7,60,1,RGB(23,59,85));\n      BLIT_P(G0,0,0,G1); WAIT(0.001);\n    END;\n  END;\n')]),
 'PrimeLab': dict(note='the line under the plot called the exact count blue; it is drawn in teal, the color of the count above the plot. The line now says "Exact (teal); asymptotic (orange)".', edits=[
  ('"Exact (blue); asymptotic (orange)"', '"Exact (teal); asymptotic (orange)"')]),
 'RiemannLab': dict(note='two labels of the forms were cut on the calculator ("Real part sig...", "Imaginary par..."); they are now "sigma (real):" and "t (imaginary):". A refused entry got "Invalid range." or "Outside supported domain. Avoid sigma near 1."; each of the three forms now names its ranges, with 50 as the largest t.', edits=[
  ('    {"Real part sigma:","Imaginary part t:"},', '    {"sigma (real):","t (imaginary):"},'),
  ('    {"Real part sigma:","Start t:","End t:"},', '    {"sigma (real):","Start t:","End t:"},'),
  ('    MSGBOX("Outside supported domain. Avoid sigma near 1.");', '    MSGBOX("Use sigma from 0.1 to 0.9 or from 1.1 to 3, and t from 0 to 50.");'),
  ('    OR (ntrzv7hi<=ntrzv7lo) THEN MSGBOX("Invalid range."); RETURN 0; END;', '    OR (ntrzv7hi<=ntrzv7lo) THEN MSGBOX("Use sigma from 0.1 to 0.9 or from 1.1 to 3, and t from 0 to 50 with the end above the start."); RETURN 0; END;'),
  ('    OR (ntrzv8hi<=ntrzv8lo) THEN MSGBOX("Invalid range."); RETURN 0; END;', '    OR (ntrzv8hi<=ntrzv8lo) THEN MSGBOX("Use t from 0 to 50, with the end above the start."); RETURN 0; END;')]),
}


def wrap(t, head):
    out = []; cur = head
    for w in t.split():
        if len(cur) + 1 + len(w) > 116: out.append(cur); cur = '//   ' + w
        else: cur = cur + ' ' + w
    out.append(cur); return out


def build(name):
    path = D + name + '_ChatGPT.txt'
    raw = subprocess.run(['git', '-C', REPO, 'show', BASE + ':' + path], capture_output=True, check=True).stdout.decode('utf-8')
    nl = '\r\n' if '\r\n' in raw else '\n'; s = raw.replace('\r\n', '\n'); did = []
    for old, new in LABS[name]['edits']:
        assert s.count(old) == 1, (name, old[:60], s.count(old)); s = s.replace(old, new); did.append(dict(old=old, new=new))
    L = s.split('\n'); assert L[1].startswith('// Revision 2'), L[1]
    k = 2
    while L[k].startswith('// Round 133') or L[k].startswith('//   '): k += 1
    L[k:k] = wrap('code mended, and no calculation changed: ' + LABS[name]['note'], '// Round 138 (23 Dec 2026):')
    s = '\n'.join(L)
    for m in __import__('re').findall(r'MSGBOX\("([^"]*)"\)', '\n'.join(n for _, n in LABS[name]['edits'])):
        assert len(mb.box_lines(m)) <= mb.LINES, (name, m, len(mb.box_lines(m)))
    if name == 'RiemannLab':
        for lab in ('sigma (real):', 't (imaginary):'): assert fr.tw(lab, 3) <= 98, lab
    if not DRY: open(os.path.join(REPO, path), 'w', encoding='utf-8', newline='').write(s.replace('\n', nl))
    return dict(file=path, edits=did, note=LABS[name]['note'])


if __name__ == '__main__':
    done = {n: build(n) for n in LABS}
    for n, d in done.items(): print('%-12s %d changes' % (n, len(d['edits'])))
    if not DRY: json.dump(done, open(os.path.join(HERE, 'labs.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
