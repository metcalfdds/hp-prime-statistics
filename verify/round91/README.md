# Round 91 (17 December 2026): DisproLab beta ver01, a candidate

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the question, the direction and the decisions are the author's; the code, the drafting and the checking were done with Claude Opus 5.5 (Anthropic) on 17 December 2026.*

Roger's question at 06:58 was whether criminal justice has a weighted analysis for "Group A is 10% of the population but accounts for 50% of the crime". At 07:05 he said that he wanted the methods and how to do them, not why the rates differ. At 07:10 he asked, "Can we make it an interactive Stata or Python program or, hey, one of our Statisticles?"

This round made the following:

- **`candidates/DisproLab_beta_ver01.txt`**, a new candidate. It covers two groups (a table of rates and ratios, a test of proportionality, bars, and the Lorenz curve), OJJDP's Relative Rate Index stage by stage, and rates adjusted for age. Its change note and device checklist are in [docs/changes/DisproLab_beta_ver01_NOTES.md](../../docs/changes/DisproLab_beta_ver01_NOTES.md).
- **`python/disprolab.py`**, the program's twin in Python and its reference. Run it, and it works through menus and prompts; import it, and its functions are `two_groups`, `stages`, `adjusted` and `poisson_limits`. It needs only Python 3.8. `python/test_disprolab.py` checks it against SciPy, statsmodels, exact fractions and simulation (30 checks, 0 failures).
- **`verify/verify_DisproLab_beta_ver01.py`**, which checks the program against `disprolab.py` in the PC harness (53 checks, 0 failed), and the monkey test's output (1,000 of 1,000 runs OK).
- **`r/disprolab.R`**, the same program in base R, with its [README](../../r/README.md), made at 07:57 after Roger asked to "show that AI can easily make Python or R versions of such programs too". `check_python_r_v1.py` compares it with the Python version at 1,000 random settings (400 of two groups, 300 of six stages and 300 of three age groups) and runs it from a terminal as a student would, with its menus for all three topics (5 checks, 0 failed; [the output](check_python_r_v1_output.txt)). The check found one fault in the first draft, which is mended: R keeps a whole number as an integer, and a product of two integers over about 2.1 billion is NA, so every count is now made an ordinary number first. A second fault, found by running the menus, is mended too: the R menu at first read the stages and the age groups only from the examples, and now asks for them, with the calculator's limits and its sentence when a count is refused.

**In the book and on the website** (the manuscript repository, `statisticles-manuscript`): Volume II's Chapter 14 is `book3/ch14_v10.md`, with DisproLab's ideas, its directions and Figures 14.3 to 14.10 (renders from the harness, in `editorial/artwork/screens_2026-12-17_pc/`, to be replaced by captures from the Virtual Calculator), a worked example, three exercises with answers, and "Further adventures — the same program in Python and R"; five new references are in `book3/references_added_r91_v1.md`. Volume IV's programmers chapter is `book5/ch01_v12.md`, with a section on carrying a *Statisticle* to Python or R with an AI assistant. The website's material has a new page, `website/Statisticles_com_disprolab_page_v1.html`, and the download page is version 2, with a section on the Python and R versions.

`DisproLab_screens_harness_render.png` shows nine screens as `tools/page_render_v1.py` painted them from the harness's record. It is an estimate of the screens, not a capture from the calculator.

**Not done:**

- The program has not been Checked or run on HP's Virtual Calculator, because the installer is on `D:\HP-Prime`. So there is no checked file and no `Z1` check yet.
- It has not been run on a G1 or a G2.
- The Lessons Learned did not change. Nothing new about the Prime was found.
