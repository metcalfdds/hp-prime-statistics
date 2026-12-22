from common import hp_cipher
file = 'cipherlab/index.html'
c = dict(
 pre=[('h1{font-size:clamp(34px,5vw,52px);font-weight:800}', 'h1{font-size:min(clamp(34px,5vw,52px),calc((100vw - 2*max(5vw,16px))/10.56));font-weight:800;overflow-wrap:break-word}', 1),
      ('<a href="#about">About</a>', '<a href="#about">Background</a>', 1)],
 h1='CipherLab5_Claude: The Finale',
 split='<div class="lab">',
 guide=[
  '<p>This Lab puts the four earlier parts together. A message is sealed with its fingerprint (Part 4), signed, locked with the CipherLab key (Part 2) and drawn as a QR code on an HP Prime. A phone reads the code and opens this page, which unlocks the message and checks the signature. The Lab shows each step, from the message to the code words to the squares of the QR code, and then damages the code to see how much it can repair.</p>',
  '<p>Use it to see how the pieces of a real secure message fit together, and to compare a model\'s prediction with an experiment: the Lab damages thousands of codes and counts how many can still be read, with 95% intervals.</p>',
  '<ul><li><b>A message:</b> up to 195 plain keyboard characters, and a signing key.</li><li><b>Digits to open:</b> the digits after the # in the page\'s address, or the sample.</li><li><b>The QR code:</b> the level of repair, and which word to show.</li><li><b>Damage:</b> snow (1% more of the squares at a time) or a patch (5% in one place).</li><li><b>The experiment:</b> how many codes to damage at each amount.</li></ul>',
  '<ul><li>The unlocked message, whether its signature holds, and each block unlocked.</li><li>The fingerprint, the signature, the locked blocks and the envelope of digits.</li><li>The code words in hex with their check words, the eight masks with their scores, and the finished QR code.</li><li>The wrong words in each block after damage, and whether the code still reads.</li><li>A chart of the proportion of codes still read at each amount of damage, against the model, with 95% intervals.</li></ul>',
  '<p>&ldquo;The signature holds&rdquo; means the message came from the holder of the signing key and was not changed on the way. A code reads when no block has more wrong words than half its check words, so a higher level of repair survives more damage. When the black points of the experiment fall on the red curve of the model, the model describes the damage well.</p>',
 ],
 try_intro='Each tool below has numbered steps. Follow them in order, and read what the page shows after each one.',
 tool1=dict(title='Open a message', steps=[
  'Press <b>Try the sample</b>, or type the digits that follow the # in an address in the box and press <b>Open these digits</b>.',
  'Read the message, and whether the signature holds.',
  'Read how many locked blocks there were and what signed them.',
  'Read each block, unlocked, under the message.',
 ]),
 tools=[
  dict(title='Seal, sign and lock', steps=[
   'Type a message of up to 195 characters in <b>The message</b> box, and choose <b>The signing key</b>.',
   'Read its fingerprint, its signature, the locked blocks and the envelope of digits.',
   'Press <b>Tamper</b>, then <b>Check</b>, and see the check fail. Press <b>Undo</b> to put it back.',
  ]),
  dict(title='Into code words', steps=[
   'Choose a <b>Level of repair</b>.',
   'Read the data words in hex: blue for the address, red for the digits, gray for the end mark and filler.',
   'Press <b>Next block</b> and <b>Block before</b> to read each block\'s check words.',
  ]),
  dict(title='Build the code', steps=[
   'Press <b>Next word</b>, <b>Word before</b>, <b>+10</b> or <b>&minus;10</b> to see where each word goes in the squares.',
   'Pick a row of the table of eight masks to see the code under that mask, and read its score.',
   'Find the mask with the lowest score. That is the one the code keeps.',
  ]),
  dict(title='Show it to a phone', steps=[
   'Point a phone\'s camera at the code. Look at the address before you open it.',
   'Or press <b>Open it here</b> to open it on this page, or <b>Copy the address</b>.',
  ]),
  dict(title='Damage and repair', steps=[
   'Press <b>Snow</b> to turn over 1% more of the squares, or tap the code and press <b>Patch</b> to turn over 5% in one place.',
   'Press <b>Read</b>. Read the wrong words in each block, and compare them with the red line.',
   'Press <b>Undo</b> to take back the damage.',
  ]),
  dict(title='How much damage?', steps=[
   'Choose a <b>Level</b> and how many <b>Codes at each amount, each run</b>.',
   'Press <b>Run</b>, and <b>Stop</b> when you have seen enough.',
   'Compare the black points, with their 95% intervals, with the red curve of the model.',
   'Open <b>The counts</b> to see the numbers, or press <b>Clear</b> to start over.',
  ]),
 ],
 warning='A fair warning',
 things='Things to try',
 hp='On the HP Prime',
 refs='For further information',
 refs2='Sources',
 hp_html=hp_cipher('CipherLab5_Claude'),
 post=[(' <h3>Block by block</h3>', ' <p class="subhead">Block by block</p>', 1)],
)
