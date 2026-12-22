from common import hp_steps
file = 'math-theory-claude/PrimeRaceLab_Claude_web.html'
c = dict(
 pre=[('  <h3 style="margin-top:26px">References</h3>\n  <ul class="refs">', '  <div class="panel"><h3>References</h3><ul class="refs">', 1),
      ('  </ul>\n </div>\n</section>\n\n<footer', '  </ul></div>\n </div>\n</section>\n\n<footer', 1)],
 h1='PrimeRaceLab_Claude: Prime Races',
 split='<div class="lab">',
 guide=[
  '<p>This Lab sorts the prime numbers into teams and counts each team as the numbers grow. With mod 4, the teams are primes of the form 4k + 1 and 4k + 3. With mod 10, the teams are primes ending in 1, 3, 7 and 9. In the long run every team gets an equal proportion of the primes, yet one team stays in front almost all the time. That lopsided race is called Chebyshev\'s bias.</p>',
  '<p>Use it to see the limits of a goodness-of-fit test. The chi-square test looks at the counts at one moment and finds them close to equal, while the race chart shows a small lead held for a very long time. It is also a short tour of a question in number theory that is still being worked on.</p>',
  '<ul><li><b>N:</b> how far to run the race, from 100 to 10,000,000.</li><li><b>The teams:</b> mod 4 or mod 10.</li></ul>',
  '<ul><li>A race chart of how far each team is ahead or behind as x grows.</li><li>A chi-square goodness-of-fit test of the counts against equal proportions, with a bar chart.</li><li>A table of the last digit of each prime against the last digit of the next prime, as row percents or counts.</li></ul>',
  '<p>A large p-value in the last-digit test means the counts are close to equal at N, but the race chart can still show one team ahead nearly the whole way. The 1s team first leads the 3s at x = 26,861. In the neighbor table, if last digits were dealt at random every cell would hold about 25% of its row; a repeat of the same last digit, outlined in red, is far rarer than that.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Run the race', steps=[
  'Type how far to run the race, from 100 to 10,000,000, in <b>Run the race up to N</b>.',
  'Press <b>Mod 4</b> to race 4k + 1 against 4k + 3, or <b>Mod 10</b> to race the last digits 1, 3, 7 and 9.',
  'Look at the chart and find which team is in front most of the time.',
  'Move across the chart to read the counts at each x.',
  'Press <b>Log scale</b> to stretch out the start of the race, and find x = 26,861.',
 ]),
 tools=[
  dict(title='Last-digit test', steps=[
   'Press <b>Mod 10 (df = 3)</b> or <b>Mod 4 (df = 1)</b>. The test uses the same N as the race.',
   'Compare each bar with the black tick on it, the expected count.',
   'Read the chi-square statistic and its p-value.',
   'Go back to the race chart, and ask why the test finds nothing when one team is in front almost all the time.',
  ]),
  dict(title='Neighbor pairs', steps=[
   'Read a row of the table: the last digit of a prime p, against the last digit of the next prime.',
   'Press <b>Row percent</b> to see each cell as a percent of its row, or <b>Counts</b> to see the counts.',
   'Find the cells outlined in red, where the next prime has the same last digit, and compare them with 25%.',
  ]),
 ],
 refs='References',
 hp_html=hp_steps('PrimeRaceLab_Claude'),
 post=[('PrimeRaceLab_Claude, version 1.01, December 21, 2026.', 'PrimeRaceLab_Claude, version 1.01, December 21, 2026. Page layout revised December 21, 2026.', 1)],
)
