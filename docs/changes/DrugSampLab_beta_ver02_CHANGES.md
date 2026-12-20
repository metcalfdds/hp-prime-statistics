# DrugSampLab_beta_ver02: changes (20 December 2026)

Round 95 of 20 December 2026. The drug-sampling program has a new name, DrugSampLab. Roger chose it to take the medical sense out of the name, and the Arbiter recorded the decision in the BUS (the Statisticles AI Workflow & Handoff Plan) on 20 December 2026; Roger to Claude the same day: "do the DrugSampLab rename now".

The BUS entry speaks of renaming SeizureLab. The program had already been renamed once: it was SeizureLab until beta 1d (4 November 2026), when Roger asked for a name without "seizure", and it was ExhibitLab from then to beta ver01. So this version is ExhibitLab beta ver01 under the name DrugSampLab. Its version number goes on from ExhibitLab's, as ExhibitLab's went on from SeizureLab's, so it is beta ver02.

## What changed

1. **The file and the name**: `programs/ExhibitLab_beta_ver01.txt` is now `programs/DrugSampLab_beta_ver02.txt`, and the Program Catalog lists it as DrugSampLab_beta_ver02.
2. **The name to type, line 2,890**: `EXPORT ExhibitLab()` became `EXPORT DrugSampLab()`. From Home, the program is run as `DrugSampLab()`.
3. **The title page's frame, line 2,717**: "ExhibitLab: how many units to test?" became "DrugSampLab: how many units to test?" (207 pixels at font 2 of the 312 that its `TEXTOUT_P` allows).
4. **The eight help pages' headers, lines 2,790 to 2,887**: "ExhibitLab help n/8: ..." became "DrugSampLab help n/8: ...". The widest, "DrugSampLab help 2/8: Frequentist or Bayesian?", is 258 pixels at font 2 of the 296 allowed.
5. **The menu's title, line 2,900**: "ExhibitLab (N = 100, c = 0.95)" became "DrugSampLab N=100, c=0.95". A CHOOSE title shows 31 characters (`tools/prime_facts_v1.py`, fact 4). The old form lost its end once N had four digits ("ExhibitLab (N = 1,000, c = 0.95" on the screen). With the longer name, c = 0.95 would have shown as "c = 0.9". The new form is 28 characters at N = 10,000, the most the set-up form takes.
6. **The line returned to Home, line 2,924**: it begins "DrugSampLab: N = ..." where it began "ExhibitLab: N = ...".
7. **The header**: the banner (line 18), the Launch line (line 25), the credit for AI assistance in the house's words (now "October to December 2026", lines 13 to 16), a new entry at the head of the version notes (lines 51 to 59), and the line on the Triola programs, which says "this program was then written new in PPL" (line 181).

No other line changed. The older entries of the version notes keep the names they were written under. The Home exports keep their names (EX_N, EX_NMIN, EX_P, EX_LB, EX_PB, EX_TOT, EX_TLB) and the routines keep their sz_ names, so nothing that reads them changes. The screens still use the word "seizure" where it means the drugs a laboratory receives (for example the set-up form's title, "Seizure and claim", and help page 2), as the forensic guidelines that the program follows do. The file has 2,927 lines (ExhibitLab_beta_ver01 had 2,917). `verify/round95/make_drugsamplab_ver02.py` builds it from ExhibitLab beta ver01 by these exact replacements.

## For the book

The program's name changes everywhere the book or the website names it: ExhibitLab becomes DrugSampLab, and the name to type becomes `DrugSampLab()`. No menu item, soft key or page moved, and no number changed. A figure that shows the title page, the menu or a help page needs a new capture (`verify/round95/vc/` has the title page, the menu and help page 1). DataLoad's help page 3 still lists "FitCheck, ExhibitLab" among the programs that read its lists. Changing it needs DataLoad beta ver02 and a new Data Loader page, so it is left for a later round.

## Checks

- `verify/verify_DrugSampLab_beta_ver02.py` (its output is beside it): 27 passed, 0 failed.
  - The build gives the file (B).
  - The title page's frame, the eight headers, the menu's title and the line returned to Home carry the new name and fit their room, and every other text of those nine pages is drawn as ExhibitLab beta ver01 drew it (1).
  - The routines that differ are `sz_Open`, `sz_Help` and the EXPORT under its new name. The twelve code lines that differ are each the name or the menu's title (2).
  - No screen says "chance", "share" or the old name, and no glyph is new (3).
  - `text_overlap_v1` finds no new firm overlap (4).
  - 300 runs of the monkey test all end OK (5). On Windows the monkey runs under `verify/round95/monkey_win.py`, which gives it the run timer that Windows lacks and changes nothing else.
  - The gate, `case_scan_v3`, `fleet_names_v2` and `screen_text_v1` pass (6).
  - The menu's title fits 31 characters for every N from 2 to 10,000 (7).
  - The checked file holds this source (K).
- `tools/ppl_gate_v1e.py` (`verify/round95/gate_DrugSampLab_beta_ver02.txt`): PASS, the kit's lint 0 errors. Its full parse stops at the file-level EXPORT list, as it does on ExhibitLab beta ver01.
- HP Prime Virtual Calculator 2.4.2 (build 2026-09-09), on Roger's Windows PC, 20 December 2026. Program Catalog, Edit, Check at 15:15 under the name DrugSampLab_beta_ver02 gave "No errors in the program". That checked file was collected before anything ran (`verify/round95/checked/DrugSampLab_beta_ver02_checked.zip`). Then a tour: the title page, the menu, help page 1, and Esc back to the Program Catalog with the returned line (`verify/round95/vc/`, with its record).

## On a G1 or a G2

ExhibitLab has not been recorded on a G1 or a G2, so neither has DrugSampLab. To see it there, which takes a minute or two:

1. Put `DrugSampLab_beta_ver02.hpprgm` on the calculator with the Prime Loader v3l (Sample 5, Volume III). The Loader first takes off any older copy, including one named ExhibitLab, ExhibitLab_beta_ver01 or SeizureLab. Two copies would share every routine's name.
2. In the Program Catalog, move the highlight to DrugSampLab_beta_ver02 with the up and down arrow keys and tap Run.
3. The title page should read "DrugSampLab: how many units to test?"; any key opens the menu, titled "DrugSampLab N=100, c=0.95"; Help, then any key, steps through the eight pages headed "DrugSampLab help n/8".

## Unresolved

- Not yet on a G1 or a G2.
- DataLoad's help page 3 still names ExhibitLab (see For the book).
