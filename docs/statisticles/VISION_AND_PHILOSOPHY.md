# Statisticles — philosophy, vision and ideas register

4 December 2026. Working record of Roger D. Metcalf's discussion with ChatGPT. Roger endorsed preserving the philosophy and ideas for future use. This supplements PROJECT.md, ROADMAP.md and STYLE_GUIDE.md; it does not supersede the existing manuscripts or establish publisher or manufacturer commitments.

## The Statisticles philosophy

**Question Everything.**

- History tells us why.
- Mathematics tells us how.
- Technology lets us explore.
- Empirical evidence tells us whether it works.
- Critical thinking tells us whether we should use it.

**Knowledge is meant to be shared.**

**Statisticles.org — Statistics for the Statistically Curious.**

Retain the complementary instructional motto: Calculate. Visualize. Explore. Question. Understand. (Earlier variants: Calculate. Visualize. Explore. Understand.; Calculate. Visualize. Explore. Verify. Understand.) Final presentation can be decided during design.

The purpose of scientific education is not to produce students who know all the accepted answers, but to produce students who know how to determine whether those answers are correct.

## Origin, mission and economics

Roger began with two aims: help math-averse students understand statistical concepts through interactive calculator programs; demonstrate the underutilized capabilities of the HP Prime. The books expanded into history of statistics and statistical software, then were pruned to remain manageable. Recover the removed material for the website, rather than forcing it back into the book.

This is a noncommercial educational contribution, not a money-making project. Free programs, free electronic books, free website articles, datasets, worksheets and demonstrations; aim for printed books at publisher's production cost. No paywalls, compulsory subscriptions or advertising proposed. Pursue Mavs Open Press publication, subject to agreement. Distinguish free access from open reuse rights; preserve existing license and copyright until Roger approves any changes. No assumption that third-party references or images may be redistributed.

Give back to students and the HP community. Acknowledge hpcalc.org, Eric Rechlin, The Museum of HP Calculators, David G. Hicks, contributors and cited predecessors. Send visitors to these resources; do not compete with them. Preserve existing credits and acknowledge AI assistance accurately.

The free HP Prime Virtual Calculator is central, not an afterthought. With a compatible computer, a student should be able to complete the HP Prime learning activities without purchasing hardware. Provide clear access to the existing Prime Loader and Data Loader. Encourage students who enjoy the virtual calculator to consider owning a physical HP Prime, without making purchase a prerequisite. Appreciate HP and its calculator licensees, including Moravia; consider educational-resource links, recognition, discounts and technical cooperation, without assuming any agreement, endorsement or sponsorship. Preserve the exact disclaimer: “Not affiliated with or endorsed by HP Inc. or its calculator licensees.” Keep scientific independence.

## Calculator and software strategy

HP Prime is the flagship; NumWorks adaptations, legacy HP history and preservation, and possible Casio expansion. No priority for TI program development because TI and third parties already have substantial educational infrastructure (e.g. Triola textbooks). This is not criticism of TI: Roger particularly likes the TI-89 and TI-92 and their DERIVE-related CAS. Celebrate TI and other manufacturers' technological contributions in historical coverage. Enthusiastic about HP, appreciative of all calculators, independent of every manufacturer.

Statisticles output intentionally resembles SPSS where appropriate. Software Laboratory should feature PSPP as a primary free SPSS-style companion, plus jamovi, JASP, R and SPSS, with further comparisons using Minitab, JMP, NCSS, Stata, SAS and other tools as useful. Keep software-specific tutorials online rather than bloating the print book. Use identical datasets and matched methods; annotate screenshots and output; compare defaults (variance assumptions, quartiles, missingness, exact/asymptotic tests, continuity corrections, ANOVA sums of squares, optimization and precision). Teach interpretation and independent verification, not merely menu navigation. Do not claim equivalence without testing. Use no-cost software paths whenever practical.

## Book and workbook

Preserve existing manuscripts and chapter structure, coordinate with Claude, and avoid unnecessary duplication. Proposed unified companion/workbook or volumes covering introductory statistics, forensic statistics, research methods and NumWorks adaptations; final organization requires reconciliation with current drafts. Use existing psychedelic covers as section dividers where appropriate (orange/multicolor, green, blue, amber). Preserve slightly arced bubble lettering, accurate calculator imagery, approved disclaimers and legibility. Rigorous without academic stodginess.

Teach history before formulas where useful: what practical problem prompted the method? Gosset and small-sample brewing experiments at Guinness; Fisher and agricultural research at Rothamsted; survival analysis and incomplete observations. Verify historical details against original sources before publication.

Chapter questions: Why was the method developed? What question does it answer? How does it work? Can we see it work? When should we use it? When should we NOT use it? Include objectives, concept, foundations, worked examples, calculator instructions, guided investigations, practice and applied problems, misconceptions, interpretation and solutions. Calculate / Explore / Think. Ask students to predict before manipulating parameters. Prototype: workbook/ch08-confidence-intervals.md, a supplement to existing Chapter 8, not a replacement. Independently check calculations and actual device steps before release. Distinguish confidence, prediction and tolerance intervals.

## Website information architecture (proposed)

Primary domain Statisticles.org; consider redirecting .com and .net. Preserve existing program and loader URLs. Use GitHub as version-controlled common workspace; Cloudflare and existing hosting arrangements to be inspected before any deployment.

1. Books: free downloads, print information, section resources.
2. Program Library: descriptions, version/test status, screenshots, links, loaders and classroom activities.
3. Statisticles Laboratory: browser-based interactive demonstrations, no calculator required where possible.
4. Software Laboratory / Understanding Your Statistical Output: comparable analyses, annotated output, reusable datasets.
5. Teaching Resources: exercises, instructor materials, solutions, classroom demonstrations and textbook cross-references.
6. The Stories Behind the Statistics: original motivations, biographies, publications, historical datasets and calculations.
7. History of Statistical Computing / From Statistical Tables to the Computer in Your Pocket: tables, mechanical instruments, scientific and programmable calculators, magnetic cards, early CAS (HP 28/48, TI-92/89, DERIVE and Soft Warehouse), mainframes, early and modern software (SPSS, BMDP, SAS, Minitab, S, R, Stata and others). Verify sources and reproduction rights.
8. Statistics in Forensic Science: scientific validity, error rates, likelihood ratios, uncertainty, human identification, evidentiary interpretation and misuse.
9. Programmer's Corner: link to existing PPL knowledge base, measured limits, diagnostics, benchmarks and community contributions.
10. Adventures Down the Statistical Rabbit Hole / Statistical Errors Archive (working names): see below.
11. About / Why Statisticles? / The People Who Made This Possible: mission, community gratitude, free virtual calculator, optional physical calculator ownership, independence.

The book is finite, structured and curriculum-oriented; the website is a living exploratory resource. Use stable links in the book for extended articles, software tutorials and updates. Accessibility, mobile readability, clear source citations and accessible alternatives to graphical/color-only content. No need to have every website section finished at initial publication.

## Statistical Errors Archive / Errata Project

Recover and verify earlier investigations, distinguishing true mistakes, wrong headings, transcription errors, miscalculations, historical approximations, rounding, differing conventions and statistical misinterpretations. Record author/title/edition/page, original and corrected value, derivation and reproducible code, provenance across editions, erratum status, possible consequences and evidence of actual effects if available. Include our own mistakes and corrections, welcome corrections, avoid personal blame. Repetition is not replication. The age of an error does not confer validity upon it, and the frequency with which it is repeated does not constitute independent verification.

Initial sources already in repository:
- [CRC table audit](../dev/crc-table-check-2026-11-15.md): report claims 39,164 values across 57 tables, 2,834 discrepancies larger than one printed last-place unit, 2,006 off by one, clustered errors. Independently reproduce before scholarly claims; distinguish affected cells from distinct underlying errors. Trace 6336 versus 6366 F value across editions. Explore error count models (Poisson/negative binomial with appropriate exposure), clustering, uncertainty, and distributions such as Burr XII for positive error magnitudes if supported; consider publishable research on accuracy and propagation of table errors.
- [FDAES student guide](../../extras/fdaes/FDAES_Student_Guide_v1e.md): reported Mincer 1993 stage E male mandibular third molar 69.4% corrected to 29.4% in 1993 erratum, reappearing in 2010 textbook; reference sample limitations. Other examples Gustafson's ±3.63, Johanson coefficient, Lamendin mean error versus SD. Retrieve companion “How the Errors Propagated” from Roger/Claude; independently check original publications and distinguish documented propagation from inferred reliance.
- Roger found an error himself in a graduate nonparametric statistics textbook; recover details when available.

The unknown denominator: cannot infer how many legal cases, expert reports, research results, spreadsheets or decisions were affected. Documented occurrences are not a measure of downstream harm. A published erratum does not automatically correct earlier work. Discuss citation versus replication, limitations of peer review, reproducible methods and ethical verification. Potential independent academic articles subject to rigorous verification.

## Evidence-based forensic science

Roger's classroom principle: Question everything. Why do we use this procedure? “We've always done it that way” is not adequate justification. Tradition can explain why a procedure was adopted; it cannot establish scientific validity. Teach empirical validation, realistic error rates, independent replication, assumptions, uncertainty, failure conditions and what evidence would warrant revising or abandoning a method. Distinguish clinical developmental assessment from forensic/legal inference about an individual's chronological age. A useful method for one purpose is not automatically valid for another. Preserve educational-use/casework disclaimers, and do not overstate the capability of FDAES or other teaching software. Evidence, not anecdotes or guesses.

## Workflow and preservation

Roger directs and approves; Claude retains primary programming role and accumulated PPL expertise; ChatGPT focuses on educational content, historical research, statistical review, design, website, publishing and outreach. Shared repository documentation bridges private conversations. Use separate branches and Roger-approved pull requests; no merge or production deployment without approval. Keep existing tests, code, credits, loaders and license intact. Coordinate before modifying shared files. Check main for changes before integration.

Roger identified the manuscript folder Statisticles on his computer and a separate technical knowledge base. Google Drive connection verified, but project folders were not yet visible at last check. Review originals read-only first. Inventory earlier drafts by draft number, topic, original source, references, destination, rights and editorial status; recover deleted material without rewriting blindly. Do not publish private manuscripts or third-party copyrighted sources without approval.

## Publishing and outreach

Explore Mavs Open Press, digital distribution and print at cost, OER directories and cataloging (eligibility to be checked), stable identifiers/DOIs and institutional archiving, calculator community links, statistics and forensic science/criminology educator outreach. Focus on easy adoption without added student costs. Review licensing, accessibility, and publisher requirements before release. No promises about external promotion, price or institutional acceptance.

## Next steps

Review current and earlier manuscripts; inventory existing and removed content; reconcile this register with PROJECT.md and current chapter mapping; verify the pilot module; prepare a website sitemap and prototype; maintain an evidence/errata register and source-checking workflow; identify the first historical and software comparison articles. All are proposed development tasks, not claims of completion.

