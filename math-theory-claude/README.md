# Math Theory Labs (Claude)

Twelve HP Prime labs: eleven on famous problems in number theory and computing
(ten unsolved problems and the Collatz conjecture) and LogicLab, a working tool
for truth tables, arguments and Venn diagrams. Each lab has three files:

- `<Name>Lab_Claude.txt`: the HP Prime program (PPL), to paste into a new program
- `<Name>Lab_Claude_notes.txt`: what each screen does, check values, test notes and references
- `<Name>Lab_Claude_web.html`: a web page on the same ideas, with larger limits

`MathLabs_hpprgm.zip` holds each lab as a calculator file, `<Name>Lab_Claude.hpprgm`,
already Checked on the Virtual Calculator, so it runs with no Check. The
[Math Labs page](https://metcalfdds.github.io/hp-prime-statistics/math-labs/) on
the site runs every web version, and the
[HP Prime Loader](https://metcalfdds.github.io/hp-prime-statistics/prime-loader/?labs=1)
puts all twelve on a calculator ("More choices", "Add the 12 Math Labs").

| Lab | Topic |
|---|---|
| BenfordLab_Claude | Benford's law: how often each leading digit appears |
| CollatzLab_Claude | The Collatz (3n + 1) problem |
| EuclidLab_Claude | Euclid's algorithm: steps, Fibonacci worst cases, coprime pairs |
| GoldbachLab_Claude | Goldbach's conjecture: even numbers as sums of two primes |
| LogicLab_Claude | Logic: truth tables, equivalence, valid arguments, Venn diagrams of sets and syllogisms |
| PerfectNumberLab_Claude | Perfect, abundant and deficient numbers; aliquot chains |
| PiDigitsLab_Claude | Are the digits of pi random? |
| PrimeRaceLab_Claude | Prime races: 4k + 1 against 4k + 3, and last digits |
| PrimeSpiralLab_Claude | The Ulam spiral and prime-rich quadratics |
| PvsNPLab_Claude | P vs NP: checking an answer against searching for one |
| RiemannLab_Claude | The Riemann hypothesis: zeta zeros and counting primes |
| TwinPrimeLab_Claude | The twin prime conjecture |

## Loading a lab

The easy way is the Loader (above). By hand: copy a file from `MathLabs_hpprgm.zip` into
the calculator, or in the HP Connectivity Kit (or on the Virtual Calculator), make a new program
with the lab's name, for example `EuclidLab_Claude`, paste the whole `.txt`
file over the editor's contents, and press Check.

## Running a lab

On the Home screen, type the name **without parentheses**, for example
`EuclidLab_Claude`, and press Enter. With parentheses (`EuclidLab_Claude()`)
the Home screen gives a Syntax Error. You can also open the Program Catalog,
select the lab, and press Run.

## Test status

All eleven were tested on the HP Prime Virtual Calculator on 18 December 2026:
each compiles, every screen was stepped through, and the results match the
check values in its notes. None has yet run on a real G1 or G2, and the web
pages were not part of that test. Each notes file says what was fixed and what
is still untested.

LogicLab_Claude (version 1.01) was tested the same way on 19 December 2026:
all seven screens, the typed-text entry and the keypad. Testing fixed a tap
that could close the program when it led straight to a menu; its notes list
the details.
