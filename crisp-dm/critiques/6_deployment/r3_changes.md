# Changes after round 3 critique: CRISP-DM · 6. Deployment

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | The dry run now covers both models (logistic and boosting tables), with calibration and early alarms for each. The per-hotel, per-band adjustment is stated for each model. | 6.2 dry run; 5.3 |
| R3-2 | major | Fixed | Reinstated the check: the app's levels (saved logistic model + shared cost_model.py) equal 5.1's on 20 nights × 4 ratios (assert). | 6.1 export cell |
| R3-3 | major | Fixed | Defined the early alarm (below −5 points for 2 arrival months in a row; complete at the start of the arrival month), added alarm columns, and reported when each would fire, including the city false alarm. | 6.2 table + dry run |
| R3-4 | major | Fixed | The business alarm is specified as the logistic suggestion's cost, computed from actual cancellations. Added a dry run of monthly cost against the flat rate and of nightly-range coverage on 2017 nights. | 6.2 new cell + text |
| R3-5 | major | Fixed | The text now says the city hotel is consistently 1–4 points low (some months outside chance, within tolerance). Corrected the chance ranges (±1.7–3.7), labelled which model each figure belongs to, and raised resamples to 500. | 6.2 dry-run text + code |
| R3-6 | major | Fixed | Rewrote the report's monitoring sentence: the alarm would fire only at the end of July, after the peak; the early indicator and nightly ranges pointed the same way from May and July. | 6.3 |
| R3-7 | major | Fixed | Added plain clauses at first use in 6.2 and 6.3 for AUC, walked guests, overbooking, the widening/10–90% range and A3. | 6.2; 6.3 |
| R3-8 | minor | Fixed | Stated in full: 'on average its forecast of cancelled rooms per night was about 14 below the actual count (both hotels, 2017 test nights)'. | 6.3; 5.1 |
| R3-9 | minor | Fixed | Explained the size: the final boosting model is 50 small trees (the earlier file held a calibrated 5-model ensemble), and the reload check confirms identical predictions. | 6.1 app text |
| R3-10 | minor | Fixed | Added a pointer to 5.2 'Results moved during review'. | 6.3 |
| R3-11 | minor | Fixed | Added a monitoring row for the reminder effect, with the sample size and the detectable effect. | 6.2 table; 5.3 |
