from common import hp_cipher
file = 'cipherlab/CipherLab2_Claude_web.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/10.56));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='CipherLab2_Claude: A Modern Lock',
 split='<div class="lab">',
 guide=[
  '<p>This Lab builds the public-key lock known as RSA. It makes a key from two large primes, locks a message with the public key, which anyone may see, and unlocks it with the private key, which only its owner holds. Then it counts the letters of the locked text, as Part 1 did, and finds nothing to count.</p>',
  '<p>Use it to see how the lock behind secure web pages works, and to use the chi-square test and the index of coincidence to show that the locked text looks like random letters. Euclid\'s algorithm, from the Math Labs, is the tool that finds the private key.</p>',
  '<ul><li><b>The small lock:</b> two primes p and q from 11 to 997, a lock number e that shares no factor with (p &minus; 1)(q &minus; 1), and a number m to lock.</li><li><b>A real key:</b> how large a key to make.</li><li><b>A message:</b> up to 450 characters.</li><li><b>A second opinion:</b> a base, a power and a modulus, or the numbers of block 1.</li></ul>',
  '<ul><li>For the small lock: n, the secret f, the private number d, the locked number c, and the steps of Euclid\'s algorithm.</li><li>For a real key: the two secret primes, the public key n and e, the private key d, their sizes, and the time taken.</li><li>Each block of the message as text, as one number, locked, and unlocked again.</li><li>A chart of the locked letters beside English, chi-square against equal counts with its p-value, the index of coincidence, and a chart of runs of new keys.</li><li>The same block locked by two routines, to check that their answers agree.</li></ul>',
  '<p>When the locked letters come out with a large p-value against equal counts and an index of coincidence near 0.0385, they look like random letters, so counting has nothing to work with. About 1 key in 20 lands over the 5% line by random variation alone. When the two routines agree digit for digit, the arithmetic is right. The lock is safe only as long as nobody can find p and q from n, which Part 3 tries.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='The small lock', steps=[
  'Type two primes from 11 to 997 in <b>Prime p</b> and <b>Prime q</b>.',
  'Type a <b>Lock number e</b> that shares no factor with (p &minus; 1) &times; (q &minus; 1).',
  'Type a <b>Number to lock, m</b>.',
  'Read n, f, the private number d and the locked number c.',
  'Follow the tables: Euclid\'s algorithm finds d, the lock gives c, and the unlock gives m back.',
 ]),
 tools=[
  dict(title='Make a key', steps=[
   'Choose <b>How large a key?</b>.',
   'Press <b>New key of this size</b>.',
   'Read the two secret primes, the public key n and e, and the private key d.',
   'Read the bits and digits in n, and the time the key took in this browser.',
  ]),
  dict(title='Lock and unlock the message', steps=[
   'Type a message in <b>The message</b> box, up to 450 characters.',
   'Press <b>&#9654;</b> and <b>&#9664;</b> to move from block to block.',
   'For each block, follow it from text, to one number, to the locked number, and back to text.',
   'Read the times to lock them all and to unlock them all.',
   'Press <b>Copy n and the locked blocks for Part 3</b> to carry them to the attack in CipherLab3_Claude.',
  ]),
  dict(title='Count the letters', steps=[
   'Look at the chart of the locked letters beside English. The bars come out nearly flat.',
   'Read chi-square against equal counts, its p-value, and the index of coincidence.',
   'Press <b>+1 key</b> or <b>+20 keys</b> to lock the same message with new keys. Each key adds a mark to the Runs chart.',
   'Count the red marks over the 5% line, and press <b>Stop</b> or <b>Start over</b>.',
  ]),
  dict(title='A second opinion', steps=[
   'Compare block 1 locked two ways: bits from the left and bits from the right.',
   'Press <b>Fill in: lock block 1</b> or <b>Fill in: unlock it</b>, or type your own <b>Base</b>, <b>Power</b> and <b>Modulus</b>.',
   'Press <b>Work it out</b>, and check that the two answers agree.',
  ]),
 ],
 warning='A fair warning',
 things='Things to try',
 hp='On the HP Prime',
 refs='For further information',
 hp_html=hp_cipher('CipherLab2_Claude'),
)
