# HP Prime Statistics: the workshop

**Students, start at the website, not here:** [metcalfdds.github.io/hp-prime-statistics](https://metcalfdds.github.io/hp-prime-statistics/). The website puts the programs on your calculator in about a minute and explains everything in plain words.

This repository is intended more for **instructors, programmers, and the very curious**. It holds the source text of every program, the user's guides, the testing records, the versions for other calculators, and long notes on how the HP Prime really behaves.

*A note from Roger, to HHC 2026 visitors:* I am very sorry I cannot be with you in person this year. I hope you enjoy exploring, and I would love to hear from you through [GitHub issues](https://github.com/metcalfdds/hp-prime-statistics/issues).

## What this is

**Dozens of teaching programs for the HP Prime** (called *Statisticles*), for university statistics, research methods, criminal justice, forensic science, and business courses. Most are built around the HP's interactive touchscreen: with your mouse or finger, you can drag a point or a line on a graph and see the statistics change right before your eyes, which is something a static textbook just can't do. Drag a bound on a distribution curve, and the shading follows; hold the mouse button or a finger on the funnel of a Galton board, and balls pour through the pegs; drag a 3-D normal surface, and it turns; drag a cut-off along an ROC curve, and see who is flagged. They go with the five-volume book series *Statisticles*:

| Volume | Topic |
|---|---|
| I. *Statisticles* | The introductory statistics course |
| II. Research Methods | Study design, and how studies go wrong |
| III. Applied Statistics | Forensic science, and business and finance (drawing on the author's MBA and Harvard Extension graduate certificate in Data Analytics) |
| IV. Advanced | Number theory Math Labs, some ports to the HP 50g and NumWorks, and programming the HP Prime in PPL and MicroPython |
| V. Instructor's Resources | Teaching hints, links to PowerPoints, and so forth |

## Three ways to put a program on a calculator

**Want everything in one download?** The newest [Beta Bundle](https://metcalfdds.github.io/hp-prime-statistics/beta-bundle/) is one zip file with all the programs, both Loader pages, the programs for the HP 50g and the NumWorks, and one page of directions. ([What is in it](beta-bundle/README.md).)

1. **Easiest: the [HP Prime Loader](https://metcalfdds.github.io/hp-prime-statistics/prime-loader/).** One web page: it copies the programs onto the Virtual Calculator, or sends them down the USB cable to a G1 or G2 without the Connectivity Kit, and reads each one back. ([How it works](prime-loader/README.md).)
2. **Easy: copy the program files.** Every program is a ready-to-run `.hpprgm` file in the [starter pack](https://metcalfdds.github.io/hp-prime-statistics/starter-pack/). Copy them into `Documents\HP Prime\Calculators\Prime` with the Virtual Calculator closed, or drag them onto a real calculator in HP's Connectivity Kit. No Check needed: each file is the one the calculator wrote back after checking it.
3. **The long way: paste the text.** Each program's source is a `.txt` file in [programs/](programs/). Make a new program with exactly the same name, paste the text over everything in it, and press Check. This is also how you **write your own program or change one of ours**. Start with [the PPL rules we learned the hard way](docs/ppl-rules-for-any-assistant.md).

## Where things are

**For everyone**

| Folder | What is in it |
|---|---|
| [programs/](programs/) | The programs, as plain text (PPL source) |
| [beta-bundle/](beta-bundle/) | Everything a student downloads, in one zip with one page of directions |
| [starter-pack/](starter-pack/) | All of them as ready-to-run calculator files, in one zip |
| [prime-loader/](prime-loader/) | The HP Prime Loader web page and how it is built |
| [data-loader/](data-loader/) | The Data Loader: a spreadsheet into a calculator data file |
| [docs/](docs/) | User's guides, the book's notes, and how the Prime really behaves |

**Volume IV and extras**

| Folder | What is in it |
|---|---|
| [math-theory-claude/](math-theory-claude/) | Claude's 12 Math Labs (programs, notes, web versions), tested on the Virtual Calculator |
| [cipherlab/](cipherlab/) | Claude's CipherLab, five Volume IV labs about secret writing (programs, notes, web versions), tested on the Virtual Calculator; its index.html is the finale's web page, which a phone opens from the QR code drawn by CipherLab5_Claude, and which unlocks the message and checks its signature |
| [math-theory-combined/](math-theory-combined/) | Six labs that combine ChatGPT's and Claude's versions, and the three-version exercise |
| [extras/](extras/) | ChatGPT's number-theory labs, Sudoku (the bonus game), FDAES, Maple, showcase pieces |
| [other-calculators/](other-calculators/) | Some ports to the HP 50g and NumWorks; others will be uploaded as we get to them |

**For developers: the workshop**

| Folder | What is in it |
|---|---|
| [tools/](tools/) | Build scripts (starter pack, site pages) and PPL checkers |
| [verify/](verify/) | Testing records, round by round, with the checked files |
| [diagnostics/](diagnostics/) | Small probe programs used to find out how the Prime behaves |
| [python/](python/), [templates/](templates/) | MicroPython experiments; program templates |
| [candidates/](candidates/) | Where a new program waits before it joins the others (now AlarmLab, BoneLab, DisparityLab, FRatioLab, LaunchLab, OutbreakLab, SkewLab, and SlopeLab) |
| [math-labs/](math-labs/), [program-index/](program-index/) | Website pages, written by `tools/make_site_pages_v6.py` |
| [icons/](icons/) | The *Statisticles* icon, in the sizes that browsers, phones, and tablets ask for |

## Credits and thanks

Loading by copying files was found by [hp-prime-kit](https://github.com/JordiRigau/hp-prime-kit) (Jordi Rigau). Very special thanks to **[hpcalc.org](https://www.hpcalc.org)** (Eric Rechlin) and **[The Museum of HP Calculators](https://www.hpmuseum.org)** (David G. Hicks), which hold the HP calculator community together; we have no official affiliation with either, or with HP. Hundreds of community PPL programs were read as references while working out how the Prime behaves; none were copied, and credit is given where others' ideas were followed. If anything here is useful, it is a tribute to the many HP users who went before.

The long history of this project, version by version, is kept in [docs/README-history.md](docs/README-history.md). New here and want a guided tour? [START_HERE.md](START_HERE.md).

This repository, our books, and our *Statisticles* are independent works. HP Inc. (formerly Hewlett-Packard Company), Royal Consumer Information Products, Inc., Moravia Consulting spol. s r.o., NumWorks, their affiliates and licensees, and textbook authors and publishers have no affiliation with these works and do not sponsor or endorse them. HP, Hewlett-Packard, and HP Prime are trademarks of HP Development Company, L.P. NumWorks, SPSS, R, Excel, and other product names belong to their respective owners. We use them only to identify the products.

Teaching and demonstration aids, provided as-is: not validated for forensic, clinical, or legal use. Free for educational and personal use ([LICENSE](LICENSE.txt)). &copy; 2026 Roger Metcalf, MBA. Written with AI assistance (Anthropic Claude).
