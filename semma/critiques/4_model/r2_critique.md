# Critique: SEMMA · 4. Model, round 2

Critic: `claude-opus-5-5` · 2026-11-26 06:45 UTC · cost $0.27 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **7**/10 | **7**/10 | **8**/10 | **0** |

> This revision is much stronger. Eight of the ten round-1 issues are really fixed: the leaves axis is bracketed, the network was refitted with extra seeds, the drop test now also runs on logistic regression, an always-dry baseline was added, and the rules read in plain ranges. Two problems remain. The imputation overclaim is still there. The new morning model shows that the afternoon champion's +0.24 lead over persistence partly comes from readings inside the window being predicted, but the champion's headline result doesn't reflect this. The smaller remaining issues are a vacuous boosting seed check, a 0.901/0.902 rounding mismatch, rules dropped from the table without saying so, and an undefined term.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| ML1 | Done | 4.1: always-dry, persistence and climatology baselines on the validation year, with AUC, Gini, KS, Brier and misclassification. |
| ML2 | Done | 4.2: logistic regression tuned over C, training vs validation AUC, top-10 odds ratios with interpretation. |
| ML3 | Done | 4.3: depth grid 4 to unlimited, depth-3 rule set printed, plain-language rules table. The table silently drops 3 of 8 leaves. |
| ML4 | Done | 4.4: four MLP configurations; early stopping off for a stated leakage reason; epochs tuned on validation. |
| ML5 | Done | 4.5: HistGradientBoosting over a leaves × trees grid with 127 leaves added. Learning rate fixed at 0.05. |
| ML6 | Done | 4.6: best per family on validation, seed reruns, week-block bootstrap gaps, and the statement 'All of these choices used the validation year only.' The test set is untouched. |

## Score justifications

- **Methodology coverage (9):** Every required model and output is present and developed. The rules table is slightly incomplete, and the boosting learning rate is not tuned.
- **Technical soundness (8):** The design is sound: per-model pipelines, train-only climatology, validation-only tuning, week-block bootstrap. Slips: the headline AUC is rounded inconsistently with the output, and the boosting seed check is vacuous for a deterministic model. Neither changes the champion.
- **Evidence & reasoning (7):** Most round-1 overclaims are gone, but 'imputing and flagging them helps' still goes beyond the drop test. The 'rain already under way' explanation and the depth-15 pick rest on assertion or on 0.0001 differences.
- **Goal alignment & insight (7):** Strong ties to the goal, and the morning model is a genuinely non-obvious finding. But the part doesn't carry it through: the +0.24 lead over persistence is still the headline, even though persistence uses only pre-window information. The champion's yes/no error against persistence's 22.8% is still not stated here.
- **Clarity & accessibility (8):** Plain, well-ordered and glossed throughout. 'Nowcasting' and 'WindGustSpeed_filled' are unexplained. The rules table drops leaves without saying so, and the reference to 1.1 assumes the reader saw it.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | evidence | major | "So they carry real signal where they are recorded, and imputing and flagging them helps the models that need complete inputs." | Carried over from R1-3. The drop test compares 'with the inputs (imputed + flagged)' against 'without the inputs'. It shows the inputs carry signal. It does not show that imputation or the flags add anything over, say, imputation without flags. | End the sentence after 'where they are recorded'. If you want the imputation claim, add a logistic run with imputation but no missing flags and report that gap with its bootstrap interval. |
| R2-2 | alignment | major | "Against both baselines: about +0.24, an enormous gap." together with "Some of that is genuine ... and some is rain already under way inside the target window (1.1)." | Persistence uses only information known by 9 am. The champion uses 3 pm readings, which fall inside the window it predicts. So the +0.24 headline isn't a like-for-like comparison, and the part's own morning model shows the clean forecast lead is about +0.18 (0.844 vs 0.66). The part also never says which model is the deployable forecaster. | In 4.6, report both comparisons side by side: afternoon champion vs persistence (+0.24) and morning model vs persistence (about +0.18, with a block-bootstrap interval). State which one answers the project goal, and carry both into step 5. |
| R2-3 | evidence | minor | "Some of that is genuine (the day developing) and some is rain already under way inside the target window (1.1)." | How the 0.06 AUC is split between the two causes is asserted without a test. | Label it a hypothesis, or test it. For example, compare the afternoon-vs-morning AUC gap on days where Humidity3pm or Cloud3pm jumps sharply against days where they don't, or say the split can't be measured with daily totals. |
| R2-4 | soundness | minor | "Champion: gradient boosting, 63 leaves, 600 trees (validation AUC 0.902)." vs output "champion 0.901" | The code prints 0.901 but the text says 0.902 twice: in the heading and in the morning-model paragraph. | Quote 0.9015 to four decimals everywhere, or print the headline value from `results[CHAMPION]` so text and output agree. |
| R2-5 | soundness | minor | "Boosting averages 0.9015, with almost no variation" (output: "range 0.9015-0.9015") | HistGradientBoostingClassifier with early_stopping=False and no subsampling is deterministic, so random_state has no effect. The identical results show nothing about stability. Meanwhile the network's original 0.8997 sits above its rerun range (0.8984–0.8995), a small winner's-curse effect that goes unmentioned. | Say boosting is deterministic in this setup, so only the network needed seed reruns. Note that the network's selected run was a lucky draw, and compare on its seed mean, as the code already does. |
| R2-6 | evidence | minor | "The 200-day minimum stops the tree growing further, so depth 15 is the tree's best." | Depths 12, 15 and unlimited differ by 0.0001–0.0002 AUC, which is noise, so choosing depth 15 is arbitrary. The claim that min_samples_leaf limits growth is asserted without showing the tree's actual depth or leaf count. min_samples_leaf itself was never tuned. | Pick the shallowest depth on the plateau (10 or 12) for simplicity and say so. Print the fitted tree's actual depth and leaf count to support the 200-day claim, or briefly tune min_samples_leaf. |
| R2-7 | clarity | minor | Plain-language rules table under "Readable rules from a depth-3 tree (AUC 0.795)" | The table shows 5 of the 8 leaves. The 21%, 39% and 53% rules are dropped without notice, so readers may think the table covers all days. | Include all 8 rows, or add a line such as 'three middle-risk rules omitted; full list above'. |
| R2-8 | clarity | minor | "How much of this is \"nowcasting\"?" and "WindGustSpeed_filled ×0.73" | 'Nowcasting' is introduced without a definition. 'WindGustSpeed_filled' is unclear: it could be the imputed value or a flag. The reference to (1.1) assumes readers remember how the target window is defined. | Define nowcasting in a clause ('predicting weather that has already started'). Rename or gloss the _filled term. Restate in one clause that RainTomorrow is the rain from 9 am today to 9 am tomorrow. |
| R2-9 | alignment | minor | "Against both baselines: about +0.24, an enormous gap." | Partly carried over from R1-9. Section 4.1 now shows persistence is worse than always-dry at the 0.5 cutoff, but 4.6 never gives the champion's 13.0% yes/no error against 22.8% (persistence) and 21.2% (always dry). For Medium readers that is the clearest comparison. | Add one sentence in 4.6: at the 0.5 cutoff the champion gets 13.0% of validation days wrong, against 22.8% for persistence and 21.2% for always-dry. |
| R2-10 | soundness | minor | "So the grid brackets the best setting on leaves and the gains from trees have flattened." | The champion sits at the top of the trees grid (600), and the learning rate is fixed at 0.05. Tree count and learning rate trade off against each other, so 'flattened' only holds at this rate. 63/300 is within 0.0002 AUC of 63/600 at half the fit time. | Say the bracketing holds for leaves at learning rate 0.05. Either try one other rate (e.g. 0.1 with 300 trees), or note that 63/300 is effectively tied and cheaper. |

## Top revisions

1. Report the morning model vs persistence (with a block-bootstrap interval) beside the afternoon champion vs persistence, and state which model answers the forecasting goal.
2. Cut 'imputing and flagging them helps' or support it with an imputation-without-flags comparison.
3. State in 4.6 that the champion gets 13.0% of days wrong at 0.5, against 22.8% for persistence and 21.2% for always-dry.
4. Make the headline AUC match the output (0.9015), and say that boosting is deterministic here, so its seed check is uninformative.
5. Show all 8 rules in the plain table (or flag the omission), define 'nowcasting', and pick the shallowest depth on the tree plateau.
