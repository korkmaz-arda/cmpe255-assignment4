# Changes after round 2 critique: CRISP-DM · 5. Evaluation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Separated the two under-predictions. A new table breaks the test-set calibration down by hotel × lead band: resort 31–90 days −7.7 and 91+ −10.1. A second table covers the long-lead pre-2017 bookings on test nights. The calibration text cites the first; the cost text cites the second. | 5.1 new breakdown cell + calibration and cost text |
| R2-2 | major | Fixed | Bootstrapped the validation-night cost difference. Boosting is cheaper in only 19–33% of resamples at 2:1–4:1. The check is labelled post-hoc. With the larger validation set, both periods now favour logistic regression for overbooking, and the decision changes accordingly: logistic regression suggests overbooking levels. | 5.1 validation-night cell + text; scorecard; 5.3 |
| R2-3 | major | Fixed | Added predicted vs actual by lead band for both models on pre-2017 long-lead bookings, with fitting counts per band (13,020 / 5,054 / 2,622 beyond 90 / 200 / 300 days). The boosting shortfall grows to 10 points at 200–300 days. | 5.1 long-lead table |
| R2-4 | major | Fixed | The scorecard now has a column for each model, and the cost row says that logistic regression is cheaper on test and validation nights. The approval sentence names both models and their uses. | 5.1 scorecard |
| R2-5 | minor | Fixed | 'Halves' is replaced by measured figures (35–49%). | 5.3 option D |
| R2-6 | minor | Fixed | Softened to 'to our knowledge', pointed to critiques/, and stated that the validation-night check came after the test result. | 5.2 |
| R2-7 | minor | Fixed | The manager records their level before seeing suggestions. The unobserved levels' costs are computed from actual cancellations. | 5.3 daily routine and measures |
| R2-8 | minor | Fixed | A switch needs at least 5% lower cost and 90% of week resamples. Go-to-A applies to the leading model. | 5.3 |
| R2-9 | major | Fixed | Moved the helper code into crisp-dm/cost_model.py (fetched from GitHub when missing), with a summary in its docstring and in the import cell. Added glosses for AUC, Brier and week-block resampling at the start of 5.1, and for Platt scaling in 4.4. | 5.1 import cell + intro; cost_model.py |
| R2-10 | minor | Fixed | Reworded as 'cost equals 14.9% of booking-nights in empty-room equivalents'. The 93 day-use test bookings are explained in 3.4. | 5.1 cost text; 3.4 |
