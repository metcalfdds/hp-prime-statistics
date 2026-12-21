from common import hp_steps
file = 'math-theory-claude/GoldbachLab_Claude_web.html'
c = dict(
 pre=[('  <h3 style="margin-top:18px">References</h3>\n  <ol class="refs">', '  <div class="panel"><h3>References</h3><ol class="refs">', 1),
      ('  </ol>\n </div>\n</section>\n\n<footer', '  </ol></div>\n </div>\n</section>\n\n<footer', 1)],
 h1='GoldbachLab_Claude: Sums of Two Primes',
 split='<div class="rule">',
 guide=[
  '<p>This Lab splits an even number into two primes in every way it can. A prime is a whole number greater than 1 whose only divisors are 1 and itself. Goldbach\'s conjecture says that every even number greater than 2 is the sum of two primes. Every even number checked so far, up to 4 &times; 10<sup>18</sup>, can be split this way, but nobody has proven that every one can.</p>',
  '<p>Use it to see an unsolved problem up close, and to compare actual counts with a model\'s estimate. The Hardy-Littlewood formula predicts how many pairs each even number should have, so you can see how well a model fits data, and why the data fall into bands.</p>',
  '<ul><li><b>One number:</b> an even number from 4 to 2,000,000.</li><li><b>The comet:</b> a lowest and a highest even number, from 4 to 100,000.</li></ul>',
  '<ul><li><b>For one number:</b> every pair of primes that adds up to it, drawn as arcs, with the number of pairs, the first pair, the Hardy-Littlewood estimate, and actual pairs divided by the estimate.</li><li><b>Step by step:</b> each prime tried, and whether it found a pair.</li><li><b>For a range:</b> the Goldbach comet, a dot plot of pairs for each even number, and a chart of actual pairs divided by the estimate.</li></ul>',
  '<p>Every even number you try has at least one pair, which agrees with the conjecture, but trying numbers can never prove it. The number of pairs grows as the numbers grow. Multiples of 3 have about twice as many pairs, which makes the bright bands in the comet. A ratio near 1 means the estimate was close; the ratios scatter less as the numbers grow.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The pairs for one even number', steps=[
  'Type an even number greater than 2 in the <b>Even number</b> box, such as 100.',
  'Look at the arcs. Each arc joins two primes that add up to your number.',
  'Move your pointer or finger across the arcs to read each pair.',
  'Read the boxes: the number of pairs, the estimate, and the first pair.',
  'Press <b><i>n + 2</i></b> or <b><i>n &minus; 2</i></b> to move to the next even number.',
 ]),
 tools=[
  dict(title='Try each prime', steps=[
   'Type an even number in the <b>Even number</b> box.',
   'Press <b>Next prime</b>. The page takes the next prime p and checks whether n &minus; p is also prime.',
   'Keep pressing <b>Next prime</b>, or press <b>Play</b> to let it run.',
   'Look at the marks: a tall green mark found a pair, a short gray mark did not.',
   'Press <b>Start over</b> to begin again.',
  ]),
  dict(title='The Goldbach comet', steps=[
   'Type the lowest even number in <b>From</b> and the highest in <b>To</b>, or press <b>Try 4 to 100,000</b>.',
   'Press <b>Run</b>.',
   'Look at the comet. Red dots are multiples of 3; blue dots are not.',
   'Move across the dots to read an even number and its count of pairs.',
   'Look at the second chart: actual pairs divided by the estimate. A ratio of 1 means the estimate was exactly right.',
  ]),
 ],
 refs='References',
 hp_html=hp_steps('GoldbachLab_Claude'),
 post=[('GoldbachLab_Claude, version 1.0, December 18, 2026.', 'GoldbachLab_Claude, version 1.0, December 18, 2026. Page layout revised December 21, 2026.', 1)],
)
