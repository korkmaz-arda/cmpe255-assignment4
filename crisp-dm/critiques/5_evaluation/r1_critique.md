# Critique: CRISP-DM · 5. Evaluation, round 1

Critic: `claude-opus-5-5` · 2026-11-26 04:15 UTC · cost $0.22 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **7**/10 | **9**/10 | **7**/10 | **0** |

> This is a strong, honest Evaluation. All three CRISP-DM tasks are present. The model is checked against every 1.3 criterion with week-block resampling, the calibration failure is reported plainly, and the decision (a supervised pilot) follows from the evidence. The main problems: the opening claims the test set is unseen, which contradicts 5.2; the scorecard leaves out the test-night coverage shortfall; the cost comparison uses only the flat-rate baseline, and the reason given for the saving is asserted rather than shown; and the pilot has no exit criteria.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| EV1 | Done | 5.1 assesses each 1.3 criterion on the test set (AUC, Brier, calibration, cost, explainability), with resampling, results per hotel and per lead-time band, an ablation and a scorecard. It then checks the business success criteria from 1.1 and states 'Approved model: boosting, with conditions'. |
| EV2 | Done | 5.2 has a review table covering the leakage audit, the split rule, seasonality, the added validation period (recorded as a loop-back), independence and test-set exposure, plus a paragraph on the quality of the result. |
| EV3 | Done | 5.3 lists options A–D with arguments for and against, then gives 'Decision: B' with three conditions. Criteria for ending the pilot are missing (raised as an issue). |

## Score justifications

- **Methodology coverage (9):** Every required output is present and named in CRISP-DM terms, and loop-backs are recorded. The decision lacks exit criteria for the pilot, so it is a little thinner than ideal.
- **Technical soundness (7):** The metrics, block resampling and newsvendor costing are appropriate, and the numbers match the outputs (for example 0.8 and 0.1 points over the limit, and the 6.6-point resort gap). However, the cost test omits the lead-time and logistic baselines, and no sensitivity check is run on the variance factor, which drives the cost result.
- **Evidence & reasoning (7):** Most claims are backed by outputs, and the limits are stated openly. There are three gaps: 'used for the first and only time' contradicts 5.2; the scorecard omits the coverage failure; and the reason given for the cost saving and the claim that the ablation gains are leakage are both asserted, not shown.
- **Goal alignment & insight (9):** Everything ties back to overbooking, deposits and reminders. Several findings are non-obvious and useful: the Non Refund label marks tour-operator blocks, lead-time risk flattens for ordinary bookings, and calibration errs on the cautious side. The 'so what' is explicit throughout.
- **Clarity & accessibility (7):** The prose is plain, and takeaways follow each output. However, long helper code (count_distribution, widen) interrupts the story for Medium readers, terms such as newsvendor rule and partial dependence are not explained here, and the ablation labels are cut off in the output.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | evidence | major | "The test bookings are used here for the first and only time." vs 5.2: "the test set was not strictly unseen" | The opening claim contradicts the admission of test-set exposure in 5.2, so it overstates how clean the test is. | Reword the opening, e.g. 'The test bookings are used here for the formal evaluation; see 5.2 for earlier exploratory exposure.' |
| R1-2 | evidence | major | Scorecard; "Test-night coverage (10%-90% range): {'model': '68%', 'flat rate': '74%'}" | The model's coverage on test nights falls below the 70% floor set in 1.2. This appears only as a caveat, not in the scorecard or the approval conditions. | Add a row to the scorecard for coverage of the nightly ranges (68% vs the 70% floor: fail), and list it as a condition alongside calibration. |
| R1-3 | soundness | major | prob_test = {"model": ..., "flat rate": ...}; "Criterion 3, cost: pass" | The cost is compared only with the flat rate. The lead-time-only baseline and logistic regression are left out, so the comparison may be weaker than the criterion intends. The ×4 factor also drives the overbooking levels, but no sensitivity check is shown. | Add the lead-time and logistic rows to the cost table, and report the saving at factors 3, 4 and 6 to show the result holds. |
| R1-4 | evidence | major | "The model knows which nights hold many risky bookings and sells more rooms on those nights." | This explanation is asserted, not shown. Sharper probabilities give a smaller p(1−p) variance, so with the same ×4 widening the model's ranges are narrower. That alone pushes it to overbook more, which fits its lower coverage (68% vs 74%). Part of the saving may come from narrower ranges rather than better nightly forecasts. | For each method, show the mean absolute error of the predicted nightly mean against the actual count, and the average width of the ranges. Then split the saving into the part due to better means and the part due to narrower ranges. |
| R1-5 | evidence | minor | "These gains are what leakage looks like ... A model using it would look better in this notebook and do worse in real use." | A gain in AUC is consistent with leakage but does not prove it. The claim about real use is asserted. | Phrase it as consistent with 2.4's timing evidence, and note that the gain could be partly genuine if, for example, special requests are recorded at booking. |
| R1-6 | soundness | minor | "Test bookings: 26,502, actual cancellation rate 0.317" vs mean predicted 0.2889 | The model under-predicts overall by about 2.8 points, not only at the resort, and this is not discussed. The 0.0% rate for lead times of 400–800 days in the re-check table rests on a tiny sample that is not reported. The partial dependence curves are also distorted by correlated inputs. | Mention the overall under-prediction and its effect on costs, show the number of bookings per lead-time band, and add a sentence of caution about partial dependence when inputs are correlated. |
| R1-7 | alignment | major | "Decision: B." conditions 1–3 | The pilot has no length, no success measure and no rule for moving to automation or stopping. | State the pilot length, the measures to track (for example walked guests, empty rooms and realised cost against the flat rate), and the thresholds for moving to option A or reverting. |
| R1-8 | clarity | minor | "the saving is worth 3,100–6,250 room-nights"; count_distribution/widen code | The cost unit weights walked guests by the cost ratio, so it is not purely room-nights, and no scale is given (total room-nights available). The long helper code also breaks the flow for non-specialists. | Call the unit 'empty-room equivalents' and give the saving as a share of total room-nights. Move the helpers to a utility module or a collapsed cell, and explain the newsvendor rule in one line. |

## Top revisions

1. Add the coverage shortfall on test nights (68% vs the 70% floor) to the scorecard and the approval conditions, and fix the 'first and only time' claim.
2. Split the cost saving into better nightly means vs narrower ranges (show nightly MAE and average range width), and check how sensitive the saving is to the variance factor.
3. Include the lead-time and logistic baselines in the cost comparison.
4. Give the pilot a length, success measures and rules for moving to automation or stopping.
5. Express the savings in clear units with a sense of scale, and move the long helper code out of the main story.
