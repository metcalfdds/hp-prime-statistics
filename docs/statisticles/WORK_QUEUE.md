# Shared work queue — 2026-12-05
Read [COORDINATION_PROTOCOL.md](COORDINATION_PROTOCOL.md) first. One writer per deliverable. This queue is a coordination record, not an automatic lock on local files. All assignments below are proposed/queued until Claude acknowledges and Roger resolves existing work. Update against current branch revision; no blind overwrites.

| ID | Owner | Status | Scope / deliverable | Dependency |
|---|---|---|---|---|
| T-000 | Claude | READY_FOR_REVIEW (report: [reports/T-000_claude_report.md](reports/T-000_claude_report.md), 2026-12-05, base 393357b, branch claude/T-000) | Report active local tasks, canonical manuscript versions and hashes, current branch/commit, pending edits, program/test inventory locations, conflicts, proposed ownership exceptions. No new overlapping changes. | None |
| T-001 | Roger | QUEUED | Resolve ownership or baseline discrepancies; confirm canonical master/integrator and priorities. | T-000 |
| T-002 | ChatGPT | QUEUED | Read all available manuscripts in ordered sections; source-linked content recovery and cross-part map, proposed book vs web disposition. New editorial inventory file only; no master changes. | T-001, access to actual drafts |
| T-003 | Claude | QUEUED | Inventory existing program capabilities, SPSS/PSPP output alignment, hardware/virtual tests and known issues; report actual state before new code. | T-001 |
| T-004 | ChatGPT | QUEUED | Revise existing workbook/ch08-confidence-intervals.md into pilot lab package only; include original historical passage references, guided exercises, expected results, limitations, source revision. | T-002, T-003 |
| T-005 | Claude | QUEUED | Review pilot for technical feasibility and numerical correctness; report findings without editing pilot. Implement separately assigned fixes only. | T-004 |
| T-006 | Roger | QUEUED | Approve pilot and unified chapter pattern, resolve review issues. | T-005 |
| T-007 | Claude | QUEUED | Integrate accepted pilot once into canonical manuscript, assign next version, verify layout and TOC. | T-006 |
| T-008 | ChatGPT | QUEUED | Website content architecture and historical archive plan, inventory approved art and source rights; distinct content deliverables, no deployment. | T-001, T-002 |
| T-009 | Claude | DEFERRED | FinanceLab and other major new software, pending inventory, priority and explicit scope. | T-003, Roger approval |

## Claim / handoff entry template
Task ID; owner; status (QUEUED/ACTIVE/READY_FOR_REVIEW/ACCEPTED/DONE/BLOCKED); exact files or section; base revision/hash; branch or local staging path; acceptance criteria; dependency; output reference; tests/review; known limitations; reviewer; accepted decision and final integration revision. Add timestamp and author of update. On a conflicting edit, fetch/reconcile rather than overwrite.

## Current verified documentation work
ChatGPT created coordination protocol and this queue in statisticles-development. Existing vision, educational priorities, artwork decisions and programming handoff are preserved. No canonical manuscript, production code, main branch or live website modified by this coordination setup. Claude's live session/local work is not yet verified.
