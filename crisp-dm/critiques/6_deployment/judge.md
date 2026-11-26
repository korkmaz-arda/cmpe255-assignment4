# Blind judgement: CRISP-DM · 6. Deployment, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 06:26 UTC · cost $0.15 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = first version (round 1)**, **B = final version (r4_input.md)** (revealed only after judging).

**Preferred:** B (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (first version (round 1)) | 6 | 4 | 5 | 6 | 8 |
| B (final version (r4_input.md)) | 9 | 8 | 9 | 9 | 7 |

## Key differences

- A's calibration alarm is a gap above 5 points, but its dry run shows gaps of only 0.3–4.5 points, and the text still says the alarm 'would fire'. B's alarm flags match its tables.
- A groups monitoring by booking month even though outcomes are known only at arrival. B groups by arrival month and adds an early-warning indicator.
- B checks that saved models reload with identical predictions and that the app's overbooking levels match 5.1. A checks only the data preparation and a single night.
- B justifies every alarm threshold and states its own weaknesses (model chosen after seeing test results, false early alarm). A's thresholds are mostly asserted.
- A's final presentation is just a link and its screenshot is a placeholder. B gives an outline and an actual screenshot.
- B adds an owner for each step, a rollback rule, a reminder A/B test and monitoring for both models.

## Rationale

B is more complete and correct, and better argued. A's dry run contradicts its own alarm rule, and A leaves two outputs thin (a link-only presentation and a placeholder screenshot). B's longer content is substantive and its numbers are consistent, though it is denser and harder for a general reader. A reads more easily but is weaker everywhere else.
