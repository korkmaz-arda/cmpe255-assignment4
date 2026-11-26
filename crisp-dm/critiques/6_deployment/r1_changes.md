# Changes after round 1 critique: CRISP-DM · 6. Deployment

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | blocking | Fixed | The dry run now groups by arrival month and hotel, as the alarm requires. The resort gap passes 5 points in June–August, the alarm fires in July, and the text matches the table. The scores come from the calibrated final model; the per-hotel adjustment is the action the alarm triggers. | 6.2 dry-run cell + text |
| R1-2 | major | Fixed | Outcome checks now use arrival months, which removes the cut-off artefact. The input-mix check uses booking months, and the text explains why the cut-off doesn't apply in live use. The AUC alarm is restated against the new dry run, which stays at 0.72 or above. | 6.2 table + dry run |
| R1-3 | major | Fixed | Numeric go/no-go, switch and revert rules are in 5.3, referenced from step 6. The pilot lasts 6 months (about 4 months of complete outcomes), with comparisons against the manager's own logged decisions and the same season a year earlier. | 5.3; 6.1 steps 5–6; 6.2 business row |
| R1-4 | major | Fixed | Added a reminder route: a daily list of next-30-day arrivals in the top 10% of risk, with reminders sent to a random half as an A/B test. Deposit policy is stated as out of scope, with the reason. | 5.3; 6.1 step 5 |
| R1-5 | major | Fixed | Added a 'Why this threshold' column linking each alarm to 1.2, 1.3, 5.3 or the sampling margin. The input-mix threshold is now relative to the usual month-to-month change. | 6.2 table |
| R1-6 | minor | Partially fixed | Added a six-point presentation outline. The app screenshot remains a placeholder: it will be added with the video recording, which only the author can do. | 6.3; 6.1 app text |
| R1-7 | minor | Fixed | The parity check reads the factor from model_meta.json and loops over 20 nights × 4 ratios. | 6.1 export cell |
| R1-8 | minor | Fixed | Added an Owner column and a rollback step (switch back to the flat-rate rule) to the deployment plan. The monitoring text names who runs the report and who acts. | 6.1 table; 6.2 intro |
| R1-9 | minor | Fixed | Explained the shorthand in plain words: widening, blocks, the cut-off ends. The lessons now state what happened with the test set and how it affects the results (5.2). | 6.3, 6.4, 5.2 |
