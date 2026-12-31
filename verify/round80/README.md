# Round 80 (10 December 2026): Lessons Learned v7zzzo and facts 17 and 18 of the harness

No program changed.

On 9 December the 40 programs and pieces of programs of a printed manual of the Prime were typed into the HP Prime
Virtual Calculator (firmware of 9 September 2026) exactly as printed, Checked and run, while we read that book for our
own book. We hesitate to recommend the manual, because we found a number of errors in it: the reader is advised to check
its computations carefully, and to run Check on its programs to make sure that they really work, before trying to use them.
What the calculator did went into Lessons Learned v7zzzo (rules 148 to 151) and into `tools/prime_facts_v1.py`:

- **Fact 17.** `DIM` of a flat list of numbers is a list of 1s (the calculator gave {1,1,1,1,1} for {5,12,8,3,17});
  `DIM` of a string stays its length. `MOD(a, b)` raises "Syntax Error"; `a MOD b` is unchanged.
- **Fact 18.** A file whose PPL code (outside strings, comments and `#PYTHON` blocks) holds `!=` is refused at load
  as not covered, because the Prime reads `3 != 4` as 3 factorial and a test (it gives 0).
- `FOR i FROM 10 TO 1 STEP -1` makes no passes on the calculator and none in the harness, so nothing was patched.

**Checks.** `LLProbe_harness_check.txt`, run in the harness with the facts applied: the count-down loop made 0 passes,
`DIM({5,12,8,3,17})` gave {1,1,1,1,1}, `DIM("abc")` 3, `L1(0)` 17, `17 MOD 5` 2, `MOD(17,5)` "Syntax Error", and a file
with `IF 3 != 4` was refused. Every program of `programs/` and `extras/showcase/` loads with the facts applied, and a run
of each program's opening, with every `DIM` of a list of numbers counted, found none.
