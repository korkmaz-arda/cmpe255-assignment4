# Critique: SEMMA · 6. Scoring and Deployment, round 1

Critic: `claude-opus-5-5` · 2026-11-26 06:26 UTC · cost $0.11 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **7**/10 | **6**/10 | **6**/10 | **6**/10 | **7**/10 | **0** |

> Phase 6 meets the two Score / Score Code Export goals in outline. The fitted pipeline is saved with metadata and checked on reload, and an external script scores a small raw-format example that matches the notebook. The weak spots are these. The scoring script is downloaded rather than shown or version-pinned. The choice of which model to deploy and the cutoff carried over to it are not argued. One reading of the example table is wrong ("the last day has no known outcome"). And the example never connects back to the goal of beating persistence.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| SC1 | Done | 6.1 saves `scoring/rain_model.joblib` and `model_meta.json` (cutoff, cutoff rule, sklearn version, test AUC) and asserts that reloaded predictions are identical. However, feature engineering lives outside the pickle in `semma_prep.add_features`, and its version is not recorded. |
| SC2 | Weak | 6.2 runs `score_rain.py` on 12 raw station-days and shows the output, checked against the notebook. The script itself is fetched from REPO_RAW and never shown. Its input requirements and its handling of missing columns, missing values and unseen stations are not described. |

## Score justifications

- **Methodology coverage (7):** Both outputs are present. The scoring script, which is the core of SC2, is not shown or specified in the notebook, and the input requirements are thin.
- **Technical soundness (6):** Saving, reloading and the parity check are correct. But the script is pulled from a remote URL without pinning. The model's retraining window and how the cutoff carries over to it are unclear. The row-order parity check is fragile.
- **Evidence & reasoning (6):** Most readings of the table are accurate. But one claim contradicts the table, the outputs are labelled 'rain probability' without any calibration evidence, and the decision about which model to deploy is not argued.
- **Goal alignment & insight (6):** The example is anecdotal and never compares against the persistence rule (RainToday), which is the project's benchmark. There is also no guidance on how a user should act on the warnings or when to retrain.
- **Clarity & accessibility (7):** Short and well ordered, with bullet takeaways. Terms like joblib, pipeline, KS and cutoff are not explained for Medium readers, and the Perth false-alarm date is missing.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | evidence | major | "The last day has no known outcome, which is exactly the situation the script is for." | The table contradicts this. On 2017-06-25 only Darwin has RainTomorrow NaN. Sydney, Perth and Melbourne have known outcomes (Melbourne: Yes). | Rewrite as: 'Darwin's last row (25 June) has no recorded outcome, which is the real use case: scoring a day whose tomorrow is unknown.' |
| R1-2 | coverage | major | `if not script.exists(): urllib.request.urlretrieve(f"{REPO_RAW}/semma/scoring/score_rain.py", script)` | The SC2 scoring script is never shown in the notebook. The grader cannot see what it does: which inputs it requires, how it handles missing values, unknown stations or missing columns, or where it reads the cutoff from. | Show the script (or its core ~20 lines) in a cell or with %load. Add a short input spec: required columns, accepted missing values, behaviour for an unseen Location. |
| R1-3 | soundness | major | `urllib.request.urlretrieve(f"{REPO_RAW}/semma/scoring/score_rain.py", script)` and `"inputs": "... see semma_prep.add_features"` | The deployed scorer depends on two remote, unpinned files (score_rain.py and semma_prep.py). If either changes, it silently diverges from the saved model. Also, the metadata records the sklearn version but not the numpy, pandas or Python versions, nor the code version. | Pin REPO_RAW to a commit hash or tag. Store that hash and a SHA-256 of semma_prep.py in model_meta.json, along with the Python, numpy, pandas and joblib versions. Alternatively, wrap add_features in a FunctionTransformer inside the pipeline so the pickle is self-contained. |
| R1-4 | evidence | major | "trained_on": "all station-days 2007-11 to 2015-12 with a known RainTomorrow", "cutoff_rule": "maximises KS on the 2015 validation year" | The deployed model appears to include the validation year, yet the cutoff was chosen on that same year, presumably with the earlier fit. Leaving out the 2016-17 test data from the final deployed fit is also not discussed. None of this is argued, and the alternatives (refit on all data; re-derive the cutoff) are not weighed. | State explicitly which fit is deployed and why. If it was refit on train+validation, explain why the KS cutoff still applies (or re-derive it with time-based CV). Say whether a final refit on all data through 2017 was considered. |
| R1-5 | evidence | minor | `rain_probability` column; "Melbourne gets 44% and 37%" | Scores are presented as probabilities, but no calibration check is cited. A cutoff of 0.16 (below the ~22% base rate) hints that scores may not be calibrated if class weighting was used. | Cite a calibration result from Assess (reliability curve or Brier score), or rename the column to 'rain_score' and say it ranks risk rather than giving a calibrated probability. |
| R1-6 | alignment | major | Example table and bullet list in 6.2 | The example never shows the persistence rule, so the reader can't see the deployed model doing better than 'rain tomorrow if it rained today'. There is also no note on how users should use the warnings or when to monitor and retrain. | Add a RainToday / persistence-warning column to the example output, plus one line on what the 0.16 cutoff trades off (more warnings, fewer misses). Add a short monitoring note, e.g. re-check AUC/KS each season and retrain yearly. |
| R1-7 | soundness | minor | `np.allclose(scored["rain_probability"], check_p, atol=1e-9)` | The parity check compares rows by position and assumes the script keeps the input order. The reload check uses only the first 2,000 test rows. | Merge on Date and Location before comparing, and check the reload on the full test set (it is cheap). |
| R1-8 | clarity | minor | "Two false alarms come from the low 0.16 cutoff: Sydney on 23 June (23%) and Perth (36%)." | The Perth date is missing. Jargon (joblib, pipeline, KS, cutoff) is not explained for Medium readers. | Write 'Perth on 23 June (36%)'. Add one-line glosses: the pipeline is the saved data-preparation steps plus the model; the cutoff is the score above which a warning is issued. |

## Top revisions

1. Show the scoring script, or its core, in the notebook, with an input spec covering required columns, missing values and unknown stations.
2. Pin the remote code to a commit and record code hashes and full library versions in model_meta.json, or move add_features inside the pipeline.
3. State and justify which fit is deployed and why the 2015 KS cutoff still applies to it.
4. Fix the wrong 'last day has no known outcome' claim: only Darwin's row is unknown.
5. Add a persistence-rule column to the example output and a short monitoring/retraining note, to tie deployment back to the goal.
