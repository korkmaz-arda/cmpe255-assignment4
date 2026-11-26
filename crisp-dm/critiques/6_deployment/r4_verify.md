# Verification: CRISP-DM · 6. Deployment, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:22 UTC · cost $0.14 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Most issues are resolved. Both models are now dry-run with alarm columns, and the app-versus-notebook assert is reinstated. The early alarm is defined and dated, and cost and range tables are added. The report sentence is rewritten. R3-7, R3-8 and R3-11 are only partly fixed: some jargon is still bare, the 14-room qualifier is missing, and the reminder test has no expected-sample estimate. The revision adds a few new problems: an unsupported claim that the nightly-range alarm leads, an unexplained change to the 8–16 point figure, and an early alarm that ignores over-prediction.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | Dry run now has separate 'Logistic regression (sets the overbooking levels)' and 'Boosting' tables, each with calibration and early alarms. Table says 'per model' and 'Refit that model's per-hotel, per-band adjustment (5.3)'. Whether 5.3 fits it for logistic is asserted, not shown here. |
| R3-2 | yes | resolved | New check 3 in the export cell: 'App overbooking levels match 5.1 on 20 nights x 4 ratios: True', with assert np.array_equal(levels_app, levels_nb). Step 2 of the plan now lists it. |
| R3-3 | yes | resolved | Alarm defined as 'Below −5 points for 2 arrival months in a row'; 'Complete at the start of each arrival month'; the code comment is corrected. Alarm columns added. Timing is stated: boosting resort fires at the start of May (calibration alarm end of July), logistic resort at the start of July, and the city false alarm in May. Checked against the tables. |
| R3-4 | yes | resolved | Business row now reads 'Cost per night of the logistic suggestion against the flat rate, both computed from the night's actual cancellations'. A new cell and table give monthly cost, nightly-range coverage and a business alarm column. It does not say the costs are counterfactual. Minor: the text says the nightly-range alarm fires 'during July, earlier than the monthly calibration check', but the rule is monthly. It would be evaluated at the end of July, the same time as the logistic calibration alarm. |
| R3-5 | yes | resolved | 'City hotel: consistently 1–4 points low. January, April and May are outside their chance ranges, so the bias is real but within tolerance'. Figures are labelled by model. Chance ranges are corrected to ±1.7–3.7 and n=500. 'Consistently' ignores March (+0.3). |
| R3-6 | yes | resolved | 'the monthly calibration alarm for the resort would have fired only at the end of July, after the summer peak. The early indicator and the nightly ranges pointed the same way from May and July, so the pilot should act on them.' |
| R3-7 | yes | partially_resolved | Plain clauses added for AUC (6.2 and 6.3), walked guests, overbooking, the 10–90% range with its widening, and A3 ('cost assumptions of 1.2 (A3)'). Still bare: 'block-aware folds' in Retraining, 'a Non Refund label that marks tour-operator blocks' in the outline, and '5 points is the 1.3 tolerance' (still cited by reference). |
| R3-8 | yes | partially_resolved | 6.3 now reads 'on average, its forecast of cancelled rooms per night was about 14 below the actual count'. The 'both hotels, 2017 test nights' qualifier from the author's table is missing. The sentence follows a colon after 'cut it by 35–40%', so it reads as the explanation for the cost cut. |
| R3-9 | yes | resolved | '`model.joblib` is 0.1 MB: the final boosting model is 50 small trees, and the reload check confirms identical predictions.' The earlier 1.1 MB file is not mentioned. The explanation differs from the critic's compress=3 guess but is a stated reason. |
| R3-10 | yes | resolved | 'These figures changed during review as leaks were fixed; see 5.2, "Results moved during review".' |
| R3-11 | yes | partially_resolved | Reminders row added: 'Cancellation rate, reminded vs not… About 1,500 guests per arm detects a 4-point drop (5.1)… Keep reminders if the drop is at least 4 points and significant'. It gives no estimate of the sample expected from six months of the top-10% list. So it is unclear whether 1,500 per arm is reached. |

## New problems introduced by the revision

- 6.2 says the nightly-range alarm 'fires during July, earlier than the monthly calibration check'. The alarm is a monthly share below 70%, so it is known at the end of July, the same time as the calibration alarm. The claim of a lead is unsupported.
- 6.3 changed the calibration figure to 'resort bookings made more than 30 days ahead are 8–16 points too low'. The earlier text said 8–10, and the 9–11 June–August figure was dropped. Nothing in Phase 6 explains the change.
- The early alarm only tests for values below −5, but the logistic city hotel shows over-prediction (+5.9 early gap in July, +7.1 gap). The early alarm misses that direction and the plan does not say so.
- The new city logistic over-prediction (calibration alarm at the end of August) is described, but the plan does not say what action it triggers, apart from the generic refit.
- 'Consistently 1–4 points low' for the city boosting model is contradicted by March (+0.3).
