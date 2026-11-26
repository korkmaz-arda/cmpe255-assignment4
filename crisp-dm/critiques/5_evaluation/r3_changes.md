# Changes after round 3 critique: CRISP-DM · 5. Evaluation

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | States plainly that the overbooking model was re-selected after the test, so its test figures are optimistic and the pilot decides. Added to 5.2 as a loop-back made with test information. | 5.1 cost text; scorecard; 5.2; 5.3 |
| R3-2 | major | Fixed | Ran the checks for logistic regression too: ranking bootstrap (lead 0.101, 0.073–0.124, 100%), cost bootstrap against the flat rate (100%) and against boosting, the common-factor sensitivity (47–49%), a hotel × lead-band calibration (resort 31–90 days −15.7), and its top odds ratios with mechanisms. All are reported in the scorecard. | 5.1 cells + scorecard |
| R3-3 | minor | Fixed | Checked: batch_size_no_adr differs from batch_size in 9.5% of bookings (now printed). At 5 decimals the two AUCs differ (0.78571 vs 0.78574); the match at 4 decimals was a coincidence. | 5.1 ablation |
| R3-4 | minor | Fixed | Noted logistic regression's over-prediction beyond 300 days and its walk-risk direction. Added walked guests on nights with many 300+ day bookings to the pilot measures. | 5.1 takeaway; 5.3 |
| R3-5 | minor | Fixed | Reconciled: deposit type is 'Probably' known at booking (set with the rate), and the pass holds because dropping it costs only 0.003 AUC. | 5.1 explainability table |
| R3-6 | minor | Fixed | Wrote 'cheaper at 2:1–4:1 on validation and at every ratio on test'. The Non Refund claim is backed by output (98% of Non Refund bookings are in blocks) and worded as a likely reason. | 5.1; scorecard |
| R3-7 | major | Fixed | Added a takeaway under the long-lead table and cited it in the cost paragraph. | 5.1 |
| R3-8 | minor | Fixed | Added cost_model.bootstrap_share and used it for both the test-night and validation-night comparisons. | cost_model.py; 5.1 |
| R3-9 | minor | Fixed | The go-to-A rule now uses the same margin as the switch rule (≥5% and ≥90% of resamples). Added the reminder test's size (about 1,500 per arm), its detectable effect (4 points) and its success threshold. | 5.3; 5.1 power cell |
| R3-10 | minor | Fixed | Scorecard wording: 'top 2 groups 6–8 points low; resort 31+ days 8–10 points low'. | 5.1 scorecard |
