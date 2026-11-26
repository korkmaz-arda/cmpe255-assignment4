# Critique: SEMMA · 4. Model, round 1

Critic: `claude-opus-5-5` · 2026-11-26 06:26 UTC · cost $0.18 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **6**/10 | **6**/10 | **7**/10 | **7**/10 | **0** |

> This is a strong, honest Model phase. All six checklist items are covered. Every model is fitted on the training years and tuned on the validation year. Imputation sits inside each pipeline, climatology is built from training data only, and the week-block bootstrap is a thoughtful touch. The weaknesses are in the details. Several written claims don't match the outputs (the timing figures, "the grid brackets the optimum"). The structural-missing conclusion doesn't follow from its experiment. The champion is chosen over a network that ties it, on a single random seed. The part also never shows the most goal-relevant fact: persistence at its own cutoff makes more errors than simply always predicting "dry".

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| ML1 | Done | 4.1 scores persistence and a climatology baseline on validation with AUC, Gini, KS, Brier and misclassification. Climatology rates come from the training years only. |
| ML2 | Done | 4.2 fits logistic regression at three C values in a pipeline with imputation, and reports odds ratios for the top 10 weather inputs. |
| ML3 | Done | 4.3 tunes trees of depth 4–10 and prints readable IF–THEN rules from a depth-3 tree, with leaf rates and sizes. The depth grid stops while AUC is still rising (see R1-4). |
| ML4 | Done | 4.4 fits an MLP with four size/epoch settings. Early stopping is turned off for a stated leakage reason. |
| ML5 | Done | 4.5 fits HistGradientBoosting with a 5-point grid over leaves and trees, with native handling of the station category. |
| ML6 | Done | 4.6 picks the best model per family and the champion by validation AUC. The test period is kept untouched, and a block bootstrap shows the uncertainty in the champion's lead. |

## Score justifications

- **Methodology coverage (9):** Every required model and output is present and developed. The tree grid is the only thin part.
- **Technical soundness (6):** The leakage-aware design is sound: per-model pipelines, train-only climatology, no random early-stopping split. But the boosting conclusion misreads its own grid, the timing figures don't match the output, and the missing-data check tests a model that doesn't impute or flag. Champion selection between near-tied models rests on a single seed.
- **Evidence & reasoning (6):** Many claims are asserted or over-read: 'isn't over-fitting', 'starts to over-fit' from a 0.001 drop, 'physically sensible' while skipping Temp9am's positive odds ratio, and an AUC gap of 0.006 quoted without an interval.
- **Goal alignment & insight (7):** The part ties back to the goal of beating persistence and makes the rules readable. It misses the most telling comparison at a yes/no cutoff: persistence's error rate against the always-dry rate and against the champion's 13%.
- **Clarity & accessibility (7):** Plain prose, metrics defined, short takeaways after each table. But 'odds ratio', 'C' and 'leaves' are not explained, the rules repeat conditions, and there are forward/backward references (3.1, 3.5) a Medium reader can't see.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | "Doubling the number of trees from 300 to 600 doesn't, so the grid brackets the optimum." | At 31 leaves, going from 300 to 600 trees does help (AUC 0.9000 → 0.9009, misclassification 0.1325 → 0.1314). Also, 63 leaves is the edge of the grid and learning rate is fixed at 0.05, so the optimum is not bracketed on the leaves axis. | Say that more trees help at 31 leaves but not at 63. Add a larger leaves value (e.g. 127) or a second learning rate before claiming the grid brackets the optimum. |
| R1-2 | soundness | major | "boosting wins on speed (3 s against 13 s)" | The output shows 4.05 s for the champion boosting model and 9.78 s for the (64, 32) network. Neither number in the text matches. | Quote the figures from the table (about 4 s vs 10 s), or print them from `results` in the code so they can't drift. |
| R1-3 | soundness | major | "Dropping Sunshine, Evaporation and Cloud everywhere lowers the AUC from 0.902 to 0.896. So imputing and flagging them is worth keeping" | The boosting pipeline passes raw values through with NaN and handles gaps natively. It neither imputes nor flags. The experiment shows these inputs carry signal, not that imputation and flags are worth keeping. The 0.006 gap also has no uncertainty interval. | Restate the conclusion as 'these inputs are worth keeping where recorded'. To test imputation and flagging, run the drop check on the logistic or network pipeline. Add a block-bootstrap interval for the gap. |
| R1-4 | soundness | minor | "for depth in [4, 6, 8, 10]" | AUC is still rising at depth 10, so the tuned tree is a grid-edge choice and probably understates the family. SAS EM would prune on validation instead. | Extend the grid (12, 15, unlimited) or tune min_samples_leaf / ccp_alpha on validation, and report where AUC peaks. |
| R1-5 | evidence | major | "Against the network: +0.003 (−0.000 to 0.006). They are practically tied" | The network and boosting results come from a single random seed each. MLP AUC can vary across seeds by roughly the size of this gap, so even 'practically tied' rests on one draw. | Refit the top network and boosting configurations with 3–5 seeds and report the mean and spread of validation AUC before naming the champion. |
| R1-6 | evidence | major | "More epochs (50) don't help (0.896), which suggests longer training starts to over-fit." | The claim rests on one architecture and a 0.0013 drop. That is well within what the bootstrap shows as noise, so it is no evidence of over-fitting. | Say that 50 epochs gave no gain. Either drop the over-fitting claim or support it with a training-vs-validation curve. |
| R1-7 | evidence | minor | "All three regularisation strengths give the same validation AUC, 0.876–0.877, so the model isn't over-fitting at any of them." | Stable AUC across C shows that regularisation barely matters with this much data. It does not show the absence of over-fitting, which would need a training-vs-validation comparison. | Report the training AUC next to the validation AUC, or reword to 'regularisation makes little difference here'. |
| R1-8 | evidence | minor | "The odds ratios tell a physically sensible story" (table shows Temp9am 1.46) | The third-strongest input, Temp9am (warmer mornings raise the odds of rain), is left out of the story. It is probably a collinearity effect with the other temperature inputs. Skipping it overstates how 'sensible' the coefficients are. | Mention Temp9am and explain it as a conditional effect given the other temperatures, or warn that individual coefficients among correlated inputs shouldn't be read causally. |
| R1-9 | alignment | major | "it misclassifies 22.8% of validation days" | The goal is to beat persistence. The part never notes that 22.8% is worse than always predicting 'dry' (about 22%, the base rate) or states the champion's 13.2% error at the same cutoff. That plain-language comparison is the clearest 'so what' for Medium readers. | Add an 'always dry' row to the baseline table. In 4.6, state that the champion cuts yes/no errors from 22.8% to 13.2% against persistence, and note that persistence alone is no better than ignoring the weather. |
| R1-10 | clarity | minor | "IF Humidity3pm <= 71.5 AND Humidity3pm <= 56.2 AND WindGustSpeed <= 53.0" | Repeated conditions on the same input make the rules harder to read. Rainfall_log thresholds are not on a readable scale. Odds ratio, C, leaves and epochs are not explained, and the references to 3.1 and 3.5 leave readers without context. | Merge conditions on the same variable into ranges (e.g. 'Humidity3pm ≤ 56.2'). Print rainfall in mm. Add one-line definitions of odds ratio and each hyperparameter. Restate the referenced earlier findings in a clause. |

## Top revisions

1. Fix the claims that contradict the outputs: the timing figures (about 4 s vs 10 s, not 3 s vs 13 s) and 'the grid brackets the optimum' (more trees help at 31 leaves, and leaves is at the grid edge).
2. Restate or redo the structural-missing check. Boosting doesn't impute or flag, so test imputation and flags on the logistic or network pipeline and add a bootstrap interval.
3. Refit the near-tied network and boosting models over several seeds before naming the champion.
4. Add an 'always dry' baseline and state the champion's yes/no error rate (13.2%) against persistence (22.8%), the clearest evidence for the project goal.
5. Remove over-fitting claims that rest on small differences, mention Temp9am in the odds-ratio story, and extend the tree depth grid.
