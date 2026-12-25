# STATDIST beta 1b: changes from beta 1a (24 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

## The one change

**The notes for Gamma and Beta are no longer cut off.** When Gamma or Beta is chosen, the program first shows a short note in a message box (the small framed note with an OK key). The note says that this family takes longer, because the program works it out with a series: many small steps that are added up.

A message box shows at most 6 lines of 15 letters, and it does not scroll. Each of the two notes needed 9 lines, so the end of each note was never shown:

| Family | The note in beta 1a | What the screen showed last |
|---|---|---|
| Gamma | "Gamma is worked out step by step (a series) unless 2 times k is a whole number, so it can take several seconds longer." | "number, so it" |
| Beta | "Beta is worked out step by step (a series), so each answer takes several seconds longer than for the other families." | "takes several" |

The two notes are now short enough to fit, in 5 lines each:

- "Gamma uses a slow series unless 2 times k is a whole number."
- "Beta uses a slow series: each answer takes several seconds."

Nothing else in the program is changed: the keys, the pictures and the numbers are the same as in beta 1a.

The cut-off notes were found on 24 December 2026, when the six programs were run on an emulated HP 49G and an emulated HP 48gII. They were cut off in the same way on the HP 50g.

The credit in the program's header now also names Claude Fable 5.2, the model that made this change.

## How it was checked

All of this was done on emulators (Emu48 with HP's ROMs): an HP 50g with ROM 2.10, an HP 49G with ROM 1.19-6 and an HP 48gII with ROM 2.10. Nothing here was run on a real calculator.

- **The two notes, read back from the screen.** On each of the three calculators the test read the text of the message box from the dots of the screen, with the calculator's own font. Every word of each note is there. The Gamma note is shown as the lines "Gamma uses a", "slow series", "unless 2 times", "k is a whole", "number." The Beta note is shown as the lines "Beta uses a", "slow series:", "each answer", "takes several", "seconds."
- **The same test on beta 1a** reads only the first 6 lines of each older note, so the test does see a note that is cut off.
- **Every message text in the program** was measured against the room in a message box: the longest of the 3 needs 5 lines, and 6 fit. Every menu line was counted too: the longest of the 12 has 16 letters, and 21 fit.
- **The 31 runs of the earlier test were run again** on all three calculators: each of the 27 distributions with all four questions, and 4 more (an SD of 0, which is refused; Student t with 2.5 degrees of freedom; chi-square with 7.3 degrees of freedom, x from P; a start in exact mode). No step failed. On each calculator the answer, the mean and the SD on all 108 pictures agree with SciPy (a statistics library on the PC), 216 of 216 readings. Started in exact mode, the program put every setting back.
- **The compiled program is the same on all three calculators:** 31,607.5 bytes, checksum # 3F3Eh.
- **With the 80 KB of memory of an HP 48gII.** The emulated HP 48gII was limited to the 80 KB of user memory that HP's guide gives it, and the new compiled files were stored with the other four. The six programs take 72,339.5 bytes together, which left 9,600.5 bytes. STATDIST ran its starting example, and worked out Beta, Gamma, the hypergeometric and the binomial distribution, with no error.

Not checked: a real HP 50g, HP 49G or HP 48gII.

## Files

In the GitHub repository, in the folder `other-calculators/hp50g`:

- `source/STATDIST_beta1b.txt`: the program text.
- `programs/STATDIST`: the compiled program for the SD card (31,616 bytes).
- `source/STATDIST_beta1b_CHANGES_v2.md`: this note.
- `Statisticles_Lite_HP50g.zip`: the six compiled programs in one file, built again with this version.

In the work folder on Roger's PC (`RPL_Statisticles`), where the same two program files are named `STATDIST_beta1b.txt` and `50g_files/STATDIST`:

- `verify_50g_on_49G_48gII_run_v2.py` and `verify_50g_on_49G_48gII_compare_v2.py`: the test on the three emulated calculators and the comparison.
- `verify_50g_on_48gII_small_memory_v2.py`: the test with the 80 KB of memory of an HP 48gII.
- `on_49G_48gII_2026-12-24\NormExp_beta3b_STATDIST_beta1b\`: the records, the pictures and the comparison's output (`compare_v2_output.txt`); start with its `README.md`.
- `tools/make_lite_zip_v2.py`: the script that builds the zip.
- `RPL_Lessons_Learned_v10a.md`: the lessons from this work are in its section 13.

The checking scripts, their outputs and the pictures are in the work folder only. They are not in the GitHub repository.
