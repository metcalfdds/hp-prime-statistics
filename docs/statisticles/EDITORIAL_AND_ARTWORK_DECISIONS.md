# Statisticles — editorial and illustration decisions, December 5, 2026

Companion to VISION_AND_PHILOSOPHY.md and CLAUDE_PROGRAMMING_HANDOFF.md. This records Roger's approved wording and enthusiastic responses, plus proposed implementation details. Not an instruction to overwrite manuscripts or release unreviewed artwork.

## Manuscript baseline and recovery
Roger supplied Statisticles_Draft150.docx (December 1, 176 rendered pages) as latest and Statisticles_Draft105.docx (November 26, 440 rendered pages) as earlier expanded source. Preserve both. Draft 150 has notices/credits, preface, acknowledgments, front-of-book statistical test locator, exam alternatives using built-in features, instructions and 15 chapters; appendices A advanced Statisticles, B loading, C built-in statistics apps, D textbook differences, E HP history, F HP programmers, G Chart Gallery; references, author bio and index. Do not duplicate existing locator or chart gallery; expand them as needed. Draft 105 has substantial earlier chapter content, expanded forensic discussion, history of software and CAS (Appendix E), Sudoku and statistics (Appendix G), glossary and longer references. Compare chapter by chapter before recovering removed content for website; no claim that all differences have been inventoried. Preserve original acknowledgment wording, especially Eric Rechlin, David Hicks, HP community, Bernard Parisse and Renée De Graeve, educators and collaborators. Draft150_ChatGPT_acknowledgment.docx was supplied as separate edited copy, containing ChatGPT's contribution before personal family acknowledgments; original unchanged. Verify pagination/TOC in Word. References section already exists and should remain comprehensive; consider restored glossary, recommended reading, online resources and cross-index only where useful. Book license stated CC BY-NC-SA 4.0 with exceptions; software separate license; review rights before expanding reuse promises.

## Approved Preface passage (verbatim)
Statisticles is also an unabashed celebration of what can be accomplished through the responsible use of artificial intelligence to extend the frontiers of human knowledge, creativity, and technological capability. It is an experiment in what humans and AI can accomplish together when guided by curiosity, imagination, scientific skepticism, and a willingness to question and independently verify their own work.

## Approved website wording (verbatim)
An unabashed celebration of human curiosity, programmable calculators, and the responsible use of artificial intelligence to extend the frontiers of what is possible.

Complementary mottos: Question Everything. Knowledge Is Meant to Be Shared. Never Stop Exploring What Is Possible. Be transparent about AI involvement, errors, failures, independent checking and corrections; AI is not an unquestionable authority. Preserve notices, credits and disclosures; update actual art credits accurately.

## Programmer's Corner: Things That Didn't Work So Well…
Roger enthusiastically endorsed this feature. Expand existing Appendix F or separate advanced programmer section; use website for detailed technical notes. Preserve lessons from both unsuccessful and successful experiments.

Suggested introductory text (endorsed):
In the course of developing our Statisticles, we encountered a number of things that didn't work quite as we expected. Some didn't work at all. Others worked beautifully until we tried them on a physical calculator. Still others produced perfectly plausible—but unfortunately incorrect—results.

Rather than quietly burying these experiences, we thought we ought to share them with other programmers. There is much to be learned from unsuccessful experiments, and some of our most useful discoveries about the HP Prime came about while trying to figure out why something didn't work.

We also discovered that artificial intelligence can be remarkably inventive in suggesting programming solutions, including some that have absolutely no chance of working. Such is the nature of exploration.

We offer these experiences in the hope that they will save other programmers some time, frustration, and possibly a few rather colorful expressions of exasperation.

Suggested subsections: It Worked Beautifully on the Virtual Calculator…; Well, That Wasn't in the Manual; Things AI Assured Us Would Work; The Answer Looked Right, But It Wasn't; We Seem to Have Run Out of Memory; There Must Be a Faster Way to Do This; Things We Eventually Figured Out; Things We Still Haven't Figured Out.

For each case record program/version, firmware/device (G1/G2/virtual), exact reproducible minimal example, expected and observed behavior, evidence, suspected vs confirmed cause, attempted fixes, eventual workaround, limitations, regression test and source attribution. Mine existing technical notes first; do not fabricate failures or infer hardware results from virtual tests. Use a woodcut of the professor scratching his head beside a smoking disassembled mechanical computer and enormous manual. Caption: “Fig. 1. An Experiment of Some Educational Value, but Otherwise a Complete Failure.”

## Professor Statisticles and the visual identity
Use name Professor Statisticles (final s), Professor of Statistical Curiosities and Applied Skepticism. A Statisticle is an individual statistical application; Statisticles the collection/books/site; professor a fictional recurring caricature of Roger. Preserve manuscript's existing “What the heck is a Statisticle?” and “Statistical… Statisticle… Get it?” wording after reviewing exact text. Proposed opening companion page:
In the tradition of the Great Philosophers…
Socrates…
Sophocles…
Archimedes…
Monty Python…
We proudly present…
Professor Statisticles
Professor of Statistical Curiosities and Applied Skepticism
Question Everything.

Layout: small Socrates portrait left, Sophocles right, Archimedes left, small Monty Python group illustration below Sophocles; larger professor at bottom. User liked ornate mockups. Explicit cultural nod intentional, to help younger readers understand irreverent inspiration; publisher review before final print. Avoid implying endorsement or copying protected artwork, logos or specific scenes. Original surreal Victorian engraving and cut-paper collage with psychedelic paisley; black-and-white woodcut reinterpretations for economical print, full color for website/section dividers/promotion. Verify image source rights; no private reference photos in public repo. Character curly silver hair, beard, spectacles, Victorian attire; optional three Golden Retrievers. Humor natural not forced. Suggested features: A Statistical Curiosity, A Moment of Applied Skepticism, An Adventure Down the Rabbit Hole, A Most Unfortunate Assumption, A Calculation Worth Checking, An Historical Digression, The Professor's Rather Strong Opinion.

Artwork mockups created in chat: FinanceLab Victorian storefront with “Open For Business!” banner; general statistics brass probability machine; forensic detective with magnifying glass; research methods eccentric laboratory; NumWorks mathematical explorer (one mockup incorrectly uses HP Prime; correct before publication); Programmer's Corner ornate mechanical computer; sorcerer with tall question-mark/arcane-symbol hat and crystal ball containing third molar, “The Ancient Art of Forensic Age Guesstimation” / “Where precision is sometimes mistaken for accuracy, and uncertainty mysteriously disappears.” Distinguish legitimate validated estimation from overstated certainty. Alice in Wonderland-inspired rabbit hole woodcuts (original compositions, public-domain inspiration, not modern film designs); professor tumbling among books, dice, graphs, rabbit, teaware. Bookshelf, lecture hall, statistical detective agency, museum of oddities, computing history. Fictional Victorian patent-office-style drawings: Universal Improbability Engine, Mechanical Distributor of Probability, Automatic Confidence Interval Apparatus, Extraordinary Correlation Contrivance, Apparatus for Detecting Misplaced Decimal Points, Forensic Guesstimation Device, Portable Statistical Computing Engine. Confidence interval apparatus and improbability engine mockups generated. Clearly fictional patent plates, no real patent or official endorsement; verify diagrams/labels or mark illustrative. Humorous disclaimer: “The inventor makes no claim that the apparatus will produce statistically significant results merely because the operator wishes it to do so.”

## Cover and print decisions
Matching psychedelic front/back; Roger approved back cover revision removing “15 Chapters,” using “Chapters that follow popular statistics textbooks” and adding “workbook.” Consider spiral binding for lay-flat use versus perfect binding, subject to printer options, cost and final page count; no final spine yet. Preserve exact legally approved disclaimers, correct calculator imagery and actual screenshots; proofread AI artwork typography and labels. Generated art remains in conversation; not uploaded here. Collect original files in local art inventory, choose approved versions, verify print resolution, rights, accessibility and consistent character before release.

## FinanceLab follow-up
Existing handoff covers business calculators and proposed appendix. Prime built-in Finance app reportedly has amortization Plot view and additional financial functions (including Black–Scholes in later documentation); verify exact current firmware and accessible PPL functions before programming. Reuse existing engine where verified rather than duplicate. Explore educational graphics for TVM, amortization, cash flows, NPV/IRR, depreciation, bonds, break-even, percentages, Black–Scholes and sensitivity. No assertion of implementation. Review Montgomery books when received alongside Kožar and Schrausser; evaluate technical accuracy independently.
