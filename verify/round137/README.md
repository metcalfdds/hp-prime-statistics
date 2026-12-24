# Round 137 (23 December 2026): notes for programmers, for the programs of Volume IV

Roger, 23 December 2026, after asking that the screens of Volumes I to III be made clear to a student (round 135): "but not necsessarily vor Vol 4 though--it is the one for programmers and there should be clear explanations of what the programs do, how you decided to implement features, what we learned, how long it took us to write and test the program--the stuff a programmer would be interesteed in--and also the testing programs you wrote, too".

**No program, test, download or web page changed in this round.** It adds documents only.

## What was made

A new folder, `docs/programmer-notes/`, with 33 files:

- an index, `README.md`;
- 30 pages for single programs: the eight advanced programs, the six showcase programs, Claude's twelve Math Labs, the three casino games and Sudoku;
- one page for the five parts of CipherLab;
- one page for the testing tools.

Each page says what the program does, how it is built, which choices were made and why, what was learned (the faults found, each with its cause), and what is not done. The folder was Claude's choice: Roger did not say where the pages should go. They are source notes for Volume IV. The book's prose is ChatGPT's.

## Where each sentence comes from

Every statement in a page was taken from the program's own header, its change notes, its notes file, its test, the entry for it in `verify/standard/results.json`, or a README of this repository. Reasons that were only guessed were taken out again after a second reading against those records.

Two parts of each page are not written by hand. `gather.py` collects the facts of each program into `facts.json` (first commit, size, days changed, tests, what was seen on a calculator), and `facts_sections.py` writes "Its history in the repository" and "Its tests" from that file and from the saved run of all tests (`verify/round135/all_tests_output.txt`).

## About "how long it took"

Roger asked for it, and for most programs nobody wrote it down. The pages keep to what is recorded:

- **CipherLab:** the session that built the five first versions ran from 23:58 on 19 December 2026 to 14:14 on 20 December, about 14 hours 15 minutes, all but about 20 minutes of it working; the tools on the PC took 3 hours 11 minutes of that. Roger asked for this figure on 22 December, and it was worked out then from that session's record.
- **The three casino games:** Roger's messages of 17 December 2026 are quoted in `extras/games/README.md` with their times (07:21 to 08:11), and the commit that holds all three is stamped 09:26: at most 2 hours 5 minutes from the first message.
- **Everything else:** the repository keeps the times of commits, not hours of work. A page gives the time between a program's first commit and the commit before it only where that first commit is the program's own and the time is between half an hour and a day, and it says that this is a limit, true only if work began after the earlier commit. The twelve Math Labs came into the repository already tested, so no such limit is given for them. No date is turned into hours anywhere.

## The check

`check_notes.py`, with its output in `check_notes_output.txt`: 351 checks, 0 failed.

- A: the index names every page, and every page is in the index.
- B: every file or folder that a page names is in the repository (111 names).
- C: every routine, variable or command that a page names in code type is in that program's own text, or, for the page on the tools, somewhere in the repository (174 names).
- D: the two generated parts are what `facts_sections.py` writes today.
- E: no page holds a path of the author's computer or an e-mail address.

Three faults were planted in a copy of one page (a routine name with a letter too many, a file that is not there, a wrong count of routines). The check reported all three, and the page was put back.

The check found one real fault: a page named `tools/case_scan`, and the file is `tools/case_scan_v3.py`.

`tools/current_check_v3.py`: 0 failed (`current_check_output.txt`).

## What was not done

- **Nobody but Claude has read these pages.** ChatGPT has not reviewed the wording, and Roger has not said whether this is what was wanted.
- **The check cannot tell whether a sentence is true,** only that the names in it exist. The reasons and the lessons rest on the reading described above.
- **ChatGPT's eight number-theory labs, the six combined labs and the two templates have no page.** The index says where their own accounts are.
- Nothing ran on a calculator in this round; nothing needed to.
