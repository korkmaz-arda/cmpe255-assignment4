# Changes after round 2 critique: CRISP-DM · 6. Deployment

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | The business alarm is now two-sided: the cost per night of the suggested level against the flat rate, both computed from actual cancellations, so too many empty rooms trigger it as well as walks. | 6.2 table |
| R2-2 | major | Fixed | The final report quotes the numbers: about 2 points overall, 8–10 points for resort long-lead bookings, and 9–11 points for resort June–August arrivals. | 6.3 |
| R2-3 | major | Fixed | Both models are exported (model.joblib = boosting, logistic.joblib = logistic regression) and checked to reload with identical predictions. The daily batch scores both, and the pilot log records all four levels. | 6.1 export cell + table; app |
| R2-4 | major | Fixed | Added a reminder-list row (owner, A/B log). Deposit policy is stated as out of scope with reasons, in 5.3, 6.1 and the report. | 6.1; 5.3; 6.3 |
| R2-5 | major | Fixed | States plainly that the calibration check lags (the alarm fires after June's peak). Added a leading indicator (cancellations 30+ days ahead vs expected, by hotel × lead band) and reported honestly that its level is biased while its trend leads by about a month. Commented on the City AUC drift, which supports 6-month retraining. | 6.2 dry-run cell + text |
| R2-6 | minor | Fixed | The ranking alarm now uses the margin over the lead-time baseline on the same hotel-month (dry run: +0.1 to +0.2). | 6.2 table + dry run |
| R2-7 | minor | Fixed | Computed the chance range per hotel-month by resampling whole blocks (±1.7 to ±3.7 points). The 5-point, two-month trigger is justified against it. | 6.2 dry run + table |
| R2-8 | major | Fixed | The changes are traced here and in 5.2. The saving moved from 23–26% to 35–40% (boosting) / 45–49% (logistic) as the block leaks were fixed, the validation set was widened and the model choice changed. The audited column count went from 7 to 10 when previous_cancellations was added and the timing-unclear columns were counted with the status columns. | 5.2 'Results moved during review'; this table |
| R2-9 | major | Fixed | Plain clauses are added for Platt scaling, block-aware folds, AUC and the cut-off line ('near the ends of the data, the bookings are mostly short-lead, and some stays span the split date'). | 6.4; 5.1; 4.4 |
| R2-10 | minor | Fixed | Renamed 'all 2017 arrivals not used for fitting', with the difference from the 5.1 test set explained. Fixed the singular/plural. | 6.2 dry-run cell + text |
| R2-11 | minor | Fixed | Added a screenshot of the 'Plan a night' page with a caption. | 6.1 |
| R2-12 | minor | Fixed | Both saved files are reloaded and checked for identical predict_proba on 2,000 test rows. | 6.1 export cell |
