# FishLab beta ver02 (5 December 2026)

*Roger D. Metcalf, DDS, JD, DFSc, 2026. Written with AI assistance: the questions, the direction and the decisions are the author's; the reading of the sources, the drafting and the checking were done with Claude Opus 5.5 and Claude Fable 5.2 (Anthropic) in December 2026. The fault was found by an automatic review by Codex (OpenAI).*

FishLab is still a candidate. This version replaces beta ver01 in `candidates/`.

## Why

The automatic review of pull request #71 found a wrong claim. Help page 4 said that the average of the rule's guesses lands close to the true number of fish. That holds for the nets the game starts with: with nets of 40 and 40 fish and a pond of 300, the rule's exact average is 299.5. It does not hold for small nets. With nets of 10 and 10 fish, the rule's largest possible guess is (11 × 11) − 1 = 120 fish, so in a pond of 300 fish its exact average is 101.6. A student who chose small nets would have seen a chart that contradicted the help page.

Help page 3 had the same weakness: it said that M × C / R "runs high," which is true for nets of 40 and 40 and not for small nets.

## What changed

Built by `verify/round51/make_fishlab_ver02.py`, 8 exact replacements:

1. The label: `beta ver02` in the header, the verify script's name, and the welcome page.
2. The header's "what changed" block.
3. Help page 3 now says "With nets of 40 and 40 it lands closer to the truth, on average, than M × C / R, which runs high." The rest of the page moved one line down.
4. Help page 4 now says for which nets the average lands close to the truth, and adds: "Small nets catch few tagged fish, or none. Then the rule cannot guess high enough, and its average runs low: nets of 10 and 10 fish never give a guess above 120 fish."
5. The page of many ponds: when the rule's exact average is below 95% of the pond, its last line reads "These nets are small for this pond, so the rule runs low." Otherwise the line is the legend, as before.

No arithmetic changed, and no menu item moved.

## Checks

- **The gate**, with beta ver01 as the original: PASS.
- **`verify/verify_FishLab_beta_ver02.py`**: 47 checks, 0 failed. It is beta ver01's script with one new check, A11:
  - the largest guess with nets of 10 and 10 is 120, and the exact average for a pond of 300 is 101.6;
  - the page of many ponds shows the warning exactly when the exact average is below 95% of the pond, for seven ponds and nets;
  - beta ver02 is beta ver01 with the build's 8 replacements and nothing else.
- **The monkey test**: 1,000 runs, 1,000 OK.
- **The Virtual Calculator**: Checked, and that file collected before anything ran. Then the changed pages were toured (`verify/round51/vc_record.txt`): 500 ponds of 300 fish with nets of 10 and 10 gave an average guess of 102.5, beside the exact 101.6, with the warning line.

## Device checklist

1. Help pages 3 and 4: every line inside the frame.
2. Settings: nets of 10 and 10. Then Many: the bars stand left of the red line, and the last line is the warning.
3. Settings: nets of 40 and 40. Then Many: the last line is the legend.

## Unresolved

- Not run on a G1 or a G2.
