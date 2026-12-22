from common import hp_cipher
file = 'cipherlab/CipherLab4_Claude_web.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/10.56));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='CipherLab4_Claude: Seals',
 split='<div class="lab">',
 guide=[
  '<p>This Lab takes the fingerprint of a message with SHA-256, which mixes any message down to 256 bits. Change one letter and about half of the bits flip, as if 256 coins had been tossed. A thousand changes pile up into the bell curve of Volume I. The birthday surprise shows how long a fingerprint must be, a seal shows that a file has not changed, and a signature shows who sealed it.</p>',
  '<p>Use it to see the binomial and normal distributions, the <i>z</i> test and the chi-square test at work on real data, and to see why a forensic examiner takes the fingerprint (the hash) of a seized drive at once and writes it in the record.</p>',
  '<ul><li><b>A message:</b> up to 450 plain keyboard characters. Every part of the page works on this message.</li><li><b>One change:</b> a letter number and the character it becomes.</li><li><b>The birthday surprise:</b> the people in a room, 2 to 80.</li><li><b>Two notes:</b> a time limit for one size.</li><li><b>A file to seal</b>, and <b>a signing key</b>: the check key, or n and d from Part 2.</li></ul>',
  '<ul><li>The fingerprint as 64 hex digits and as a square of 256 dark and light cells, and each step of the mixing.</li><li>The bits that flip when one letter changes, and how the change spreads through the 64 rounds.</li><li>A histogram of bits flipped over a thousand changes against the binomial curve, with the mean, SD, a <i>z</i> test and a chi-square test, and a test of each bit by itself.</li><li>The probability of a shared birthday, worked out and simulated, with a 95% interval.</li><li>Charts of the work to find two notes with the same short fingerprint, a seal that says whether a file changed, and a signature that anyone can check.</li></ul>',
  '<p>About 128 bits flip for each change, give or take 8, just as 256 fair coins would. Large p-values in the <i>z</i> and chi-square tests mean the flips look like fair coins. Look at 256 bits and a few will look odd by random variation alone. With N possible values, two alike become more likely than not after about 1.18 &times; &radic;N draws, so a fingerprint must be long. A seal that no longer matches says something changed, but not what or where.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The fingerprint', steps=[
  'Type a message in <b>The message</b> box, up to 450 characters. The fingerprint follows as you type.',
  'Read the fingerprint: 64 hex digits, and the same 256 bits as a square of dark and light cells.',
  'Change one letter, even from small to capital, and watch the whole fingerprint change.',
  'Press <b>Next block</b> and <b>Block before</b> to follow each step of the mixing.',
  'Press <b>Time them again</b> to compare the two ways of taking the fingerprint, or <b>Race them over a megabyte</b>.',
 ]),
 tools=[
  dict(title='Change one letter', steps=[
   'Press <b>Next change</b>. One character changes, and the page compares the fingerprints before and after.',
   'Read how many bits changed. Fair coins would flip 128, give or take 8.',
   'Look at the chart of the 64 rounds, and see how fast the change spreads to half of the bits.',
   'To make your own change, type a <b>Letter number</b> and what it <b>Becomes</b>, and press <b>Make this change</b>.',
  ]),
  dict(title='A thousand changes', steps=[
   'Press <b>Run</b> to make 1,000 changes. Press <b>More</b> for 1,000 more, or <b>All the rest</b> for every change the message allows.',
   'Look at the histogram of bits flipped beside the curve for 256 fair coins.',
   'Read the mean and SD, and the <i>z</i> and chi-square tests.',
   'Look at the test of each bit by itself, and count the bits outside the band.',
  ]),
  dict(title='The birthday surprise', steps=[
   'Type the <b>People in the room</b>, from 2 to 80.',
   'Read the probability that two share a birthday, worked out.',
   'Press <b>Fill one room</b>, then <b>&times; 100</b>, <b>&times; 1,000</b> or <b>&times; 10,000</b>, and compare the proportion of rooms with a shared day with the worked-out probability.',
   'Press <b>Clear</b> to start over.',
  ]),
  dict(title='Two notes, one fingerprint', steps=[
   'Choose <b>How long for one size?</b>.',
   'Press <b>Run</b>. Three searches look for two notes with the same short fingerprint, for sizes from 8 bits up.',
   'Press <b>Add a round of new notes</b>, or <b>Stop</b>.',
   'Read the fitted lines: how many bits it takes to double the work.',
   'Press <b>Next pair</b> and <b>Pair before</b> to see two notes that share a short fingerprint.',
  ]),
  dict(title='Seal and check a file', steps=[
   'Press <b>Seal</b> to take the file\'s fingerprint.',
   'Press <b>Tamper</b> to change one character, and try to spot the change yourself.',
   'Press <b>Check</b>. Read whether the fingerprint still matches the seal, and how many bits differ.',
   'Press <b>Undo</b>, and check again.',
  ]),
  dict(title='Sign it', steps=[
   'Use the check key, or open <b>The key made in Part 2</b>, paste n and d, and press <b>Use this key</b>.',
   'Press <b>Sign</b> to make a signature from the fingerprint.',
   'Press <b>Check</b>. Anyone can check the signature with the public key.',
   'Press <b>Tamper</b>, then <b>Check</b> again, and see the check fail.',
  ]),
 ],
 warning='A fair warning',
 things='Things to try',
 hp='On the HP Prime',
 refs='For further information',
 hp_html=hp_cipher('CipherLab4_Claude'),
)
