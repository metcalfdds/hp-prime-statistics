# Math Theory Labs (Claude)

Twelve HP Prime labs: eleven on famous problems in number theory and computing
(most of them unsolved; a proof of the Riemann hypothesis was released on
20 November 2026, after that Lab was planned) and LogicLab, a working tool
for truth tables, arguments, and Venn diagrams. Each lab has three files:

- `<Name>Lab_Claude.txt`: the HP Prime program (PPL), to paste into a new program
- `<Name>Lab_Claude_notes.txt`: what each screen does, check values, test notes, and references
- `<Name>Lab_Claude_web.html`: a web page on the same ideas, with larger limits

`MathLabs_hpprgm.zip` holds each lab as a calculator file, `<Name>Lab_Claude.hpprgm`,
already Checked on the Virtual Calculator, so it runs with no Check. The
[Math Labs page](https://metcalfdds.github.io/hp-prime-statistics/math-labs/) on
the site runs every web version, and the
[HP Prime Loader](https://metcalfdds.github.io/hp-prime-statistics/prime-loader/?labs=1)
puts all twelve on a calculator ("More choices", "Add the 12 Math Labs").

| Lab | Topic |
|---|---|
| CollatzLab_Claude | The Collatz (3n + 1) problem |
| EuclidLab_Claude | Euclid's algorithm: steps, Fibonacci worst cases, coprime pairs |
| FirstDigitLab_Claude | Benford's law: how often each leading digit appears |
| GoldbachLab_Claude | Goldbach's conjecture: even numbers as sums of two primes |
| LogicLab_Claude | Logic: truth tables, equivalence, valid arguments, Venn diagrams of sets and syllogisms |
| PerfectNumberLab_Claude | Perfect, abundant, and deficient numbers; aliquot chains |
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
all seven screens, the typed-text entry, and the keypad. Testing fixed a tap
that could close the program when it led straight to a menu; its notes list
the details.

FirstDigitLab_Claude (version 1.01, 20 December 2026) is the lab that was
called BenfordLab_Claude, renamed so that it is not mixed up with BenfordLab,
the Statisticle of Volume III. Its Home variables are now FDG_N, FDG_Counts,
FDG_Chi2, FDG_P, and FDG_MAD (they were BL_...); nothing else changed. It was
Checked again on the Virtual Calculator ("No errors in the program"). The
Loader (v3o) moves an old BenfordLab_Claude into its backup, or takes it off a
real calculator by the cable, when it puts the Math Labs on.

On 21 December 2026, six labs took their next versions: EuclidLab_Claude,
PerfectNumberLab_Claude, PiDigitsLab_Claude, and PrimeRaceLab_Claude 1.01, and
FirstDigitLab_Claude and LogicLab_Claude 1.02. Their screens, notes, and web
pages say "probability" and "proportion" where they said "chance" and "share",
as the other Statisticles do (Roger, 21 December 2026), and the chi-square
tables of FirstDigitLab and PiDigitsLab head their last column "Contrib.", each
row's contribution to chi-square. Only words in quotation marks and comments
changed; every changed screen line was measured with the Virtual Calculator's
glyph widths, and none is wider than the screen. The same day each was
Checked on the Virtual Calculator ("No errors in the program") and run there
through every screen whose words changed, with no line cut off
(`verify/round101/`);
`MathLabs_hpprgm.zip` and the Prime Loader v3r held the checked files. The web pages of
PrimeSpiralLab_Claude and TwinPrimeLab_Claude got the same words; their
programs had none on their screens.

Later on 21 December 2026, the twelve web pages took one heading plan, the
same on every page, so they can go into Pressbooks as they are (Roger: "use H1
headings for chapter titles, all Statisticles have the same sections, very
clear plain explicit instructions for uninterested students, consistent tone
and style"). Each page has one H1, "Name: subtitle", then these H2 sections in
this order: What it does, When you would use it, What goes in, What comes out,
What the results mean, Try this, Background, On the HP Prime and References.
Under Try this, each tool is an H3 with numbered steps, one action to a step;
the old "About" panels are H3s under Background, and the old "Things to try"
panel is the last H3 of Try this. No heading skips a level and none is an H4:
a heading inside a tool is now a caption. Every tool keeps its markup, ids, and
script, so the pages work as before. The pages were rebuilt by
`verify/round103/engine.py` from the settings in `verify/round103/cfg/`, which
also checks the heading order and that no id was lost or doubled. The
programs did not change.

The same evening the twelve web pages were used as a student uses them: read,
followed step by step, given right and wrong entries, on a desk, a tablet, and
a phone, by mouse, finger, and keyboard, and their numbers were worked out
again elsewhere. What was found is mended (`verify/round106/`), again without
a change to the programs.

On 22 December 2026, five labs took their next versions: GoldbachLab_Claude,
PrimeSpiralLab_Claude, and TwinPrimeLab_Claude 1.01, and PerfectNumberLab_Claude
and PrimeRaceLab_Claude 1.02. Each now opens with a page that says what it is
for, has a Help page for every working screen, says in each form which numbers
are allowed, and does its slowest work in far fewer steps. TwinPrimeLab's Number
Grid gave a wrong expected number of pairs for 1 to 100 (8.5; it is 13.5). They
were tested in a runner on a PC only (`verify/round104/`).

Later that day the same five labs took one more version each: GoldbachLab_Claude,
PrimeSpiralLab_Claude, and TwinPrimeLab_Claude 1.02, and PerfectNumberLab_Claude
and PrimeRaceLab_Claude 1.03. The Virtual Calculator had passed the earlier ones
(every number agreed) but showed three drawing faults: two touch keys that lost a
letter, and a line through a label. Those are mended, with what the four-point
standard found (`verify/standard/README.md`, `verify/round107/`).

The other seven labs followed the same day: EuclidLab_Claude 1.02, PvsNPLab_Claude
1.01, CollatzLab_Claude 1.01, FirstDigitLab_Claude 1.03, RiemannLab_Claude 1.01,
PiDigitsLab_Claude 1.02, and LogicLab_Claude 1.03. Each has an opening page, a Help
page for every working screen, forms that say which numbers they take, and one or
more statements on its screens put right (`verify/round109/README.md` lists them all
with their causes). All twelve labs now pass the four-point standard in simulation.
TwinPrimeLab_Claude 1.03 and PrimeSpiralLab_Claude 1.04 followed that evening
(`verify/round126/`, `verify/round126b/`).

The same night all twelve were Checked on the Virtual Calculator ("No errors in
the program"), and `MathLabs_hpprgm.zip` and the Prime Loader v3s hold those
files (`verify/round128/`): CollatzLab_Claude, PvsNPLab_Claude, and
RiemannLab_Claude 1.01; EuclidLab_Claude, GoldbachLab_Claude, and
PiDigitsLab_Claude 1.02; FirstDigitLab_Claude, LogicLab_Claude,
PerfectNumberLab_Claude, PrimeRaceLab_Claude, and TwinPrimeLab_Claude 1.03; and
PrimeSpiralLab_Claude 1.04.

Five labs then took one more version for small faults that the same check had
found (`verify/round127/README.md`): FirstDigitLab_Claude, LogicLab_Claude, and
TwinPrimeLab_Claude 1.04, PiDigitsLab_Claude 1.03, and PvsNPLab_Claude 1.02.
Each was Checked on the Virtual Calculator on 23 December 2026 ("No errors in the
program"), and `MathLabs_hpprgm.zip` and the Prime Loader v3t hold the checked
files (`verify/round130/`).

On 23 December 2026 eleven labs took their next versions (round 133,
`verify/round133/README.md`): CollatzLab_Claude and RiemannLab_Claude 1.02,
EuclidLab_Claude and GoldbachLab_Claude 1.03, PerfectNumberLab_Claude,
PiDigitsLab_Claude, and PrimeRaceLab_Claude 1.04, and FirstDigitLab_Claude,
LogicLab_Claude, PrimeSpiralLab_Claude, and TwinPrimeLab_Claude 1.05. The opening
page of each now gives a first activity, one thing to try with the keys to press,
and Help begins with a new page on how to read the result. The words are
ChatGPT's (`verify/round133/wording.json`), and no calculation was changed.
PvsNPLab_Claude is as it was (1.02). Each of the eleven was Checked on the Virtual
Calculator on 23 December 2026 ("No errors in the program"), and
`MathLabs_hpprgm.zip` and the Prime Loader (v3u and later) hold the checked files
(`verify/round134/`). The web pages and the PDF of the notes hold the versions
before these.

On 29 December 2026 all twelve labs took their next versions (round 148,
`verify/round148/README.md`): every instruction on their screens is a whole
sentence that says what to press, tap, or type. No calculation was changed. The
versions are in the table of `verify/standard/RESULTS.md` and in each lab's notes.
Each was Checked on the Virtual Calculator that day ("No errors in the program"),
and `MathLabs_hpprgm.zip` and the Prime Loader (v4e and later) hold the checked
files. The web pages and the PDF of the notes hold the versions before.

On 30 December 2026 eleven of the twelve labs took their next versions (round 150,
`verify/round150/README.md`): a list on their screens has a comma before its last
"and" or "or". CollatzLab_Claude has no such list and keeps version 1.03. No
calculation was changed. Each of the eleven was Checked on the Virtual Calculator
that day ("No errors in the program"), and `MathLabs_hpprgm.zip` and the Prime
Loader (v4f and later) hold the checked files. The web pages have the comma too,
and two floating buttons, Back and Home.
