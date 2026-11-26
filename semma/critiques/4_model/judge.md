# Blind judgement: SEMMA · 4. Model, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 09:17 UTC · cost $0.22 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 9 | 9 | 9 | 7 |
| B (first version (round 1)) | 8 | 5 | 6 | 6 | 7 |

## Key differences

- A builds a 9 am-only model, because the 3 pm and end-of-day readings fall inside the window being predicted, and compares it fairly with persistence; B ignores this, so its gain over persistence is overstated.
- A applies one documented rule (simplest setting within 0.002 AUC of the best, justified by the resampled ranges) to every family; B just takes the top validation score.
- A checks training against validation AUC, re-runs the network with more seeds, and warns that validation scores are optimistic; B claims 'no over-fitting' and 'over-fitting with more epochs' without evidence.
- B's fit-time claim (3 s vs 13 s) does not match its own tables (network 9.8 s, boosting 4.0 s).
- A prints the tree rules as clean ranges with a summary table; B's rules contain repeated conditions.
- A's test of dropping inputs gives uncertainty ranges and covers logistic regression too; B reports a single number for boosting only.

## Rationale

A covers all six tasks, handles the timing problem that makes B's headline comparison with persistence too favourable, and uses one justified rule for choosing settings, with seed checks and an honest warning about optimism. B is readable but has a consequential soundness gap (no morning-only model), several unsupported claims, and a timing number that contradicts its own tables. A is somewhat denser but still clear.
