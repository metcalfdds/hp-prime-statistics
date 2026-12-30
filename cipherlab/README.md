# CipherLab (Claude)

Five HP Prime labs about secret writing, for Volume IV, *Advanced Statisticles
& Programming in PPL for the HP Prime*. Statistics breaks the old codes, and
number theory builds the new ones. Each part is one program, with its own
notes and its own web page. Parts 2 to 5 carry a MicroPython block that does
the same work a second way, so the two answers can be compared.

| Part | Program | Version | What it is |
|---|---|---|---|
| 1 | CipherLab1_Claude | 1.07 | Old codes: the shift code, the keyword (Vigenere) code, Enigma, and the homophonic code, and what counting letters does to each; evidence weighed in Turing's bans |
| 2 | CipherLab2_Claude | 1.09 | A modern lock: RSA, from a small key worked by hand to a key of up to 2,048 bits made on the calculator (1,024 on a G1) |
| 3 | CipherLab3_Claude | 1.06 | The attack: trying every odd number and Pollard's walk on Part 2's keys, and a fitted line for how the time grows |
| 4 | CipherLab4_Claude | 1.07 | Seals: SHA-256 fingerprints, the bell curve of flipped bits, birthday searches, signing |
| 5 | CipherLab5_Claude | 1.06 | The finale: a sealed, signed, and locked message drawn as a QR code, which a phone opens on this site |

## PPL, the CAS, and MicroPython together

The HP Prime has three ways to compute, and CipherLab uses all three. Each
part is one PPL program. Parts 2 to 5 also call the calculator's CAS and
carry a MicroPython program inside, and they hand work back and forth among
the three while they run. Part 1 is PPL alone.

Each of the three does something the others cannot:

- **PPL** (the Home side) is the calculator's own programming language. It
  draws the screens, reads keys and taps, runs the menus and forms, and has
  the statistics built in (`CHISQUARE_CDF`, `BINOMIAL_CDF`,
  `STUDENT_ICDF`). But a Home number keeps only 12 digits exactly.
- **The CAS** keeps whole numbers exact at any length. A 2,048-bit key has
  617 digits. The CAS finds its primes (`nextprime`) and its private
  number (`iegcd`), and locks and unlocks with it (`powmod`).
- **MicroPython** runs loops faster than PPL, has whole numbers of any
  length of its own, and has built-in modules such as `uhashlib` (SHA-256
  in machine code). On the Virtual Calculator, Part 3's PPL runner tried
  about 2.2 million odd numbers a second, and its Python runner 10 to 25
  million.

And two programs written apart that agree are good evidence that both are
right. Parts 2, 4, and 5 show a second working-out beside the first and say
whether the two agree: digit for digit, bit for bit, or square for square.

### Who does what

| Part | PPL | The CAS | MicroPython |
|---|---|---|---|
| 1 | Everything: the four codes, the letter counts, chi-square, Turing's weights of evidence | Not used | Not used |
| 2 | Screens, menus, and touch keys; the small lock worked by hand (every product under 10^12, so Home keeps it exact); all the statistics; the random digits (`RANDINT`) | The real key (`nextprime`, `iegcd`, the checks); locking and unlocking (`horner`, `powmod`); each locked block in base 26, for counting | A second opinion: locks and unlocks one block with its own square-and-multiply, and checks the key four ways |
| 3 | The race and the charts; the first runner (trying odd numbers, on keys of up to 12 digits); every fitted line and interval | Makes the keys; the fourth runner (`ifactors`); checks every factor reported in the race; reads the message | Two runners: trying odd numbers, and Pollard's walk in Brent's form |
| 4 | SHA-256 written out in 32-bit words; all the statistics; the birthday rooms; stands in for Python when it gives no answer | Signing and checking a signature (`horner`, `powmod`) | SHA-256 twice more (written out, and the built-in `uhashlib`); a thousand one-letter changes; the three searches, with a table of 20,000 notes; its own check of a signature |
| 5 | Builds, masks, damages, reads, and repairs the QR code; SHA-256; all the statistics | Signs and locks the envelope, and opens it on Check | Builds the whole code again and scores the eight masks; the long damage experiment; reads a damaged code; opens the envelope with its own whole numbers |

### How the three hand off

The same few moves do all the work, in every part. Part 2's names are used
here; Parts 3, 4, and 5 have the same routines, named C3, C4, and C5.

1. **PPL to the CAS.** One routine, `C2Cas(cmdS)`, makes every CAS call. It
   builds the text `CAS("string(...)")`, runs it with `EXPR`, and turns the
   answer into text with `STRING`. Because `string()` makes the CAS answer
   in text, a whole number of any size arrives with every digit; the pair
   of quotes that `STRING` adds is dropped. `IFERR` turns a failure into
   the text `"ERR"`.
2. **Big numbers stay in the CAS.** `C2Do(cmdS)` sends an assignment
   multiplied by 0, such as `(c2zn:=c2zp*c2zq)*0`, so the value stays in
   a CAS variable and only `"0"` comes back. PPL asks for the digits only
   when it needs them, and keeps them as text (`C2_N`, `C2_D`). The CAS
   variables have a prefix of their own (`c2z...`) and are purged on Quit,
   so the CAS is left as it was found.
3. **Numbers going into the CAS** are written out digit by digit
   (`C2Dig`), so that no display setting can change them. Part 5 also drops
   leading zeros, since its comment warns that the CAS may read such a
   number in base 8.
4. **A check at start-up.** Each part asks the CAS for 2^64 + 1 and needs
   all 20 digits back. Parts 2, 3, and 5 stop with a message if they do not
   come back; Part 4 carries on but will not open Sign It.
5. **PPL to Python.** PPL puts the job in an exported Home variable: the
   block's digits in `C2_PyM` in Part 2, and a short job text in `C3_Job`,
   `C4_Job`, and `C5_Job`. Then it runs `PYTHON(c2Py)` inside `IFERR`.
   Nothing is passed in the call itself.
6. **Python reads from PPL.** The block begins
   `from hpprime import eval as ppl`. Then `ppl('ASC(C2_N)')` gives the
   text's character codes, which Python turns back into a string and then,
   with `int()`, into a whole number of any length. The comment calls the
   codes "the safe way across". Python reads the clock (`TICKS`) and the
   keys (`GETKEY`) the same way, so its times are on PPL's clock.
7. **Python answers.** Python calls an exported PPL function by name:
   `ppl('C2PYGOT("' + str(c) + '",' + ...)`. The big number travels in
   quotes, as digits. `C2PYGOT` stores the answers and sets a flag. Because
   it is exported, the Program Catalog's Run lists two functions; choose
   `CipherLab2_Claude`, the first one.
8. **Python can call back while it runs.** In the long runs of Parts 3, 4,
   and 5, PPL acts on each answer while Python is still working: `C3PYGOT`
   and `C4PYGOT` plot each point on the chart, and `C5PYGOT` moves the
   progress bar, and then Python goes on.
9. **When Python does not answer.** If `PYTHON()` fails, or the answer
   function is never called, the screen says that Python did not answer.
   In Part 2 the CAS's answer stands; in Parts 4 and 5 PPL does the work
   itself, on a smaller scale. Python's optional modules are imported inside
   `try`: without `uhashlib`, Python uses its own SHA-256, written out;
   without `urandom`, the `random` module.
10. **Keys.** In Parts 3, 4, and 5, Python looks at the keys (`keyboard()`
    and `GETKEY`) so that a key press can stop a long run, and when
    `PYTHON()` returns, PPL empties the key buffer, so the key that stopped
    Python is not taken as the next choice. In Parts 3 and 4, Python first
    waits for the Enter that started it to be let go.

What none of them does: the CAS and Python do no statistics; Python draws
nothing, prints nothing, never calls the CAS, and sets no Home variable
itself. Every answer goes back through its part's `PYGOT` function.

### Where to look in the code

| Part | CAS calls | MicroPython block | Answers come back | Python is started |
|---|---|---|---|---|
| 2 | `C2Cas` line 436, `C2Do` 454 | lines 119-200 | `C2PYGOT` line 203 | line 2006, in `C2PyScr` (A Second Opinion) |
| 3 | `C3Cas` 718, `C3Do` 736 | lines 127-333 | `C3PYGOT` 452 | `C3RunPy` 1175 |
| 4 | `C4Cas` 872, `C4Do` 890 | lines 134-521 | `C4PYGOT` 656 | `C4RunPy` 1236 |
| 5 | `C5Cas` 1535, `C5Do` 1553 | lines 150-1184 | `C5PYGOT` 1352 | `C5RunPy` 1993 |

Each part's notes file has a section, "PPL, the CAS, and MicroPython in this
part", that follows one screen's work through all three.

## Files

- `CipherLabN_Claude.txt`: the HP Prime program, to paste into a new program
- `CipherLabN_Claude_notes.txt`: what each screen does, check values, what was tested, and books for further reading
- `CipherLabN_Claude_web.html` (Parts 1 to 4) and `index.html` (Part 5): the web pages. `index.html` is the page the finale's QR codes open, at
  [metcalfdds.github.io/hp-prime-statistics/cipherlab/](https://metcalfdds.github.io/hp-prime-statistics/cipherlab/)
- `CipherLab_hpprgm.zip`: the five programs as calculator files, `CipherLabN_Claude.hpprgm`,
  each copied out of the Virtual Calculator after Check and before it ever ran, so it runs with no Check

The notes also name a `screens` folder (pictures from the Virtual Calculator)
and a `dev` folder (the builds and the checks against a PC model). Those stay
in the author's working folder and are not in this repository.

## Loading and running

Copy a file from `CipherLab_hpprgm.zip` to the calculator with the HP
Connectivity Kit. Or, in the Kit or on the Virtual Calculator, make a new
program with the part's name, for example `CipherLab1_Claude`, paste the whole
`.txt` file over the editor's contents, and press Check.

On the Home screen, type the name **without parentheses**, for example
`CipherLab1_Claude`, and press Enter. You can also open the Program Catalog,
select the program, and press Run.

## A fair warning

The techniques demonstrated here are well-known, existing methods that are
taught in many cryptography books. They are old and public, and the examples
were broken long ago. The labs do not guess
passwords or get into any computer, phone, or account. Lock only your own
messages, to learn. For a real secret, use tested, up-to-date software. Each
program shows this warning as its second About page, and each web page under
its first heading, "What it does"; the last page of each lists books for
further reading.

## Test status

All five were tested on the HP Prime Virtual Calculator on 20 December 2026:
each compiles, every screen was stepped through, and each program's self-test
agrees with a PC model of the same arithmetic. Each web page was checked
against the same model: Part 1 on 4,679 comparisons, Part 2 on 1,067, Part 3
on 3,000, Part 4 on 4,230, and Part 5 on 1,259, with none failing. None has yet
run on a real G1 or G2, so speeds there are unknown, and no phone has yet read
a code from a real calculator's screen. Each notes file says what was fixed
and what is still untested.

On 21 December 2026, Parts 1, 2, 4, and 5 took their next versions (1.02, 1.04,
1.02 and 1.01): their screens, notes, and web pages say "probability" and
"proportion" where they said "chance" and "share", as the other Statisticles
do (Roger, 21 December 2026). Only words in quotation marks and comments
changed; every changed screen line was measured with the Virtual Calculator's
glyph widths, and none is wider than the screen. The same day each was
Checked on the Virtual Calculator ("No errors in the program") and run there
through every screen whose words changed, with no line cut off
(`verify/round101/`), and
`CipherLab_hpprgm.zip` holds the checked files (Part 3 is the 20 December
file, unchanged). The coded example message (the dental
examiner's report) is unchanged, because its words are the plain text that
the Labs lock and count.

Later on 21 December 2026, the five web pages took the heading plan of the
Math Labs (`math-theory-claude/README.md`): one H1, "CipherLabN_Claude:
subtitle", then What it does (with the fair warning in a box at its top), When
you would use it, What goes in, What comes out, What the results mean, Try
this (each part an H3 with numbered steps), Background, On the HP Prime and
References. Every part keeps its markup, ids, and script. The programs did not
change.

The same evening the five web pages were used as a student uses them: read,
followed step by step, given right and wrong entries, on a desk, a tablet, and
a phone, by mouse, finger, and keyboard, and their numbers were worked out
again elsewhere. What was found is mended (`verify/round106/`), again without
a change to the programs.

Still on 21 December 2026, all five parts took their next versions (1.03, 1.05,
1.02, 1.03, and 1.02): the page A Fair Warning, the notes, and the web pages now
begin their warning with one sentence, the same in all five: "The techniques demonstrated here are well-known,
existing methods that are taught in many
cryptography books." (Roger, 21 December 2026). Nothing
else changed in the programs. Each was Checked on the Virtual Calculator ("No
errors in the program"), and the page was seen there with nothing cut off
(`verify/round108/`). `CipherLab_hpprgm.zip` holds the checked files.

On 22 December 2026 all five parts took their next versions (1.04, 1.06, 1.03,
1.04 and 1.03), held to the four-point standard of the repository
(`verify/standard/README.md`): unusual entries tried, the screen checked
against numbers worked out elsewhere, choices explained on the screen, and
saved tests. Each page has a Help key now, and a few results were wrong or
could mislead; `verify/round122/README.md` lists them. The same day each was
Checked on the Virtual Calculator ("No errors in the program"), and
`CipherLab_hpprgm.zip` holds the checked files (`verify/round128/`).
The web pages were not changed.

Later that day all five parts took one more version (1.05, 1.07, 1.04, 1.05, and
1.04) for small faults that the check on the Virtual Calculator had found
(`verify/round127/README.md`). Two touch keys of Part 1's Enigma have new names,
Text and Lamps (they were Message and Machine), and one of Part 5's damage page
is called Stats (it was Numbers): the old words were wider than their keys. The
web pages were not changed. Each was Checked on the Virtual Calculator on
23 December 2026 ("No errors in the program"), and `CipherLab_hpprgm.zip`
held the checked files (`verify/round130/`).

On 29 December 2026 all five parts took their next versions (1.06, 1.08, 1.05, 1.06, and
1.05; round 148, `verify/round148/README.md`): every instruction on their screens is
a whole sentence that says what to press, tap, or type. No calculation was changed,
and the web pages were not changed. Each was Checked on the Virtual Calculator
that day ("No errors in the program"), and `CipherLab_hpprgm.zip` held the
checked files.

On 30 December 2026 all five parts took their next versions (1.07, 1.09, 1.06, 1.07, and
1.06; round 150, `verify/round150/README.md`): a list on their screens has a comma
before its last "and" or "or". No calculation was changed. Each was Checked on the
Virtual Calculator that day ("No errors in the program"), and
`CipherLab_hpprgm.zip` holds the checked files. The web pages have the comma too,
and two floating buttons, Back and Home.
