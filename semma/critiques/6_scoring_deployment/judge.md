# Blind judgement: SEMMA · 6. Scoring and Deployment, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 09:17 UTC · cost $0.14 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 8 | 8 | 9 | 7 |
| B (first version (round 1)) | 6 | 5 | 5 | 5 | 7 |

## Key differences

- A deploys the morning-only model, whose inputs are all known by 9 am. B's champion may use 3 pm readings, and B never addresses when its inputs become available.
- A prints the scoring script and adds integrity checks: fingerprints of the model and preparation code, plus a scikit-learn version check. B doesn't show the script and saves little metadata.
- A checks the reloaded model on all 25,974 test rows and matches script output to the notebook on date and station. B checks only 2,000 rows and matches by row position.
- A compares the model with persistence (hits, false alarms, misses, and the test cutoff table), which is the project's goal. B makes no comparison with persistence.
- A tests odd inputs: an unseen station, missing values and a missing previous day. It also shows how much a missing previous day changes the scores.
- A gives a monitoring and refit plan with a threshold it derives from the year-to-year AUC changes. B has no plan for upkeep.
- B is shorter and easier to scan. A is dense in places and has small slips: the script's usage line shows a 0.33 cutoff against a 0.32 default, and it says 'rounded up' where 0.02 is a minimum floor.

## Rationale

Version A fully delivers both required outputs. It saves the model with reproducibility checks, prints the scoring script and tests it on normal and unusual inputs. It also ties deployment to the goal by showing that the deployed model beats persistence on the test period and by setting a monitoring and refit rule. B covers the basics only. It doesn't show the script, its checks are weaker, it may use inputs that are not available at forecast time, and it never compares the model with persistence. A's length and minor slips cost some clarity, but they don't outweigh these gaps in B.
