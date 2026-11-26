# Blind judgement: SEMMA · 5. Assess, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 09:23 UTC · cost $0.22 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = first version (round 1)**, **B = final version (r4_input.md)** (revealed only after judging).

**Preferred:** B (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (first version (round 1)) | 8 | 5 | 5 | 6 | 7 |
| B (final version (r4_input.md)) | 9 | 8 | 9 | 9 | 7 |

## Key differences

- B finds that the full model uses inputs from inside the target window, so it assesses a deployable morning model and reports the cost (0.056 AUC). A never asks whether its inputs are known at forecast time.
- A claims the champion beats persistence 'at both cutoffs on both counts', but its own table shows 25% false alarms at cutoff 0.16 against 16% for persistence. B's matching claim (63.6% caught, 15.7% false alarms against 44.3% and 16.1%) checks out.
- B gives each model its own KS cutoff and states the implied 3.7:1 cost ratio. A scores all models at the champion's cutoff.
- B adds station AUC uncertainty ranges, a test of whether boosting beats the network, AUC by year, cutoff drift, and a check that station biases persist. A has none of these.
- B admits that its default cutoff rule was chosen after seeing test data. That is honest, but it is a minor methodological flaw.
- B defines AUC, Gini, KS, lift and the other measures for non-specialists. A is shorter but leaves them unexplained.

## Rationale

B is more rigorous and more honest. It catches an input-timing problem that A misses, tests its uncertainty properly, and its claims match its outputs. A's headline claim about cutoffs contradicts its own table, and it compares models at a cutoff set for the champion only. B's admitted test-period look and its length are smaller costs.
