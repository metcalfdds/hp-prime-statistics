from common import hp_cipher
file = 'cipherlab/CipherLab3_Claude_web.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/10.56));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='CipherLab3_Claude: The Attack',
 split='<div class="lab">',
 guide=[
  '<p>This Lab plays the eavesdropper against the lock of Part 2. You have only the public number n and the locked message, and you want the two secret primes whose product is n. The Lab tries every odd number, then takes a walk that finds a prime with a greatest common divisor (Pollard\'s rho method). It times both against keys of growing size, fits a line, and stretches the line out to a real key of 2,048 bits.</p>',
  '<p>Use it to see why the lock is safe, and to see what happens when a fitted line is read far outside the data, which Volume I warns against. The time to break a key grows so fast with its size that a key of real size is out of reach of these methods.</p>',
  '<ul><li><b>The small key:</b> two different primes p and q from 11 to 997.</li><li><b>The race:</b> the key to attack, either the key that Part 2 left in this browser, a pasted key, or a check key, and a time limit for one key.</li><li><b>Read the message:</b> a message of up to 450 characters, locked with a key you have broken.</li><li><b>Work against key size:</b> a time limit for one key.</li></ul>',
  '<ul><li>For the small key: n, the locked number c, the tries and turns each method needed, and the walk drawn as the letter rho.</li><li>For the race: the time each of three runners took, or how far each got before the time limit.</li><li>The unlocked message, with q, d and each block.</li><li>A log-scale chart of time against key size, with fitted lines and how many bits double the work.</li><li>The lines stretched out to 2,048 bits, beside the real record of 829 bits in February 2020.</li></ul>',
  '<p>On a log scale, a runner whose work doubles every few bits draws a straight line, and the slope says how fast the work grows. Walking grows more slowly than trying every odd number, but both lines, stretched to 2,048 bits, reach times far longer than the age of the universe. The real record used a better method, a sieve, so the stretched lines are not a forecast. Reading a fitted line far beyond the data can mislead.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The small key', steps=[
  'Type two different primes from 11 to 997 in <b>Prime p</b> and <b>Prime q</b>. The eavesdropper sees only n, e and c.',
  'Follow the first table: trying every odd number until one divides n.',
  'Follow the second table: the walk that finds a prime with a gcd. Read how many tries and turns each method needed.',
  'Look at the rho picture. The gray tail leads into a loop, and the red ring is where the two walkers meet.',
  'Read the last table: with p and q, the lock opens.',
 ]),
 tools=[
  dict(title='The race', steps=[
   'Choose <b>The key to attack</b>. To attack the key from Part 2, open <b>The key made in Part 2</b> and press <b>Use the key Part 2 left here</b>, or paste n and the locked blocks and press <b>Use the pasted key</b>.',
   'Choose <b>How long for one key?</b>.',
   'Press <b>Go</b>. The three runners go after n one after another.',
   'Read how long each one took, or how far it got. Press <b>Stop this runner</b> to stop one early.',
  ]),
  dict(title='Read the message', steps=[
   'Once a runner has found p, read q, then d, then each block unlocked.',
   'Type a new message in the box. It is read at once, because the key stays broken.',
  ]),
  dict(title='Work against key size', steps=[
   'Choose <b>How long for one key?</b>.',
   'Press <b>Run</b>. Each runner climbs through larger keys until one takes longer than the limit.',
   'Press <b>More keys</b> to add a round of new random keys, up to six rounds, or <b>Stop</b>.',
   'Read the fitted lines: how many bits it takes to double the work for trying and for walking.',
  ]),
  dict(title='Stretch the line', steps=[
   'Press <b>Run the measurements</b> if the lines are not yet fitted.',
   'Look at the fitted lines stretched out to 2,048 bits, and read the years for one key.',
   'Compare the walking line at 829 bits with the real record of 2020.',
  ]),
 ],
 warning='A fair warning',
 things='Things to try',
 hp='On the HP Prime',
 refs='For further information',
 hp_html=hp_cipher('CipherLab3_Claude'),
)
