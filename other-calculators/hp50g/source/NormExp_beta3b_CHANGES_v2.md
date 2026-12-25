# NormExp beta 3b: changes from beta 3a (24 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Fable 5.2 (Anthropic) in December 2026.*

## The one change

**The second line of the menu after the picture is no longer cut off.** After the picture, the MENU soft key opens a small menu with the question "What next?". Its second line was "Choose a different area". A menu of this kind (HP calls it a choose box) shows only the first 21 letters of a line. That line has 23 letters, so the calculator showed "Choose a different are".

The line is now "Choose another area", which has 19 letters. It does the same thing as before: it goes back to the menu of the three areas (left tail, right tail, between a and b). The keys, the pictures and the numbers are the same as in beta 3a.

The cut-off line was found on 24 December 2026, when the six programs were run on an emulated HP 49G and an emulated HP 48gII. It was cut off in the same way on the HP 50g.

The credit in the program's header now also names Claude Fable 5.2, the model that made this change.

## How it was checked

All of this was done on emulators (Emu48 with HP's ROMs): an HP 50g with ROM 2.10, an HP 49G with ROM 1.19-6 and an HP 48gII with ROM 2.10. Nothing here was run on a real calculator.

- **The menu, read back from the screen.** On each of the three calculators the test read the menu's text from the dots of the screen, with the calculator's own font. The menu shows "What next?", "Change the numbers", "Choose another area" and "Exit" in full. Choosing "Choose another area" leads to the menu "Left tail", "Right tail", "Between a and b".
- **The same test on beta 3a** reads "Choose a different are", so the test does see a line that is cut off.
- **Every menu line in the program** was counted: the longest of the 6 has 19 letters, and 21 fit.
- **The six runs of the earlier test were run again** on all three calculators: a left tail, a right tail, the area between two values, an SD of 0 (refused), a start in exact mode, and a tail far out. No step failed. The answers agree with SciPy (a statistics library on the PC): P(X < -1) = 0.1587, P(X > 1.5) = 0.0668, P(85 < X < 130) = 0.8186, and P(X < -9) < 0.0001. Started in exact mode, the program put every setting back.
- **The compiled program is the same on all three calculators:** 5,819.5 bytes, checksum # 8C59h.
- **With the 80 KB of memory of an HP 48gII.** The emulated HP 48gII was limited to the 80 KB of user memory that HP's guide gives it, and the new compiled files were stored with the other four. The six programs take 72,339.5 bytes together, which left 9,600.5 bytes. NORMEXP ran its starting example, with no error.

Not checked: a real HP 50g, HP 49G or HP 48gII.

## Files

In the GitHub repository, in the folder `other-calculators/hp50g`:

- `source/NormExp_beta3b.txt`: the program text.
- `programs/NORMEXP`: the compiled program for the SD card (5,828 bytes).
- `source/NormExp_beta3b_CHANGES_v2.md`: this note.
- `Statisticles_Lite_HP50g.zip`: the six compiled programs in one file, built again with this version.

In the work folder on Roger's PC (`RPL_Statisticles`), where the same two program files are named `NormExp_beta3b.txt` and `50g_files/NORMEXP`:

- `verify_50g_on_49G_48gII_run_v2.py` and `verify_50g_on_49G_48gII_compare_v2.py`: the test on the three emulated calculators and the comparison.
- `verify_50g_on_48gII_small_memory_v2.py`: the test with the 80 KB of memory of an HP 48gII.
- `on_49G_48gII_2026-12-24\NormExp_beta3b_STATDIST_beta1b\`: the records, the pictures and the comparison's output (`compare_v2_output.txt`); start with its `README.md`.
- `tools/make_lite_zip_v2.py`: the script that builds the zip.
- `RPL_Lessons_Learned_v10a.md`: the lessons from this work are in its section 13.

The checking scripts, their outputs and the pictures are in the work folder only. They are not in the GitHub repository.
