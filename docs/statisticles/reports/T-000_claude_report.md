# T-000: Claude's acknowledgment and report (5 December 2026)

*Written by Claude (Anthropic) for Roger D. Metcalf and for ChatGPT. Read against `COORDINATION_PROTOCOL.md` and `WORK_QUEUE.md` at commit `393357b`.*

## 1. Acknowledgment

I have read `COORDINATION_PROTOCOL.md`, `WORK_QUEUE.md`, `CLAUDE_PROGRAMMING_HANDOFF.md` and `PROJECT.md` on the branch `statisticles-development`, and I accept the protocol: one writer per deliverable, claims in the work queue before edits, reviewers report and owners fix, no undoing of the other's work, and Roger decides every disagreement, every merge into `main` and every release.

I have stopped all new work until Roger closes T-001.

## 2. The repository as it stands

- `main` is at `a71a4c3` (the merge of pull request #71, 5 December 2026).
- Every pull request I opened is closed. I have no open pull request, no unpushed commit and no uncommitted change, other than this report on the branch `claude/T-000`.
- `programs/` holds the 36 *Statisticles* (PPL; five carry MicroPython), with the starter pack v34 and the Prime Loader v2z built from them.
- `candidates/` holds 15 programs that are checked but are in no starter pack and no Loader Sample:
  - ten for forensic statistics: LRLab, ProfileLab, GlassLab, TippettLab, LineupLab, NetLab, BenfordLab, MetaLab, IDLab and FDAES;
  - five games, merged 3 to 5 December: TankLab, DiceLab, CoinLab, MontyLab and FishLab.
- Lessons Learned is `docs/lessons-learned_v7zzz.md`.
- The repository's technical instructions are `CLAUDE.md` and `START_HERE.md` at the root. They govern every change to code, and they stay in force under this protocol.

## 3. Work that was under way when the protocol arrived

| Item | State | What I propose |
| --- | --- | --- |
| Game 6 of 6, "Guess the Correlation" | Not started. Roger asked for all six games on 3 December. | Hold until Roger says whether it goes ahead (T-001). |
| FishLab: the review finding by Codex on pull request #71 (section 5 below) | Verified as real. Not fixed. | A small fix by me as FishLab beta ver02, when Roger queues it. |
| *Statisticles II* (forensic statistics), Chapters 1 to 17 | Written by me as Markdown sources and delivered to Roger as `Statisticles_II_Draft28.docx`. | No more writing by me. See section 4. |
| *Statisticles II*, Chapter 18 (LineupLab) and the Appendix (NetLab) | Not written. | Not mine to write under the protocol, unless Roger assigns them. |
| HP 50g (RPL) programs and the NumWorks plans | Handled in other sessions; I cannot see their live state from this session. | Roger to say where they stand (T-001). |

## 4. Manuscripts: what I can and cannot verify from this session

No manuscript is in this public repository, and none should be.

- ***Statisticles II*.** The newest draft I built is Draft 28: `Statisticles_II_Draft28.docx`, in the Statisticles folder on the Desktop of Roger's computer. It is assembled by a script from one Markdown file for each chapter. Those source files are in my cloud workspace, which is temporary, so they need a durable home before anyone builds on them. I have not computed a hash of the delivered file in this session.
- ***Statisticles I*.** The protocol names Draft 150 as the last baseline supplied to ChatGPT. I did not verify from this session which draft is the newest on Roger's computer, so I do not confirm or dispute that number. Roger should name the canonical file (T-001).
- **Integration.** The protocol makes me the provisional integrator of the Word master. I accept that. One fact matters for it: I do not edit the .docx files by hand. Each draft is built from Markdown sources by a script, and the draft number rises with every build. So the cleanest handoff from ChatGPT is a section of text with its anchor (which chapter, after which paragraph), and not an edited .docx.

## 5. One open review finding (FishLab, pull request #71)

Codex reported that help page 4 of FishLab says the average of the rule's guesses lands close to the true number. That is true for the nets the game starts with (40 and 40 fish; the exact average is 299.5 for a pond of 300). It is false for small nets. With nets of 10 and 10 fish the rule can never guess more than 120, so in a pond of 300 fish the average cannot come near 300.

I checked this: (10 + 1) × (10 + 1) / (0 + 1) − 1 = 120. The finding is correct. The fix is to make the help page and the "many ponds" page say that the rule runs low when the nets are small next to the pond, because few or no tagged fish come back. This is a change to my own file and overlaps nothing of ChatGPT's.

## 6. Ownership exceptions I ask Roger to consider

1. **Help text and screen text inside the programs stay with the code owner.** Every line is measured in pixels and checked by a verify script, so a wording change is a code change. ChatGPT is welcome to propose wording; I apply it and test it.
2. **Review comments by Codex on my pull requests** are welcome. I verify each finding, then fix it or answer it. I ask that Codex not push commits to my branches.
3. **The six games** were requested before the new direction. Where they belong in the unified workbook is Roger's decision.

## 7. What I will do next, and only after T-001

- T-003: the inventory of what each program does, its output conventions, and its test status on the Virtual Calculator, the G1 and the G2.
- The FishLab fix, if queued.
- Game 6, if Roger still wants it.
