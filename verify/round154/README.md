# Round 154 (1 January 2027): two candidates from the old statistics programs

**What Roger asked.** 1 January 2027, 21:19: "ANd all these old stats programs we're resurrecting, if you see anything interesting in them that we don't have, think about implementing it". 22:42: "I saw in one of the programs that it used a pair chart to display sum of squares within and sum of squares between and I thought that was a great demo", and "Not PAIR chart but PIE chart". 23:16, asked whether to put the two drafts on GitHub as candidates: "Yes build them".

**What was done.** Two programs, each written new and put into `candidates/`:

- **OutbreakLab beta ver01**: which food made them sick? The 75 records of a church supper in 1940, from the public-domain program Epi Info 6 ([change note](../../docs/changes/OutbreakLab_beta_ver01_CHANGES.md)).
- **FRatioLab beta ver01**: what makes F large? A group that a finger drags, and a pie of the two sums of squares, an idea from the Rice Virtual Lab in Statistics ([change note](../../docs/changes/FRatioLab_beta_ver01_CHANGES.md)).

No program of `programs/`, no starter pack, and neither loader page changed.

## The records

| File | What it is |
| --- | --- |
| `make_outbreaklab.py`, `outbreak_template.tmpl`, `OSWEGO.REC` | the build of OutbreakLab: the template, the data file of Epi Info 6, and the script that reads the file and writes the program |
| `make_fratiolab.py`, `fratio_template.tmpl` | the build of FRatioLab, which takes its helper routines from OutbreakLab under its own prefix |
| `labkit.py` | what the two verify scripts share: the PC harness with the device facts, the widths of the letters, the static rules, the layout of every screen, the message boxes, the returned line, and the check of the checked file. A new candidate's script can use it as it is. |
| `../verify_OutbreakLab_beta_ver01.py`, `..._output.txt` | 43 checks, 0 failed |
| `../verify_FRatioLab_beta_ver01.py`, `..._output.txt` | 42 checks, 0 failed |
| `../monkey_OutbreakLab_beta_ver01_output.txt`, `../monkey_FRatioLab_beta_ver01_output.txt` | 1,000 runs each, 1,000 OK |
| `gate_output.txt` | the gate (PASS for both), the case scan, the scans of the screens' words, and the name check over all programs |
| `source_facts.json` | what the help pages say, and where it was read |
| `OutbreakLab_tour.png`, `FRatioLab_tour.png` | the main screens of the two tours on the Virtual Calculator |

To run a verify script: `export HPKIT=/path/to/hp-prime-kit-HEAD`, and then `python3 verify/verify_FRatioLab_beta_ver01.py`.

## What the round taught

- **A pie that changes with a finger needs no more than two polygons**: the whole circle in one color, and the smaller slice on top of it in the other one. A slice of more than half a circle is never drawn, so the polygon always turns the same way. Seventy-two points make a circle 50 pixels wide look round.
- **A list of texts and their widths is worth keeping.** A page with 14 names and 14 numbers took several times as many statements when every width was measured at every draw.
- **The comma routine costs many statements**, and a number under 1,000 needs no comma. The two programs skip the routine for such a number.
- **In the harness every run starts with the same random numbers** unless the script gives it a seed, because its clock starts at the same time. A check that draws "100 studies" in 100 new harnesses draws one study 100 times. Draw them in one harness.

Not run on a G1, a G2, or iOS.
