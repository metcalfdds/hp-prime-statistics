# CipherLab (Claude)

Five HP Prime labs about secret writing, for Volume IV, *Advanced Statisticles
& Programming in PPL for the HP Prime*. Statistics breaks the old codes, and
number theory builds the new ones. Each part is one program, with its own
notes and its own web page. Parts 2 to 5 carry a MicroPython block that does
the same work a second way, so the two answers can be compared.

| Part | Program | Version | What it is |
|---|---|---|---|
| 1 | CipherLab1_Claude | 1.01 | Old codes: the shift code, the keyword (Vigenere) code, Enigma and the homophonic code, and what counting letters does to each; evidence weighed in Turing's bans |
| 2 | CipherLab2_Claude | 1.03 | A modern lock: RSA, from a small key worked by hand to a key of up to 2,048 bits made on the calculator (1,024 on a G1) |
| 3 | CipherLab3_Claude | 1.01 | The attack: trying every odd number and Pollard's walk on Part 2's keys, and a fitted line for how the time grows |
| 4 | CipherLab4_Claude | 1.01 | Seals: SHA-256 fingerprints, the bell curve of flipped bits, birthday searches, signing |
| 5 | CipherLab5_Claude | 1.0 | The finale: a sealed, signed and locked message drawn as a QR code, which a phone opens on this site |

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

Every method here is old and public, and the examples were broken long ago,
in the open; textbooks have taught how for decades. The labs do not guess
passwords or get into any computer, phone or account. Lock only your own
messages, to learn. For a real secret, use tested, up-to-date software. Each
program shows this warning as its second About page, and each web page as its
first About panel; the last page of each lists books for further reading.

## Test status

All five were tested on the HP Prime Virtual Calculator on 20 December 2026:
each compiles, every screen was stepped through, and each program's self-test
agrees with a PC model of the same arithmetic. Each web page was checked
against the same model: Part 1 on 4,679 comparisons, Part 2 on 1,067, Part 3
on 3,000, Part 4 on 4,230 and Part 5 on 1,259, with none failing. None has yet
run on a real G1 or G2, so speeds there are unknown, and no phone has yet read
a code from a real calculator's screen. Each notes file says what was fixed
and what is still untested.
