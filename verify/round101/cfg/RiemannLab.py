from common import hp_steps, POST
file = 'math-theory-claude/RiemannLab_Claude_web.html'
c = dict(
 h1='RiemannLab_Claude: the Riemann Hypothesis',
 split='<div class="lab">',
 guide=[
  '<p>This Lab explores Riemann\'s zeta function, &zeta;(s), whose zeros hold the pattern of the prime numbers. The Riemann hypothesis says that every nontrivial zero lies on one line, the critical line, where the real part of s is 1/2. Trillions of zeros have been found, and every one sits on that line, but nobody has proven that they all do. The Lab draws the function along the line, maps the critical strip, finds and counts the zeros, and uses them to count the primes.</p>',
  '<p>Use it to see a famous unsolved problem, and to practice comparing a model with data. The gaps between zeros follow the same distribution as the energy levels of heavy atoms, and the Lab compares them with that model and with random dots. It also compares several estimates of the number of primes with the true count.</p>',
  '<ul><li><b>The line:</b> a stretch of heights from t to t, up to t = 1,000,000. Keep the stretch to 1,000 or less, or to 200 or less above t = 1,000.</li><li><b>Find the zeros:</b> a height T, from 100 to 20,000.</li><li><b>Counting primes:</b> x from 10 to 10,000, and how many zeros to use, set with a slider.</li></ul>',
  '<ul><li>A chart of &zeta; along the critical line, drawn as Hardy\'s Z(t), as the size |&zeta;|, or as a spiral.</li><li>A colored map of the critical strip, with the zeros as dark spots.</li><li>The count of zeros found against Riemann\'s estimate, a histogram of the gaps between neighboring zeros, and a table of the first 15 zeros.</li><li>A chart of the primes up to x with Gauss\'s and Riemann\'s estimates, and a table of how far each estimate misses.</li></ul>',
  '<p>Each place where Z(t) crosses 0 is a zero on the critical line. When the count of zeros found matches Riemann\'s estimate, none were missed off the line. Gaps between zeros follow the random-matrix curve, not the curve for random dots: zeros seem to keep their distance from each other. Adding more zeros to Riemann\'s formula makes the orange curve climb the staircase of the primes more closely.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Along the critical line', steps=[
  'Type where to start in <b>From t =</b> and where to stop in <b>To t =</b>, such as 0 and 50.',
  'Press <b>Z(t)</b>. Each place where the line crosses 0 is a zero of &zeta;.',
  'Drag or move across the chart to read &zeta;(1/2 + i t) at each height.',
  'Press <b>|&zeta;|</b> to see the size of &zeta;, or <b>Spiral</b> to watch &zeta; wind through 0 at each zero.',
  'Press <b>Higher &rarr;</b> or <b>&larr; Lower</b> to move up or down the line.',
 ]),
 tools=[
  dict(title='The critical strip', steps=[
   'Press <b>t from 0 to 60</b> or <b>t from 0 to 120</b>.',
   'Find the dark spots. They are where &zeta; is close to 0.',
   'Check that every dark spot sits on the dashed middle line.',
   'Move across the map to read &zeta; at any point.',
  ]),
  dict(title='Find the zeros', steps=[
   'Press one of the heights, such as <b>T = 1,000</b>.',
   'Compare the zeros found with Riemann\'s estimate on the first chart.',
   'Look at the histogram of the gaps, and compare it with the two curves, random matrices and random dots.',
   'Read the table of the first 15 zeros.',
  ]),
  dict(title='Counting primes with the zeros', steps=[
   'Type how far to count in <b>x up to</b>, from 10 to 10,000.',
   'Look at the blue staircase of the primes, and the estimates li(x) and R(x).',
   'Move the <b>Zeros used</b> slider to the right, and watch the orange curve climb the stairs.',
   'Read the table of how far each estimate misses the true count.',
  ]),
 ],
 things='Things to Try',
 refs='References',
 hp_html=hp_steps('RiemannLab_Claude'),
 post=POST,
)
