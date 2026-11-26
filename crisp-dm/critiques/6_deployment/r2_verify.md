# Verification: CRISP-DM · 6. Deployment, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 04:56 UTC · cost $0.07 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Fixed: R1-1, R1-2, R1-5, R1-7, R1-8. Partial: R1-3 and R1-4, because the key content sits in 5.3, which can't be seen here and which 6.x only references. R1-6 is partial, since the screenshot is still a placeholder. R1-9 is partial: 6.4 still uses the shorthand 'stays cross cutoffs' and 'lead-time skew'. New issues: unexplained changed figures and new jargon, plus the logistic regression challenger appearing without setup in 6.1.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | Dry run now per hotel and arrival month with an alarm column. Resort gaps -8.9, -9.0, -11.1 in Jun-Aug; alarm True in July and August. Text matches the table. It states the scores come from the final model, with the per-hotel adjustment as the triggered action. Minor nit: the code comment says final model, not whether the 5.3 adjustment is included, but the text covers it. |
| R1-2 | yes | resolved | "outcome checks group bookings by arrival month"; the dry run lead>90 share no longer collapses (9.6–66%); AUC range 0.72–0.88 above 0.71. The input-mix check uses booking months with an explanation of why the cut-off doesn't apply live. |
| R1-3 | yes | partially_resolved | Pilot extended to 6 months; business alarm is 'Walks above the flat rate's level in 2 consecutive months' with a year-earlier comparison; step 6 says 'Apply the rules in 5.3'. The numeric go/no-go criteria live in 5.3, which is not shown here, so they can't be verified in this section. Section 6 itself has no numbers for go/no-go. |
| R1-4 | yes | partially_resolved | The reminder A/B test is mentioned only in 6.1 step 5 ('sends the reminders for the A/B test (5.3)'). The top-10% daily list and the deposit out-of-scope statement are not in this section. The report's Decision bullet does not mention reminders or deposits. The app has no reminder page. |
| R1-5 | yes | resolved | New 'Why this threshold' column for every alarm, e.g. '5 points is the tolerance in 1.3... ±2.5 points by chance', 'lead-time baseline's test AUC (0.657) + 0.05', 'floor set in 1.2'. The 6-month retrain is justified ('a full season'). The input-mix threshold is relative to the usual change. |
| R1-6 | yes | partially_resolved | A six-point outline was added in 6.3. The screenshot is still '`[Screenshot of the app: to be added]`'. The author's reason (it comes with the video recording) is weak, since a screenshot can be taken now. |
| R1-7 | yes | resolved | The check reads saved_factor from model_meta.json, loops over sample_nights ([::25], 20 nights) x RATIOS, and prints the factor (3). |
| R1-8 | yes | resolved | Owner column in the 6.1 table and a Rollback row (switch to the flat-rate rule). 6.2 intro names who runs the report and who acts. |
| R1-9 | yes | partially_resolved | The test-set lesson is now stated in the limitations ('The test set was touched by exploratory runs (5.2)'), with detail left in 5.2. But 6.4 still says 'The data's cut-off ends create lead-time skew, and stays cross cutoffs' and 'Lock the test set away from the start' unchanged. 'Block-aware folds' and 'Platt scaling' are new unexplained terms. The author says the shorthand was explained, but 6.4 doesn't show it. |

## New problems introduced by the revision

- Numbers changed with no explanation in this section: cost saving 23–26% became 42–44%, and the seven columns became ten. The presentation says 'about 40%'. A reader of 6 can't trace these to 5.x.
- Report adds a logistic regression challenger and 'a simpler logistic regression was cheaper still on the test nights' without any prior setup here. The pilot design (challenger) isn't described in the 6.1 plan.
- 'Retraining ... block-aware folds', 'Platt scaling' and the 'Non Refund label' are new jargon with no explanation.
- Day-use bookings: the report says 1 booking was left out, but the code comment calls them 'bookings' (plural) and describes a rule. Trivial. The model file size changed from 0.2 MB to 1.1 MB without comment.
- The 'about ±2.5 points by chance' claim is asserted, not computed. The resort's April gap (-5.1) is not flagged as the first month past 5, and May (-4.8) breaks the run. This is consistent but shows the alarm is sensitive to threshold noise.
- The Resort AUC and gap come from a final model trained on data up to the cutoff, but the 'Left out' count line (1) is printed before filtering and reads as the number excluded. Fine, but the dry run uses bookings made before 2017, so it is not a pure test period, while the report text says 'tested on bookings made in 2017'.
