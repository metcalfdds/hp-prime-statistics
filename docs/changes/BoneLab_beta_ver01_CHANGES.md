# BoneLab beta ver01: a new candidate (2 January 2027)

*Round 155. Roger, 1 January 2027, of the old statistics programs in his collection: "ANd all these old  stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it"; and later that evening: "Yes build them".*

*Roger D. Metcalf, DDS, JD, DFSc, 2027. Written with AI assistance: the questions, the direction, and the decisions are the author's; the reading of the sources, the program, and the checks were done with Claude Opus 5.6 (Anthropic) in January 2027.*

BoneLab is a candidate (`candidates/README.md`). It is not one of the *Statisticles*, and it is not in the starter pack, the Prime Loader, or the books. It goes into `programs/` in a round of its own when Roger says so.

## What it is

Male or female? The head of a man's thigh bone is larger than a woman's, on average, and the two groups overlap. A student drags a red line between 50 women and 50 men and counts the people on the wrong side, who turn orange. A slider makes an undecided zone around the line: the mistakes get fewer, and more people get no answer. New brings 100 other people, and the same line is tested on people who were not used to draw it.

| Page or button | What it does |
|---|---|
| **One bone** | Drag the line, or the slider for the undecided zone (0 to 8 mm). The left and right arrow keys and the + and − keys do the same. |
| **New** | 100 new people. The page keeps two error rates: one for the people the line was set with, and one for all new people since then |
| **Best** | the line with the fewest mistakes for the people in sight; on the second page, Fisher's linear discriminant |
| **Two** | the head of the upper arm bone is added, each person is a place on a plot, and the student turns the line by two red knobs |
| **Case** | one bone was found. Drag the line to its size, and drag the slider for the percent of men among the cases: the two curves give the likelihood ratio, and the slider gives the rest |
| **Menu** | the pages, Start again, Settings (a seed), and Help (six pages) |

`BX_VALS` in Home holds the line, the zone, the three counts, the mistakes with two bones, and the three numbers of the page Case. The program returns a line such as "BoneLab: the line at 44.25 mm has 1 of 100 wrong and 21 undecided; see BX_VALS".

IDLab and LRLab work out likelihood ratios. BoneLab is about the step before: drawing a line, and testing it on other people.

## The method

The people are made up. Their averages are published (Milner & Boldsen, 2012): 42.2 mm for women and 48.4 mm for men at the thigh bone, and 42.1 mm and 49.0 mm at the upper arm bone. **The spreads (SDs of 2.3 and 2.7 mm at the thigh bone, and 2.4 and 2.9 mm at the upper arm bone) and the correlation of 0.7 are our own choice**, and the help says so, because the abstract does not give them. They are near to published ones: in contemporary Mexican skeletons, whose bones are smaller (averages of about 39 mm for women and 45 mm for men), the SDs are 2.0 and 2.4 mm at both bones (Zamora and others, 2022, Table 3). That is 5% of the average there, and 5% to 6% here. Fisher's line comes from the pooled sums of squares and products of the 100 people in sight.

## Sources and credits

- Milner, G. R., & Boldsen, J. L. (2012). Humeral and femoral head diameters in recent white American skeletons. *Journal of Forensic Sciences, 57*(1), 35–40. https://doi.org/10.1111/j.1556-4029.2011.01953.x (the averages were read in the abstract).
- Boldsen, J. L., Milner, G. R., & Boldsen, S. K. (2015). Brief communication: Sex estimation from modern American humeri and femora, accounting for sample variance structure. *American Journal of Physical Anthropology, 158*(4), 745–750. Help gives its result (258 skeletons: 88.3% right, 0.9% wrong, and 10.8% with no answer), because it is a real report with both numbers. It was read in the abstract.
- Zamora, A., Menéndez Garmendia, A., Ruiz-Velasco, F., Sánchez-Mejorada, G., Márquez-Morfín, L., & Gómez-Valdés, J. A. (2022). Sex estimation using humeral and femoral head diameters in contemporary and prehispanic Mexican populations. *Revista Argentina de Antropología Biológica, 24*(1). https://doi.org/10.24215/18536387e044 (only for the comparison of the spreads, above).
- Stewart, T. D. (1979). *Essentials of forensic anthropology, especially as developed in the United States*. Charles C Thomas. His rule for the head of the thigh bone of white Americans (under 42.5 mm a woman, over 47.5 mm a man, no answer from 43.5 to 46.5 mm, and "probably" in the two gaps between them) is a real undecided zone, and Help names it. The numbers were read in an open textbook that cites page 120: https://pressbooks.gvsu.edu/introhumanosteology/?p=295
- Fisher, R. A. (1936). The use of multiple measurements in taxonomic problems. *Annals of Eugenics, 7*(2), 179–188.

Every large statistics program has discriminant analysis; NCSS and StatGraphics gave the idea for this demonstration. It was written new, with none of their code.

## Checks

- **The gate** (`tools/ppl_gate_v1e.py`): PASS. The case scan found nothing, no name clashes with any other program's, no name is declared twice, and the scans for short instructions, statistics' letters, and the serial comma found nothing to mend.
- **`verify/verify_BoneLab_beta_ver01.py`**: 41 checks, 0 failed. 15,000 people have the averages, the spreads, and the correlation that they should have. Best finds the fewest mistakes of all places for 150 groups, and Fisher's line is numpy's. With the two-bone line, 8.0% of its own people and 8.6% of new people are called wrong, on average.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator 2.4.2**: Check says "No errors in the program." The whole program was then toured, and each picture was read. The tour showed that the page of two bones compared its mistakes with a one-bone line that had an undecided zone; the page now counts both with no undecided zone.

## Device checklist (what to look at first on a calculator)

1. Run it from the Program Catalog. The opening page says "beta ver01".
2. Press any key, and **drag the red line with a finger.** Do the squares on the wrong side turn orange as it moves?
3. Tap Best, and then New five times. Compare the two error rates.
4. Drag the slider for the undecided zone to 4 mm.
5. Tap Two, and turn the line by its two red knobs. Are the knobs large enough for a finger?
6. Tap Case, drag the bone to 45 mm, and drag the slider for the percent of men.
7. Quit. The returned line must stand in five lines or fewer.

## Unresolved

- It has not run on a real HP Prime (G1 or G2) or in the HP Prime app on iOS.
- Which volume it belongs to is Roger's choice. Nothing in the books or on the website names it.
