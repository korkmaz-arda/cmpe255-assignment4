# Changes after round 3 critique: CRISP-DM · 1. Business Understanding

Round 3 met the stop rule: every dimension ≥ 8, no blocking issues, no false "fixed" claims. These minor fixes were made afterwards. They were checked by the independent verifier (`r4_verify.md`) and by the blind judge, but there was no fourth critique round, because the maximum is three.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | minor | Fixed | Independence check defined. On validation nights, the actual number of cancellations should fall inside the predicted 10%–90% range on about 80% of nights. If it does so on fewer than 70%, the nightly distributions are widened for both methods until it passes. | 1.2 "Two details keep the comparison fair" |
| R3-2 | minor | Fixed | The AUC criterion is now two explicit conditions: (a) a point estimate at least 0.05 above the better baseline; (b) ahead in at least 95% of week-block resamples. | 1.3 criteria table, row 1 |
| R3-3 | minor | Fixed | The cost criterion now also requires the model to be cheaper in at least 90% of week-block resamples at the realistic ratios, 3:1 and 4:1. | 1.3 criteria table, row 3 |
| R3-4 | minor | Fixed | Provisional split table added (training before 1 Aug 2016; validation Aug–Dec 2016; test from 1 Jan 2017). Bookings that straddle a cutoff are never used for fitting, and the final model is refit on training + validation. Test nights are defined as 1 Jan – 31 Aug 2017, and every counted booking is confirmed as unused for fitting or tuning. | 1.4 "Time-based split"; 1.2 "Two details" |
| R3-5 | minor | Fixed | Named the flat rate's binomial distribution. A4 now states that the extra overbooked bookings are assumed to turn up. | 1.2 A4; 1.2 cost model step 1 |
| R3-6 | minor | Fixed | "Can overbook more precisely at every ratio" is reworded as an expectation, conditional on calibration, with the reason: varied, accurate probabilities give a less uncertain nightly count. | 1.2 paragraph after the cost steps |
| R3-7 | minor | Fixed | Step 2 now says "the largest number of rooms for which it is 75% sure that at least that many bookings will cancel", and that the 1:1 level is the median. "Sampling margin" is explained, with an example of about ±2.5 points for 1,500 bookings. | 1.2 cost model step 2; 1.3 calibration row |
| R3-8 | minor | Fixed | Provisional cutoff dates and approximate set sizes added, computed from the data: training 53,700; validation 11,800; test 26,600, plus about 14,100 earlier-made bookings on test nights. The lead-time skew is quantified: median 60 days in training vs 40 in test. | 1.4 split table and limitation paragraph |
