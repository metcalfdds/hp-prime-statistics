"""fix_CentralLimit.py: builds CentralLimit beta ver08 from beta ver07 (round 123)"""
from pk import *
S = Prg('CentralLimit', 7); r = S.r
S.head('''// beta ver08 (22 Dec 2026): Round 123: FEWER DRAWINGS IN A RUN.  Roger, 22 Dec 2026, of the eleven changes that the
//   testing had brought up: "Make all 11".  A run of 200 samples drew the dashboard 55 times, after each of the first 20
//   samples and then after every fifth, which takes about 73 s on a G1.  It now draws after each of the first 5
//   samples, and then at 10, 20, 50, 100, 200, 500 and 1,000, and at the end: 10 drawings for 200 samples.  When
//   more than 3 seconds pass without a drawing (a large n on a slow calculator), one is made, so the page never
//   looks stuck.  The samples, the means and the numbers at the end are the same as before for the same random numbers.
''')
r('''// The dashboard is redrawn after EVERY one of the first 20 samples
// (beta 2: the first few means landing one by one is what teaches),
// then about 40 times along the way, so you can watch the
// histogram of means grow.''', '''// The dashboard is redrawn after EVERY one of the first 5 samples
// (beta 2: the first few means landing one by one is what teaches),
// then at 10, 20, 50, 100, 200, 500 and 1,000 (beta ver08), or when 3
// seconds have passed since the last drawing, so you can watch the
// histogram of means grow.''')
r('  smUpd := MAX(1, IP(cltReps/40));\n', '  smUpd := TICKS;                 // beta ver08: when the dashboard was last drawn\n')
r('    IF (smR <= 20 OR (smR MOD smUpd) == 0) AND smR < cltReps THEN\n', '    IF (smR <= 5 OR POS({10, 20, 50, 100, 200, 500, 1000}, smR) > 0 OR TICKS - smUpd > 3000) AND smR < cltReps THEN\n')
r('''      cltDash(1);
    END;
    IF smR < cltReps THEN
''', '''      cltDash(1);
      smUpd := TICKS;
    END;
    IF smR < cltReps THEN
''')
S.save()
META = dict(changed=[('A run draws less, so it is faster.', 'A run of 200 samples used to draw the page 55 times, about 73 seconds on a G1 by the count of steps. It now draws after each of the first 5 samples, then at 10, 20, 50, 100, 200, 500 and 1,000, and at the end: 10 times for 200 samples, about 15 seconds by the same count. If 3 seconds pass without a drawing, one is made, so the page never looks stuck.')],
  same='The samples, the means and every number at the end are the same for the same random numbers. Esc still stops a run at any sample.',
  book=['A sentence that says that the first 20 means land one by one, or how long a run takes, needs the new numbers: the first 5, and about 15 seconds.'],
  choice={'The usual run is 200 samples, drawn one by one at first': ('The usual run is 200 samples; the first 5 are drawn one by one, and then the page is drawn at 10, 20, 50, 100, 200, 500 and 1,000', 'Esc = stop, beside the count of samples')},
  limits='The time was estimated from the count of steps, not measured.',
  steps=['Start, then Samples (200): the first five means land one by one; write down the seconds until the run ends.', 'Samples with n = 100: the page changes at least every few seconds. Press Esc in the middle: "... of 200 samples (stopped)".'])
