#!/usr/bin/env python3
"""update_results.py -- writes round 138 into verify/standard/results.json.
python3 verify/round138/update_results.py, then python3 verify/standard/make_table.py.  A second run changes nothing.

The five programs of built.json: the new file, the version, the date and what was seen on the Virtual Calculator
(calculator.json; calculator_check.md is the account).  HelloDice: v3, and its open point becomes a mended fault.
ChatGPT's seven labs that round 138 mended in code: each open point that is mended leaves "open" and is listed under
"fixed"; a point of the standard that failed only for those faults now reads "pass" (LABS below says which, and why);
what the round left (the pages that explain the words, which are ChatGPT's to write, and the times on a G1) stays open."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, '..', 'standard', 'results.json')
B = json.load(open(os.path.join(HERE, 'built.json'), encoding='utf-8'))
SEEN = json.load(open(os.path.join(HERE, 'calculator.json'), encoding='utf-8'))
DAY = '23 Dec 2026'; ISO = '2026-12-23'; MARK = 'round 138'
# lab: (points that now pass, [(start of the open point that is mended, what was wrong, why)], {start of an open point: its new words})
LABS = {
 'CollatzLab_ChatGPT': ({'2': 'pass'}, [
    ('999,995,001 is written', '999,995,001 was written as "10.000E8"', 'The number was rounded after its power of ten was chosen; it is now rounded first, and reads 1.000E9'),
    ('The k and the scale of the Burr XII fit', 'The shapes and the scale of the Burr XII fit were shown to 4 decimals, though only 2 or 3 of their figures are settled', 'The page printed every number alike; c, k and the scale now show three significant figures, and the list CL2Fit keeps every figure')], {}),
 'EllipticLab_ChatGPT': ({}, [
    ('By the simulation, on the older calculator (G1): the screen stays empty', 'The screen stayed empty while the points were counted (5 to 21 seconds on a G1, by the simulation)', 'Nothing was drawn between the form and the answer; a page now says "Please wait; ON aborts."')],
    {}),
 'EuclidLab_ChatGPT': ({'1': 'pass'}, [
    ('Modular exponentiation refuses', 'Modular exponentiation refused a number with "Values outside allowed range." and did not name the range', 'The message was written without the limits; it now gives all three'),
    ('"Fermat tests can be fooled by composites."', '"Fermat tests can be fooled by composites." stood under every answer', 'The line was drawn each time; it is now drawn only when the exponent is the modulus less 1, which is the case that is a Fermat test')],
    {'No page explains the words': 'No page explains the words (a Fermat test among them), the limits or their reasons; the limits stand on the forms and in the messages only.'}),
 'GoldbachLab_ChatGPT': ({}, [
    ('By the simulation, on the older calculator (G1): 50,000 shows nothing', 'For one number, nothing was shown while the primes were found (about 42 seconds for 50,000 on a G1, by the simulation); for a batch the page came only after them', 'The page that asks to wait was drawn after the primes were found, or not at all; it is now drawn first')], {}),
 'PerfectLab_ChatGPT': ({}, [
    ('By the simulation, on the older calculator (G1): the odd numbers near 1,000,000', 'A long search showed no sign of progress (about 16 minutes for the odd numbers near 1,000,000 on a G1, by the simulation)', 'Nothing was drawn during the search; the page now counts the integers checked, every 250')],
    {}),
 'PrimeLab_ChatGPT': ({}, [
    ('The line called blue is drawn in teal', 'The line under the plot called the exact count blue; it is drawn in teal', 'The words were not changed when the color was')],
    {}),
 'RiemannLab_ChatGPT': ({'1': 'pass'}, [
    ('A range that is refused gets', 'An entry that was refused got "Invalid range." or "Outside supported domain. Avoid sigma near 1."; that 50 is the largest t was not said', 'The messages were written without the limits; each of the three now gives them'),
    ('Two labels of a form are cut', 'Two labels of a form were cut on the calculator ("Real part sig...", "Imaginary par...")', 'A form shows about 98 pixels of a label, and these were 102 and 107; they now read "sigma (real):" and "t (imaginary):"')], {}),
}
ADD = {'EllipticLab_ChatGPT': ['By the simulation, on the older calculator (G1): the points take 5 to 21 seconds to count.'],
       'GoldbachLab_ChatGPT': ['By the simulation, on the older calculator (G1): the primes to 50,000 take about 42 seconds.'],
       'PerfectLab_ChatGPT': ['By the simulation, on the older calculator (G1): the odd numbers near 1,000,000 take about 16 minutes.'],
       'PrimeLab_ChatGPT': ['"asymptotic" is not explained.']}

raw = open(F, 'rb').read().decode('utf-8'); D = json.loads(raw); done = 0
for x in D:
    n = x['name']; b = B.get(n)
    if b is not None and x['version'] != b['version']:
        old = x['virtual'].split(' (')[0]
        x['file'] = b['file']; x['version'] = b['version']; x['date'] = ISO
        x['virtual'] = '%s: %s, %s (%s)' % (b['version'], SEEN[n], DAY, old); done += 1
    if n == 'HelloDice' and x['version'] != 'v3':
        x['file'] = 'templates/HelloDice_v3.txt'; x['version'] = 'v3'; x['date'] = ISO
        x['virtual'] = 'v3: %s, %s (%s)' % (SEEN[n], DAY, x['virtual'].split(' (')[0])
        x['open'] = [o for o in x['open'] if not o.startswith('A comment says')]
        x['fixed'].append({'date': ISO, 'what': 'A comment said "a list of 12 zeros, one for each sum"; there are 11 sums', 'cause': 'The list has 12 places so that a sum can be its own place number; place 1 is never used. The comment now says so'}); done += 1
    if n in LABS and MARK not in x['virtual']:
        pts, mended, reworded = LABS[n]
        for start, what, cause in mended:
            hit = [o for o in x['open'] if o.startswith(start)]; assert len(hit) == 1, (n, start)
            x['open'].remove(hit[0]); x['fixed'].append({'date': ISO, 'what': what, 'cause': cause})
        for start, new in reworded.items():
            i = next(i for i, o in enumerate(x['open']) if o.startswith(start)); x['open'][i] = new
        x['open'] += ADD.get(n, []); x['points'].update(pts); x['date'] = ISO
        was = x['virtual'].split(' (')[0]
        x['virtual'] = '%s, %s: %s, %s (%s)' % (x['version'], MARK, SEEN[n], DAY, was if was != 'not checked in this version' else 'before: not checked')
        x['limits'] = x['limits'].replace('Everything ran in a simulation on a PC, not on a calculator.', 'The four points ran in a simulation on a PC; of the calculator, only what the column says.')
        done += 1
IND = next((len(l) - len(l.lstrip(' ')) for l in raw.split('\n')[1:2]), None)
t = json.dumps(D, ensure_ascii=False, indent=IND if IND else None)
open(F, 'w', encoding='utf-8', newline='').write((t + ('\n' if raw.endswith('\n') else '')).replace('\n', '\r\n' if '\r\n' in raw else '\n'))
print('%d entries written' % done)
