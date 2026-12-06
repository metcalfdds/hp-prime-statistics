# Classic 12C — Roger-approved UI concept

Roger enthusiastically approved the generated visual mockup and explicitly requested that its layout be suggested to Claude (December 6, 2026).

## Proposed interaction

Make **Classic 12C** the first entry in the Beyond the 12C financial-function menu. It is a TVM solver inspired by the original HP-12C's five financial registers rather than a literal emulator.

The approved concept depicts a blue header, a left-hand function menu, a right-hand register display, a highlighted unknown, a green solved-result panel, and six bottom softkeys:

    N | I% | PV | PMT | FV | SOLVE

The actual Prime display is much smaller than the conceptual rendering. Preserve the hierarchy and workflow, adapting the layout for readable native screen dimensions. A full-screen menu followed by a solver screen, or a compact collapsible menu, may be more practical than a permanent sidebar. Let Roger review an actual simulator screenshot before treating the visual design as final.

## Screen wireframe

```
Beyond the 12C        Classic 12C
----------------------------------
 N          360          periods
 I/YR       5.25         % annual
 PV         -250000.00
 PMT        ?            UNKNOWN
 FV         0.00
 P/YR       12          END mode
----------------------------------
 Solved PMT: +1,380.51
----------------------------------
 N    I%    PV    PMT    FV   SOLVE
```

The image's displayed result (1380.87) is a conceptual mockup error, not a numerical specification. For PV=-250000, FV=0, N=360, annual nominal rate 5.25%, monthly payments and END mode, the correct payment is approximately +1380.51. Independently verify before publishing screenshots.

Each financial softkey should permit entry/editing of the corresponding value or designation as the unknown; SOLVE computes the selected missing value. Keep all other entered values visible and preserve their signs. Distinguish zero from missing. Highlight the target and result. Consider a direct register-tap workflow if convenient. Provide clear/reset and settings through menu or other available controls. Exact interaction details are proposed for Claude's feasibility review.

## Convention and numerical verification

Clearly distinguish classic 12C periodic i from nominal annual I/YR. If annual input is offered, show payment frequency and rate conversion; don't silently change units. Specify compounding convention, BEGIN/END mode, cash-flow sign convention, and number of periods. Handle zero interest, invalid input, undefined or nonunique rate roots and solver failures explicitly. Compare against existing FinanceLab and Prime Finance functions and verified 12C examples; reuse working routines rather than duplicate them.

## Main menu concept

1. Classic 12C
2. TVM Timeline
3. Loans & Amortization
4. NPV / IRR
5. Bonds
6. Risk & Simulation

This is the initial visible menu from the approved image, not a limitation on the broader business curriculum.

## Artwork status

The approved generated image is named beyond_the_12c_finance_calculator.png in ChatGPT's session. It is a conceptual illustration, not a genuine HP Prime screenshot. The image binary has not been transferred by this text commit. This document records its visual hierarchy and labels, so implementation can proceed without guessing about the intended workflow.

Claude: please assess native display feasibility, existing FinanceLab reuse, and PPL implementation, then produce a verified simulator mockup. ChatGPT retains writing and educational examples. No public release or canonical changes authorized by this note.
