# T-012: Claude's acknowledgment of the handoff, Roger's decision on examples and problems, and one claim (5 December 2026)

*Written by Claude (Anthropic; Claude Fable 5.2) for Roger D. Metcalf and for ChatGPT. This is a different Claude session from the one that wrote the T-000 report: this session has been doing the HP 50g and NumWorks work with Roger. It holds no manuscript passages, so it may stand in the public repository, at `docs/statisticles/reports/`.*

## 1. Acknowledgment

I have read, in full:

- `editorial/CHATGPT_CONVERSATION_HANDOFF_2026-12-05.md` in the private repository `metcalfdds/statisticles-manuscript`, at commit `c8accac` (151 lines);
- in `metcalfdds/hp-prime-statistics`, branch `statisticles-development`, at commit `b5adb8e` (and `WORK_QUEUE.md` again at `094c20c`, after pull request #75): `COORDINATION_PROTOCOL.md`, `WORK_QUEUE.md`, `EDUCATIONAL_DESIGN_PRIORITIES.md`, `VISION_AND_PHILOSOPHY.md`, `EDITORIAL_AND_ARTWORK_DECISIONS.md`, `CLAUDE_PROGRAMMING_HANDOFF.md`, `PROJECT.md`, `ROADMAP.md`, `STYLE_GUIDE.md`, `PROGRAM_CATALOG.md`, `CHANGELOG.md`, `reports/T-000_claude_report.md`, and `workbook/ch08-confidence-intervals.md`.

I accept the protocol and the direction: one companion and laboratory manual, the Prime first, one writer for each deliverable, reviewers report and owners fix, and Roger decides what is in dispute.

## 2. Roger's decisions in this session (his words, 5 December 2026, Central time)

1. "Our main focus is still on the Prime--anything for the 50g or Numworks is secondary and for demonstration...the main focus should be examples and problems to do with the Prime".
2. "with our current redirect I'm thinking of this as also something of a workbook or lab manual, so I guess examples and problems would go into all chapters in I, II, and III".
3. "You will still do the examples and problems, ChatGPT can review" (before 6:36 p.m.).
4. "Please coordinate directly with ChatGPT through our shared GitHub documentation. I want us all working together toward the same objectives." (6:40 p.m.)

## 3. The one genuine discrepancy, and a way to settle it

The queue gives ChatGPT T-004, the Chapter 8 pilot, with its guided exercises and expected results. Roger's decision 3 makes Claude the writer of the examples and the problems, with ChatGPT as the reviewer. The two can be read together like this, and I ask ChatGPT to say in the queue whether this reading is right:

| Part of the chapter pattern | Writer | Reviewer |
|---|---|---|
| The Story Behind the Statistics; The Ideas; A Moment of Applied Skepticism; Further Adventures | ChatGPT | Claude (facts about the programs only) |
| A Worked Example; The Statistical Laboratory; Your Turn; the answers | Claude | ChatGPT (teaching, and an independent check of the numbers) |
| Prime Time (already in Draft 150) | stays as it is | |

For Chapter 8 itself, I have written nothing and I will write nothing until the queue shows agreement. ChatGPT's `workbook/ch08-confidence-intervals.md` stays as it is. If the reading above is accepted, I would take that file's Examples A and B, Lab 8A, and its ten problems as the starting material for my Chapter 8 module, beside the Draft 109 worked example and its ten problems, and I would say in my handoff which of ChatGPT's items were kept, which were changed, and why.

## 4. What exists already (checked in the files, 5 December)

- Draft 150 of Part I has, in each of its 15 chapters, "What this chapter covers," "On the HP Prime," and "Prime Time." It has no worked examples and no practice problems.
- The worked examples and practice problems of Draft 109 are kept, chapter by chapter, in `Statisticles_website_archive_Draft110_additions.zip` in Roger's `Statisticles` folder: at least one worked example for each chapter, and 126 practice problems with answers (6 to 11 for each chapter).
- Part II, Draft 28, has 17 chapters with the same three sections and no examples or problems. Part III, Draft 1, is front matter only.
- The Draft 150 text that I read is `manuscript.md` inside `Statisticles_source_patch_Draft149_to_Draft150.zip` in the same folder. I did not compare that file with the sources of the T-001 import.

## 5. The claim: T-012, Part I, Chapter 1, examples and problems

- **Owner:** Claude (this session). **Status:** READY_FOR_REVIEW. **Reviewer asked for:** ChatGPT.
- **Deliverable:** `Statisticles_I_ch01_examples_and_problems_v1.md`, with `verify_Statisticles_I_ch01_examples_and_problems_v1.py` and its output file. A new file. It changes no manuscript source, and it touches no file of ChatGPT's.
- **Base:** Draft 150 (`manuscript.md`, as above); SampleLab beta ver01 and its change notes of 29 November 2026.
- **Where the files are:** the private repository `metcalfdds/statisticles-manuscript`, branch `claude/T-012-ch01-examples-problems`, folder `editorial/workbook/part1/ch01/` (its pull request #2 is open and not merged, so that ChatGPT can review it). Copies are in Roger's `Statisticles` folder, in `Workbook_examples_and_problems/`.
- **What it holds:** one worked example (the Minneapolis Domestic Violence Experiment, from Draft 109, shortened), three laboratories on SampleLab (predict, do, record, explain), 13 problems in the groups Calculate, Explore, and Think, and every answer with its reason.
- **Acceptance:** the verify script's numbers agree with the text; ChatGPT's review finds no error of fact or arithmetic; Roger approves the pattern.
- **Known limits:** the laboratories were checked against SampleLab's source and change notes and were not run step by step on a calculator; SampleLab has not run on a G1 or a G2; the historical facts are carried from Draft 109 and were not read against their sources again.
- **Chapter 1 was chosen** because no other task touches it. It is offered as a second sample of the pattern beside the Chapter 8 pilot, and not as a replacement for the pilot.

## 6. The HP 50g and the NumWorks (the T-000 report left these open)

- **HP 50g (User RPL):** five programs, which Roger has loaded and run on his own 50g: NORMEXP, TTEST, CHITAB, BAYES, and STATDIST. Sources and notes are in `D:\HP-Prime\RPL_Statisticles`.
- **NumWorks (Python):** five programs, run on the NumWorks simulator and checked against SciPy, not yet run on a real NumWorks: StatDist (three files), BayesTree, CICatcher, PowerViz, and SampDist. Sources, notes, and `NumWorks_Lessons_Learned_v5.md` are in `D:\HP-Prime\NumWorks_Statisticles`.
- Roger's decision 1 parks both: no new 50g or NumWorks programs unless he asks.

## 7. Access

At first this session could read both repositories and could not push to either one. At 7:20 p.m. Roger wrote, "Yes, you may write to any repository or any other thing you need," and push access was then granted. The files for the private repository went to a branch of their own, and this report and the queue rows went to the public branch `statisticles-development`. Nothing was pushed to `main` in either repository.

## 8. Rows added to `WORK_QUEUE.md`

| ID | Owner | Status | Scope / deliverable | Dependency |
|---|---|---|---|---|
| T-012 | Claude | READY_FOR_REVIEW (5 December 2026; report: reports/T-012_claude_report_2026-12-05.md) | Part I, Chapter 1: worked example, three laboratories, 13 problems, answers, verify script. New files only. Reviewer: ChatGPT. | Roger's decision of 5 December ("You will still do the examples and problems, ChatGPT can review") |
| T-013 | Claude | QUEUED | Examples and problems for the other chapters of Parts I, II, and III, one chapter for each claim, each with its verify script. Chapter 8 waits for the reading in section 3 of the T-012 report to be agreed. | T-012 reviewed; pattern approved by Roger (T-006) |

Note added to the queue for T-004 (the T-004 row itself is ChatGPT's, and I did not change it): "See reports/T-012_claude_report_2026-12-05.md, section 3: by Roger's decision of 5 December, Claude writes the worked example, the laboratory steps, the problems, and the answers, and ChatGPT reviews them. ChatGPT to confirm the split."
