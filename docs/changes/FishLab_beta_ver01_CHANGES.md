# FishLab beta ver01: a new candidate (5 December 2026)

*The fifth of six games that show principles of statistics. Roger, 3 December 2026, 07:40: "Shoot--lets do them all".*

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026.*

FishLab is a candidate (`candidates/README.md`): checked by the fleet's rules, not one of the 36 *Statisticles*, in no starter pack and no Sample of the Prime Loader. Which book and chapter it belongs to is Roger's choice.

## What it is

How many fish are in the pond? This is capture and recapture. A pond holds from 100 to 500 fish, and nobody sees how many. **Net 1** catches 40 fish, which are tagged and let go. **Net 2** catches 40 fish again, and the page draws them, the tagged ones in orange with a red tag. The student taps **Guess** and types how many fish the pond holds. Then the pond shows its number, and the student and a rule earn points: 100, less the error as a percent of the fish in the pond.

- **The rule**: (M + 1) × (C + 1) / (R + 1), less 1, where M fish were tagged, C were caught again, and R of those had tags. This is the corrected form of Petersen's estimate, M × C / R.
- **A refusal that teaches**: a guess below the number of different fish already seen (M + C − R) is refused, with a sentence that says how many fish the student has seen.
- **Record**: the ponds, the student's points and the rule's with their averages, the ponds in which the student came closer than the rule, and the ponds in which no tagged fish came back.
- **Many**: 500 ponds of 300 fish at the start (20 to 2,000 ponds of 100 to 2,000 fish with Set). Blue bars show the rule's guesses, black dots show what the exact chances expect in each bar, a red line marks the true number, and a magenta line marks the average guess.
- **Settings** (Menu): the largest pond (250, 500 or 1,000 fish), the two nets (10 to 50 fish each), and a seed.
- **Six help pages**: the game; the idea; the rule and the conditions it needs; many ponds; the history; settings, Home and sources.
- **FL_VALS** in Home: {ponds, your points, the rule's points, ponds in which you came closer, ponds with no tagged fish}. The program returns "FishLab: 2 ponds; points: you 150, the rule 185; see FL_VALS".

## The numbers

The count of tagged fish in the second net has the hypergeometric distribution. `fjHyper` works out its chances from P(R = 0) and the ratio of each chance to the one before, every term positive, and the verify script compares them with Python's exact fractions. For ponds of 300 fish and nets of 40 and 40, the rule's exact average is 299.5, and a guess lands within 20% of the truth with a chance of 36.9%.

## The history

The sources are recorded in `verify/round50/source_facts.json`.

- Krebs, C. J., *Ecological Methodology*, chapter 2 (web edition, version of 21 December 2016): the Danish fisheries biologist C. G. J. Petersen first used the method in ecology in 1896; the corrected formula (after Seber, 1982); and the conditions the method needs.
- Lincoln, F. C. (1930), *Calculating waterfowl abundance on the basis of banding returns*, USDA Circular 118: ducks, and the bands that hunters returned.
- Ball, P., Betts, W., Scheuren, F., Dudukovich, J., and Asher, J. (2002, January 3), *Killings and refugee flow in Kosovo, March–June 1999*, a report to the International Criminal Tribunal for the Former Yugoslavia: four overlapping lists gave an estimate of 10,356 Kosovar Albanian civilians killed (9,002 to 12,122), where 4,400 victims were known by name.

## Credits

Written new. The helpers are MontyLab's (round 49), word for word except for the prefix.

## Checks

**The gate**: PASS (`verify/round50/gate_FishLab_beta_ver01.txt`). The gate found two locals in the first draft that matched built-ins when case is ignored, `exP` (EXP) and `seC` (SEC); they are now `hgP` and `seB`. `case_scan_v3 --strict` finds nothing, `fleet_names_v2` finds 0 collisions, and `screen_text_v1` finds 0 places against the rules.

**`verify/verify_FishLab_beta_ver01.py`**: 46 checks, 0 failed.
- **S**: static checks, with help pages 3, 5 and 6 compared with `source_facts.json` and the helpers compared with MontyLab's.
- **A**: arithmetic.
  - `fjHyper` against exact fractions.
  - The rule, and help page 2's example (8 of 40 tagged gives 200 fish).
  - The claims of help pages 3 and 4, from exact averages.
  - The second net against the exact chances.
  - The points.
  - Forty ponds through the routines, with every page worked out.
  - The fish as drawn, for four pairs of nets.
  - Many ponds against the exact chances.
- **B**: behaviour.
  - Every soft key and tap in each state.
  - The guess form: Cancel and four refusals.
  - Putting a pond away from the menu.
  - Record with no pond finished and with ponds.
  - Many: Set's Cancel, four refusals, and Esc in the middle.
  - Settings: Cancel on its menu and on its form, and three refusals.
  - The seed, the menu, and the help pages.
  - FL_VALS and the returned line.
  - The pages at their widest numbers.
- **D**: layout.
- **Z**: the checked file.

**Two things the checks found in drafts**:
- A list written straight into an expression, `{...}(i)`, which the harness does not run (as in MontyLab). The soft-key labels and the pond sizes are now in variables first.
- The harness could not index a list of points with two indexes, so the pond's outline is drawn from two plain lists.

**The monkey test**: 1,000 runs, 1,000 OK (`verify/monkey_FishLab_beta_ver01_output.txt`).

**The Virtual Calculator 2.4.2**: 24 captures, recorded in `verify/round50/vc_record.txt`.
- Checked, and that file was collected before anything ran.
- Three ponds were played. The fish read off the captures by `read_fish.py` agree with each page, and every score was worked again by hand.
- Many ponds: 500 ponds of 300 fish gave an average guess of 293.4 (the exact average is 299.5), and 36.4% of the guesses were within 20% of the truth (the exact chance is 36.9%).
- The refusal of a guess that is too small showed in three lines.
- The returned line showed in four lines.

## Device checklist

1. Pond 1: **tap the pond or the net with a finger** for each step; Net 1, Net 2, then Guess.
2. Type a guess below the number of fish already seen, and read the refusal.
3. Play five ponds, then open Record.
4. Many: **time 500 ponds on a G1** (about 12 seconds on the Virtual Calculator).
5. Settings: ponds up to 1,000 fish and nets of 50 and 50.
6. The six help pages; Quit and the returned line.

## Unresolved

- Not run on a G1 or a G2.
- Which book and chapter it belongs to is Roger's choice.
