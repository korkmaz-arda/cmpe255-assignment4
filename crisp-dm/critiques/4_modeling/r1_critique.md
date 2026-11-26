# Critique: CRISP-DM · 4. Modeling, round 1

Critic: `claude-opus-5-5` · 2026-11-26 04:16 UTC · cost $0.19 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **6**/10 | **6**/10 | **7**/10 | **7**/10 | **0** |

> This is a strong Modeling phase. It uses rolling-origin validation with two periods and reasons well about why one period isn't enough. It also records a real loop-back to Phase 3: the arrival-week input memorised a single year, and the notebook shows this by dropping one input at a time. The main weaknesses are these. One table claim is false, since the chosen model does not have the best Brier score. The reason given for scaling failing is a guess that was never tested. No uncertainty is shown when comparing models. The final model is never described, and it is never assessed in terms the overbooking decision can use.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| MO1 | Done | The 4.1 table gives four techniques, a reason for each and its main assumption, plus the shared assumption A1 and the early-stopping setup. |
| MO2 | Done | 4.2 sets out the two-period rolling-origin design, the selection rule, the grid and how the test set is kept back. The fold sizes and cancellation rates are printed. |
| MO3 | Weak | The grid code makes the parameter settings explicit, and the models are fitted and scored. But no model description is given: we don't see how many trees early stopping actually kept, which inputs drive the predictions, or any logistic coefficients. |
| MO4 | Done | The ranking tables, the calibration check, the input-dropping diagnosis, the loop-back and the final 'Model assessment and revised settings' table are all present. One gap: the chosen model's full calibration table and its mean prediction are not shown. |

## Score justifications

- **Methodology coverage (8):** All four tasks are present and named in CRISP-DM terms, and the loop-back is recorded. Model descriptions are the one thin output.
- **Technical soundness (6):** The temporal design is sound, and the arrival-week diagnosis is correct. However, the claim about the best Brier score is wrong. Early stopping and scaling both use random splits, which conflicts with the temporal design and with the group blocks. A tie-break was available but ignored, and there is no check of the random seed.
- **Evidence & reasoning (6):** Dropping one input at a time and counting bookings by year is good evidence. But the explanation for scaling failing is asserted without a test. '2016's autumn was different' is not shown. Model gaps are compared without any uncertainty, and 0.0001 is taken at face value.
- **Goal alignment & insight (7):** The loop-back is a useful, non-obvious finding with a clear 'so what'. But selection ranks by AUC, while overbooking needs accurate total counts. The remaining gap between predicted and actual cancellation rates is never put in business terms.
- **Clarity & accessibility (7):** The structure is clear, and most steps end with a takeaway. AUC, Brier, Platt and isotonic scaling, log-odds and 'block' are not explained here. The calibration output is not rounded, and the chosen model's calibration table is not shown.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | "Highest average validation AUC (0.738 ...), and the best average Brier score" | In grid_2, the lowest mean Brier score (0.1651) belongs to lr=0.05 leaves=15 min_leaf=100, not to the chosen min_leaf=20 model (0.1655). The min_leaf=100 setting also has the higher AUC on Aug–Dec (0.7414 vs 0.7294). The mean AUCs differ by only 0.0001. | Correct the claim. Add a tie-break rule, for example: if mean AUC differs by less than a set margin, pick the better Brier score or the more stable model across periods. Then apply the rule, which here points to min_leaf=100, or argue why it shouldn't apply. |
| R1-2 | evidence | major | "A likely reason: the scaling is fitted by 5-fold cross-validation, and copies of the same block land in different folds." | This explanation is a guess that was never tested. Isotonic scaling's 32-point gap and Platt scaling's higher AUC are not explained. Raw scores were kept without trying a scaling method that respects time or groups. | Test the hypothesis. Calibrate on a time-ordered hold-out (the last months of the fit set), or use GroupKFold on a block ID. Report the results. If you still keep raw scores, say it rests on that evidence. |
| R1-3 | soundness | major | "The boosting model stops adding trees when an internal 10% hold-out stops improving" | scikit-learn's internal early-stopping hold-out is a random split. Rows from the same group block and the same period land on both sides, so stopping is tuned on data that is not truly unseen. The rest of the design is careful to avoid exactly this. | Choose max_iter using the fold design instead, or pass a time-ordered validation set. At minimum, record this as a limitation, and report how many trees were kept in each fold. |
| R1-4 | evidence | major | "The top two settings differ by 0.0001" / "the boosting model is 0.056 ahead" | Gaps between models are compared with no measure of uncertainty. The two periods themselves differ by up to 0.04 AUC for one setting, so small gaps such as boosting vs logistic (0.027) need a confidence interval. | Add bootstrap confidence intervals for the validation AUC, or a paired DeLong test, for the chosen model against logistic regression and the best baseline. State which gaps are real. |
| R1-5 | coverage | major | 4.3 Build model — no model description | CRISP-DM's 'model descriptions' output is missing. There is nothing about how the fitted model behaves: the number of trees, which inputs matter most, the direction of their effects, or the logistic coefficients kept as the reference. | Add a short description of the final model: trees kept, the top permutation importances on validation, and two or three plain-language effects (e.g. 'longer lead time raises risk until about X days'). Add logistic coefficients for comparison. |
| R1-6 | alignment | major | "Selection rule: the highest average AUC over the two periods. The Brier score and the calibration check (1.3) are used to catch problems, not to rank." | Overbooking and deposit decisions depend on accurate probabilities and on the total expected cancellations. AUC only measures ranking. The final model's mean prediction against the actual rate is never reported. The dropped-input run with min_leaf=100 still under-predicts, 23.3% against 25.2%. | Report the chosen model's mean predicted rate against the actual rate for each period. Express the gap in business terms, e.g. expected cancellations per 100 rooms per night. Justify ranking by AUC, or rank by a calibration-aware metric. |
| R1-7 | evidence | minor | "The model learned 2015's autumn, and 2016's autumn was different." | No evidence shows that the two autumns differ. The arrival-week diagnosis was also only run on the Aug–Dec period, although the Mar–Jul training data has the same gap in coverage. | Show the autumn cancellation rates for 2015 and 2016 under comparable lead-time filters. Repeat the input-dropping check on Mar–Jul, or explain why it isn't needed. |
| R1-8 | clarity | minor | "raw scores 0.729431 0.16315 8 / 10 9.467931" | The output is not rounded, so .round(3) did nothing to the object columns. The chosen model's calibration table is not shown, so readers can't see which 2 groups miss. | Format the numbers and display tables['raw scores'], with a one-line takeaway on which risk groups miss and in which direction. |
| R1-9 | clarity | minor | "Effects add up on the log-odds scale"; "Platt scaling"; "copies of the same block" | Jargon is used without being explained for Medium readers. | Add one short plain-language gloss for each of AUC, Brier score, log-odds, Platt and isotonic scaling, and 'block', or link to the place in 1.3 or 3.x where each is defined. |
| R1-10 | soundness | minor | warnings.filterwarnings("ignore", category=UserWarning) | All UserWarnings are hidden, which could mask real problems. The random_state of the boosting model and the early-stopping split can't be seen, so the 0.0001 ranking may not rerun the same way. | Silence only the specific warning you expect. Confirm that make_boosting sets random_state, and say so in the text. |

## Top revisions

1. Fix the false 'best average Brier score' claim. Add an explicit tie-break rule and apply it to the two top settings, which are 0.0001 apart.
2. Test the reason given for scaling failing by calibrating on a time-ordered or group-aware split, and use a time-ordered set for early stopping, or record it as a limitation.
3. Add bootstrap or DeLong confidence intervals to the validation AUC comparisons.
4. Write the model description: trees kept, the main drivers and their direction, and logistic coefficients for the reference model.
5. Report the final model's mean predicted rate against the actual rate and its calibration table, and put the gap in overbooking terms.
