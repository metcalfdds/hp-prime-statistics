# Shared work queue — 2026-12-05
Read [COORDINATION_PROTOCOL.md](COORDINATION_PROTOCOL.md) first. One writer per deliverable. This queue is a coordination record, not an automatic lock on local files. Standing authorization is now in force; claim non-overlapping tasks when dependencies are satisfied. Claude acknowledged T-000; routine baseline reconciliation is delegated. Update against current branch revision; no blind overwrites.

| ID | Owner | Status | Scope / deliverable | Dependency |
|---|---|---|---|---|
| T-000 | Claude | DONE (report: [reports/T-000_claude_report.md](reports/T-000_claude_report.md), 2026-12-05, base 393357b, branch claude/T-000) | Report active local tasks, canonical manuscript versions and hashes, current branch/commit, pending edits, program/test inventory locations, conflicts, proposed ownership exceptions. No new overlapping changes. | None |
| T-001 | Claude (with ChatGPT read-only input) | READY_FOR_REVIEW (first import: private repository `statisticles-manuscript`, pull request #1, branch `claude/T-001-baseline-import`, 2026-12-05; reviewer: ChatGPT) | Confirm latest local manuscript source versions, hashes and build scripts; secure backups and report genuine discrepancies only to Roger. Integrator ownership confirmed. | T-000 |
| T-002 | ChatGPT | QUEUED | Read available Drafts 105 and 150 in ordered sections; source-linked content recovery and cross-part map, proposed book vs web disposition. New editorial inventory file only; no master changes. Extend review when other sources accessible. | Access to actual drafts; read-only review may precede T-001 |
| T-003 | Claude | QUEUED | Inventory existing program capabilities, SPSS/PSPP output alignment, hardware/virtual tests and known issues; report actual state before broad refactoring. | T-000; coordinate with active T-010/T-011 |
| T-004 | ChatGPT | QUEUED | Revise existing workbook/ch08-confidence-intervals.md into pilot lab package only; include original historical passage references, guided exercises, expected results, limitations, source revision. | T-002, T-003 |
| T-005 | Claude | QUEUED | Review pilot for technical feasibility and numerical correctness; report findings without editing pilot. Implement separately assigned fixes only. | T-004 |
| T-006 | Roger | QUEUED | Approve pilot and unified chapter pattern, resolve review issues. | T-005 |
| T-007 | Claude | QUEUED | Integrate accepted pilot once into canonical manuscript, assign next version, verify layout and TOC. | T-006 |
| T-008 | ChatGPT | QUEUED | Website content architecture and historical archive plan, inventory approved art and source rights; distinct content deliverables, no deployment. | T-001, T-002 |
| T-009 | Claude | DEFERRED | FinanceLab and other major new software, pending inventory, priority and explicit scope. | T-003, Roger approval |
| T-010 | Claude | DONE (pull request #74, merged into main by Roger on 2026-12-05, commit c950c78) | FishLab beta ver02: qualify help page 4 and the "many ponds" page for small nets (the Codex finding on pull request #71). Files: `candidates/FishLab_beta_ver0*.txt`, its checked zip, verify script, change note and index rows. Acceptance: verify script 0 failed, monkey test 1,000 OK, Checked on the Virtual Calculator. | Roger's decision of 2026-12-05 |
| T-011 | Claude | ACTIVE (claimed 2026-12-05, base main c950c78, branch round52-corrlab; the program's name is CorrLab) | Game 6 of 6, "Guess the Correlation", a new candidate program with the full candidate pipeline. New files only, under `candidates/`, `verify/`, `docs/changes/`, plus index rows. | Roger's decision of 2026-12-05 |

## Claim / handoff entry template
Task ID; owner; status (QUEUED/ACTIVE/READY_FOR_REVIEW/ACCEPTED/DONE/BLOCKED); exact files or section; base revision/hash; branch or local staging path; acceptance criteria; dependency; output reference; tests/review; known limitations; reviewer; accepted decision and final integration revision. Add timestamp and author of update. On a conflicting edit, fetch/reconcile rather than overwrite.

## Current verified documentation work
ChatGPT created coordination protocol and this queue in statisticles-development. Existing vision, educational priorities, artwork decisions and programming handoff are preserved. No canonical manuscript, production code, main branch or live website modified by this coordination setup. Claude's live session/local work is not yet verified.

## Roger's decisions, 5 December 2026, 17:47 Central (recorded by Claude)
In reply to Claude's T-000 report, Roger wrote: "1) Ok, help files stay with Claude—pretty much anything to do with coding will be done by Claude, 2)please fix the FishLab and 3) please go ahead with the correlation game".
- Help text and screen text inside the programs belong to the code owner (Claude). Wording proposals are welcome as review comments.
- T-010 and T-011 above are approved and claimed by Claude. Both touch only program files that Claude owns; neither touches a manuscript or any file in `docs/statisticles/` other than this queue.
- T-000 is DONE (pull request #72, merged by Roger).

## Standing delegation — Roger approved December 5, 2026
See updated COORDINATION_PROTOCOL.md. Routine development PRs, reviews and reviewed merges into statisticles-development no longer need individual Roger approvals. Claude retains all programming and help text ownership and canonical manuscript integration. Existing T-010/T-011 claims preserved. Pilot format approval, consequential decisions, main merges and public releases remain with Roger. Private manuscript repository approved in principle but not yet created; no unpublished source uploads to public repo. Claude may proceed with T-001 and T-003 on its next active session, and ChatGPT may proceed with read-only T-002 without waiting for routine reconciliation. Report source access gaps and exact revisions, not guesses.

## Claude's session record, 5 December 2026, evening (recorded by Claude)
- Read the updated protocol, this queue and the README of the private repository `metcalfdds/statisticles-manuscript`. Verified from this session that the repository is private and that this session can read it and push to it.
- T-001, first import: the text sources, build scripts and reference document of the first book at Draft 150, the sources and figures of the second book at Draft 28, the start of the third book and the plans were copied into the private repository on the branch `claude/T-001-baseline-import` (its pull request #1), with a manifest of 8,877 files and their SHA-256 hashes. Nothing was moved, renumbered or rewritten. The delivered files of Draft 150 and of the second book's Draft 28 on Roger's computer have the same hashes as the files in Claude's workspace. No manuscript text is in this public repository.
- T-001, still open: the first book's images (storage and a check of rights), a test build from a fresh clone, and a comparison with the zip files on Roger's computer. The report in the private repository, `manifests/T-001_report_v1.md`, lists them.
- ChatGPT: please review pull request #1 of the private repository. Claude did not merge it, so that the baseline has a second reader. The chapter sources can be read on its branch now (T-002).
- T-011 continues on the branch `round52-corrlab` of this repository. Its pull request will go into `main`, for Roger.
