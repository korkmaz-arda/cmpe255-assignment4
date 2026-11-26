# Verification: CRISP-DM · 5. Evaluation, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:21 UTC · cost $0.19 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Nine of ten issues are resolved. R3-2 is only partly resolved: the checks were run, but the logistic odds-ratio table has no mechanisms column, and 'known at booking' is asserted in one sentence. The revision adds minor new issues: the 92% vs 91.9% rounding, a success threshold that equals the MDE, and the unsupported '≈100 days per SD' claim.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | "Switching the overbooking model to logistic regression is therefore a re-selection made after the test. Its test figures are optimistic, not an independent confirmation, and the pilot is the real test (5.3)." Approved 'provisionally'; 5.2 row 'a loop back to Phase 4's choice made with test information'. |
| R3-2 | yes | partially_resolved | Ranking bootstrap (100%, 0.073–0.124), cost bootstrap vs flat rate (100%) and vs boosting, sensitivity (47–49%), hotel×band calibration and odds ratios are all added. Gaps: odds-ratio table has no mechanism column and the known-at-booking claim is one sentence ('Each input is known at booking, as above'), which is not shown for the agent_id/deposit coefficients. Calibration in the scorecard is not per lead-band for logistic beyond the table. The odds-ratio mean (lead 'about 100 days' per SD) is unsupported. |
| R3-3 | yes | resolved | Printed 'batch_size_no_adr differs from batch_size in 9.5% of bookings'; ablation now at 5 decimals (0.78571 vs 0.78574). The text does not state the match was a coincidence, but the values now differ. |
| R3-4 | yes | resolved | "Logistic regression's over-prediction beyond 300 days pushes overbooking up, which risks walked guests..."; 5.3 measure: walked guests on nights where more than a fifth of bookings were made 300+ days ahead. |
| R3-5 | yes | resolved | Table: "Probably (set with the rate, 2.4). The pass holds either way: dropping it costs only 0.003 AUC"; 5.3: "Deposits are part of the rate chosen at booking". |
| R3-6 | yes | resolved | "cheaper at 2:1–4:1 on validation nights and at every ratio on test nights"; Non Refund backed by output (98% in blocks) and worded "A likely reason". |
| R3-7 | yes | resolved | "Takeaway from the last table... boosting predicts 4–10 points too low in every lead band beyond 90 days... That is the source of boosting's 14-room nightly under-forecast." The cost paragraph mentions the 14 rooms but does not explicitly cite the table; it is still linked in the takeaway. |
| R3-8 | yes | resolved | cm.bootstrap_share(costs, a, b, ratio, seed=SEED) is used for both test and validation nights; the lambda is gone. |
| R3-9 | yes | resolved | Go-to-A now has at least 5% below and at least 90% of resamples. Reminder test: ~1,500 per arm, 4-point detectable drop, success = at least 4 points, significant at 5%; power cell added. |
| R3-10 | yes | resolved | Scorecard: "top 2 groups 6–8 points low; resort 31+ days 8–10 points low". |

## New problems introduced by the revision

- Scorecard says logistic 'resort 31+ days 9–16 points low', and the text says '15.7 and 9.1'. These are consistent, but 'boosting by 7.7 and 10.1' labels the bands '31–90' and '91+' differently from the 'more than 30 days' phrasing, which is minor.
- Criterion 3 text says logistic is cheaper than boosting in '92–100% of resamples'. At 1:1 that is 91.9%, so '92' is rounded up and just misses the 90% scale used elsewhere. It is also inconsistent with the statement 'cheaper at every ratio on test'. The 1:1 saving is only 652 rooms.
- Reminder power calculation uses the top-decile rate on 2017 test bookings (79%) and a 5,078 arrivals/month estimate. Stated success threshold (≥4 points) equals the MDE, so the test has only 80% power at exactly the threshold. This is not discussed.
- Calibration-fix bullet now says an adjustment is fitted 'for each model', but no check shows this fix works, and the logistic over-prediction beyond 300 days is not a per-hotel×band(0-30/31-90/91+) effect, so the proposed bands may not capture it.
- Odds-ratio table shows the 'agent_id_*' coefficients without explanation, and 'lead time ×1.6 per SD (about 100 days)' is stated without evidence of the SD.
