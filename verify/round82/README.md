# Round 82: "probability" and "proportion" on the screens of two showcase programs (13 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

Round 81, the same day, changed the words on the screens of the 48 programs of the main set that said "chance" or "share" (Roger, 12 and 13 December 2026: "I don't like the use of the word "share" instead of "proportion"", "I don't like the reference to "chances" instead of probability", "Well,change the wording in the programs"). Round 81's check reads `programs/`. Two showcase programs in `extras/showcase/` said the same two words: ChaosLab (the chaos game) and LorenzLab (the Lorenz attractor). This round changes them in the same way, so that no program of the repository says either word on a screen. ChaosLab and LorenzLab are beta ver02 now. The other four showcase programs and the bonus, Sudoku, never said the words.

Only text inside quotation marks changed, and each header's title line, its two lines that name the verify script, and a new entry of its history. No number, formula, key or layout changed. That is 47 changed places in the two files.

| Program | What its screens say now |
| --- | --- |
| ChaosLab beta ver02 | The band, the soft key of the page of bars ("Bars" where it was "Shares"), the menu's second item, the welcome page and help pages 1, 3, 4 and 5 say "probability" and "proportion" where they said "chance" and "share", and a corner is "drawn at random" or "chosen at random" where chance picked it. |
| LorenzLab beta ver02 | The welcome page and help pages 1 and 3 say "a forecast is a probability" and "the proportion of the 20 points" where they said "a chance" and "the share", and the rules have "nothing random in them" where they had "no chance in them". |

## The files

| File | What it is |
| --- | --- |
| `make_round82.py` | the build: each new file from its file on `main` by exact, counted replacements, with every new line measured in the room of its place (a band of 312 pixels, a help line of 296, a line of the opening page of 292, a menu item of 30 characters, a soft key of 50 pixels) |
| `gate_ChaosLab_beta_ver02.txt`, `gate_LorenzLab_beta_ver02.txt` | the gate: PASS, the kit's lint 0 errors |
| `make_verify_round82.py`, `../verify_round82_v1.py`, `../verify_round82_v1_output.txt`, `verify_record.json` | round 81's check written again for the two programs, and its output: 21 checks, 0 failed |
| `make_verify_ver02.py`, `make_verify_ver02_output.txt`, `../verify_ChaosLab_beta_ver02.py`, `../verify_LorenzLab_beta_ver02.py` and their outputs | each program's own verify script, written from beta ver01's by changing the names and the words that it expects on the screen: 48 and 43 checks, 0 failed |
| `monkey_ChaosLab_beta_ver02.txt`, `monkey_LorenzLab_beta_ver02.txt`, `monkey_LorenzLab_beta_ver02_first_run.txt` | the monkey test: 1,000 runs each, all OK. LorenzLab's run allowed 60 seconds for one run of the keys: its first run, with the usual 20 seconds while other jobs shared the two processors, ended 991 OK and 9 not in time, and one of the nine, run again alone, ended OK in 17 seconds |
| `check_log.txt`, `make_checked_zip.py`, `make_checked_zip_output.txt` | the Check of each on the Virtual Calculator, and the zips of the Checked files, which are beside the programs |
| `vc_tour.py`, `vc_tour_output.txt`, `vc/`, `vc_record_r82.txt` | the tour of the changed places on the Virtual Calculator: 23 captures, and what each showed |
| `make_docs_r82.py` | this README, the record, the two change notes and the edits of four documents |

## What was checked, and what was found

- **Only words changed (T1 of `verify_round82_v1.py`).** Each new file is the build of its file on `main`; read back, with each replacement undone, it is that file; and every line that differs has the same code once the text inside its quotation marks is blanked, or is a comment of the header.
- **No showcase program says the two words on a screen (T2).** The check reads every quoted text of the six programs of `extras/showcase/`. The names of the fleet were checked over `programs/` and `extras/showcase/` together.
- **Every new line fits (T3).** 35 lines were measured at their widest; the least room left is 4 pixels.
- **The same keys give the same pages (T4).** 80 runs of random keys, the same on the old file and on the new one: 80 were the same in both, once the new words are read back as the old ones.
- **Each program still does what it did.** Its own verify script, with the new words expected on the screen, passed every check that beta ver01's script had, the checked file included. The four other showcase scripts were run again, because each reads the other programs' names: FieldLab 53, TrussLab 41, MandelLab 48 and SpatterLab 55 checks, 0 failed.
- **The Virtual Calculator.** Each was Checked ("No errors in the program") and then toured: every changed place showed whole (`vc_record_r82.txt`).

## What a showcase version does not have

The showcase programs are in no starter pack and in no Sample of the Prime Loader, so neither was built again, and `tools/current_check_v1.py` does not read them.

## Seen, and left for the next version

On ChaosLab's page of bars the black line at a corner's probability runs through the bar's percent when the bar ends a little under the line (`vc/chaos_bars.png`: "31.5%" under a line at 33.3%). The code of that page is beta ver01's, line for line, so this is not from this round. Mending it moves a label, which is a change of layout and not of words, so it is the next version's work.

## Not yet done

No G1 or G2 has run either program. The comments of the two files keep their wording, as in round 81.
