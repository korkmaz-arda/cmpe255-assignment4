# Blind judgement: CRISP-DM · 4. Modeling, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 06:25 UTC · cost $0.26 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = first version (round 1)**, **B = final version (r4_input.md)** (revealed only after judging).

**Preferred:** B (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (first version (round 1)) | 6 | 6 | 6 | 6 | 8 |
| B (final version (r4_input.md)) | 9 | 8 | 9 | 9 | 6 |

## Key differences

- A has no model description (MO3). B describes the model through permutation importance, the lead-time effect curve and logistic odds ratios.
- A uses internal early stopping with a random hold-out, a leakage risk from duplicate blocks that it never checks. B sets the number of trees through the validation periods and explains why.
- B fixes its selection and calibration rules before the grid runs, and uses a week-block bootstrap to show which AUC gaps are bigger than chance. A ranks models by point estimates only.
- B tests the fold-leakage explanation for calibration with block-grouped and time-ordered scaling. A only asserts it.
- B finds and diagnoses a weakness that matters to the business, under-prediction of long-lead bookings, and rules out drift as the cause. A has no comparable insight.
- A is much shorter and easier for a non-specialist to read. B is thorough but long and dense with tables.

## Rationale

B covers every required output, including the model description that A lacks. It also avoids A's early-stopping leakage risk and tests its claims with block-bootstrap uncertainty and calibration options grouped by block. B's findings are tied to overbooking needs through the long-lead under-prediction and the count of cancellations missed per 300 bookings. A is cleaner and more concise, but its evidence is thinner and it leaves some reasoning untested. B's length costs it on clarity but does not outweigh its gains in substance.
