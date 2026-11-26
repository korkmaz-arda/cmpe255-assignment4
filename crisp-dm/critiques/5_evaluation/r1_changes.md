# Changes after round 1 critique: CRISP-DM · 5. Evaluation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | The opening now says the test bookings are used for the formal evaluation, and points to 5.2 for the earlier exploratory exposure. | 5. intro |
| R1-2 | major | Fixed | Added a scorecard row for the nightly-range check. After this round's fixes, test coverage is 73% for the model (≥70%: pass) and 74% for the flat rate. | 5.1 scorecard; cost text |
| R1-3 | major | Fixed | The cost table now includes lead time only and logistic regression, each with its own widening factor chosen on validation. Added a sensitivity check with a common factor of ×3, ×4 or ×6 (saving 35–40%). This surfaced a finding: logistic regression is cheaper on test nights. It is investigated on validation nights, where the chosen model is cheaper, and the cause is traced to long-lead bookings. | 5.1 cost, sensitivity and validation-night cells + text; scorecard; 5.3 challenger |
| R1-4 | major | Fixed | Decomposed the saving: nightly forecast error (15.6 vs 27.5 rooms), forecast bias and range width per method, plus a counterfactual using the model's forecasts with the flat rate's ranges. That counterfactual keeps 54–100% of the saving, 61% at 3:1. | 5.1 decomposition cell + text |
| R1-5 | minor | Fixed | Rephrased as 'consistent with 2.4's timing evidence', and noted that part of the gain could be genuine. | 5.1 ablation text |
| R1-6 | minor | Fixed | Reported the overall under-prediction (29.8% vs 31.7%) and traced it to long-lead bookings. Added booking counts to the lead-time re-check table, and a caution about correlated inputs in partial dependence. | 5.1 calibration text; re-check cell + text |
| R1-7 | major | Fixed | 5.3 now sets a 6-month pilot with daily measures, go/no-go, switch and revert rules with numeric thresholds, and a challenger. | 5.3 decision |
| R1-8 | minor | Fixed | Unit renamed to 'empty-room equivalents' and defined. The cost is given as a share of all booking-nights (14.9% vs 8.5% at 3:1). The newsvendor rule is explained in one line before the code. | 5.1 cost intro + text |
