"""make_docs_r84b.py : the second part of round 84 (14 December 2026, 15:02 to 15:10).  No program changed.

Roger, 15:02: "Do you have an issue of sometimes when you "Enter new app name" that numbers don't enter correctly?
like for version 02 it would enter "Z" instead...a RESET clears it, but I don;t know why that happens".
The Save box's line was tried on the cloud Virtual Calculator (captures/name_box_*.png).  Exact, counted
replacements; run once, after make_docs_r84.py.
"""

def sub(path, a, b, n=1):
    s = open(path, encoding='utf-8').read()
    assert s.count(a) == n, (path, a[:60], s.count(a))
    open(path, 'w', encoding='utf-8').write(s.replace(a, b))


LL = 'docs/lessons-learned_v7zzzr.md'
A = "- **Roger, 14 Dec 2026: \"Why click reset? THat removes the Central Limit app\"**"
B = '''- **A digit that comes out as a letter in a name box means that the keyboard is in alpha lock, and one press of Alpha ends the lock** (§16; Roger, 14 Dec 2026: "for version 02 it would enter "Z" instead...a RESET clears it, but I don;t know why that happens"). On the cloud Virtual Calculator, on the line of the Save box (`verify/round84/captures/name_box_alpha_lock_1.png` and `_2.png`):
  - Alpha, Alpha (the uppercase lock), 7, 2 gave "QZ"; then one press of Alpha, and 2 gave "2";
  - Alpha, Alpha, Shift, Alpha (the lowercase lock), 7, 2 gave "qz"; then one press of Alpha, and 2 gave "2";
  - with no lock, one press of Alpha makes only the next key a letter: Alpha, 2 gave "Z", and the 2 after it gave "2".
  The letters on the digit keys are a quotation mark (0), Y (1) and Z (2). A reset ends the lock as well, which is why Roger's reset cleared it, but one press of Alpha is enough. Letters typed from the PC keyboard did not leave the calculator in alpha lock this time: lowercase letters, capitals typed with Shift, and Caps Lock on all gave "02" as digits (`name_box_typed_from_PC_keyboard.png`), where on 17 Oct 2026 PC typing did leave it locked ("Typing", below). So what turned the lock on in Roger's case is not known; pressing Alpha twice to type a name of many letters is the usual way.
'''
sub(LL, A, B + A)
sub(LL, "A reset that the steps need is made before the app is made.\n",
    "A reset that the steps need is made before the app is made. A digit that comes out as a letter in the name means alpha lock: Del, one press of Alpha, and the digit again.\n")

RD = 'README.md'
sub(RD, "Type the name `CentralLimit_beta_ver02` → **OK** twice. The copy has Statistics 1Var's icon, a bar chart.",
    "Type the name `CentralLimit_beta_ver02` → **OK** twice. If a digit comes out as a letter (2 as Z, 1 as Y), the keyboard is in alpha lock, which pressing Alpha twice turns on: press **Del** to remove the letter, press **Alpha** once to end the lock, and type the digit again (no reset is needed). The copy has Statistics 1Var's icon, a bar chart.")

VR = 'verify/round84/README.md'
sub(VR, "## What was not tried\n", '''## The name box: digits that came out as letters (15:02)

Roger: "Do you have an issue of sometimes when you "Enter new app name" that numbers don't enter correctly?  like for version 02 it would enter "Z" instead...a RESET clears it, but I don;t know why that happens".

On the cloud Virtual Calculator, on the line of the Save box (Statistics 1Var highlighted, Save, then keys; nothing was saved, and each line was cancelled):

| Keys | The line showed |
|---|---|
| Alpha, Alpha (uppercase lock), 7, 2 | QZ |
| then Alpha once, 2 | QZ2 |
| then the PC keyboard's 2 | QZ22 |
| Alpha, Alpha, Shift, Alpha (lowercase lock), 7, 2 | qz |
| then Alpha once, 2 | qz2 |
| then Alpha once, 2 | qz2Z (with no lock, one Alpha makes the next key a letter) |
| then 2 | qz2Z2 |
| from the PC keyboard: ver02 | ver02 |
| from the PC keyboard, capitals and _ typed with Shift: CentralLimit_beta_ver02 | CentralLimit_beta_ver02 |
| from the PC keyboard with Caps Lock on: ab02 | ab02 |

So a 2 that comes out as Z is alpha lock, one press of Alpha ends it, and a reset ends it too. The PC keyboard did not turn the lock on today, although on 17 October 2026 it did (`docs/dev/emulator-round1-2026-10-17.md`). The captures are `captures/name_box_*.png`.

## What was not tried
''')
sub(VR, "- A G1 or a G2. Everything here is the Virtual Calculator.\n",
    "- A G1 or a G2. Everything here is the Virtual Calculator, the keys of the name box included.\n")
print('done')
