# DisproLab in R

`disprolab.R` (round 91, 17 December 2026) is the R twin of the HP Prime candidate DisproLab and of `python/disprolab.py`. It was written by an AI assistant (Claude Opus 5.5, Anthropic) from the Python version, as a demonstration that one of our *Statisticles* can be carried into another language quickly, and it was then checked against the Python version, which is itself checked against SciPy and statsmodels and against the calculator program.

It needs base R only, with no packages:

```r
source("disprolab.R")
r <- two_groups(10000, 500, 90000, 500)        # Group A: 10% of the people, 50% of the counts
show_two(r)                                     # rate ratio 9.000 (95% CI 7.951 to 10.188), PAF 44.4%, Gini 0.400
show_stages(stages(10000, 90000, EXAMPLE_STAGES_A, EXAMPLE_STAGES_B))   # OJJDP's Relative Rate Index
show_adjusted(adjusted(EXAMPLE_STRATA))         # direct, SIR, and Mantel-Haenszel (1.381)
disprolab_menu()                                # menus and prompts, as on the calculator
```

From a terminal, `Rscript disprolab.R` opens the same menu.

`verify/round91/check_python_r_v1.py` compares it with the Python version at 1,000 random settings (400 of two groups, 300 of six stages and 300 of three age groups) and runs it from a terminal as a student would: 5 checks, 0 failed, with R 4.3.3 ([the output](../verify/round91/check_python_r_v1_output.txt)). That check found one fault, which the file now avoids. R keeps a whole number read from a file as an integer, and when the product of two integers is larger than about 2.1 billion, R gives NA. So every function turns its counts into ordinary numbers first.

Free for educational and personal use; not for sale or commercial redistribution; no warranty. A teaching and demonstration aid, not validated for forensic, clinical or legal use.
