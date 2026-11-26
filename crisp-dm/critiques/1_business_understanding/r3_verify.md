# Verification: CRISP-DM · 1. Business Understanding, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-25 09:41 UTC · cost $0.07 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> All seven issues are resolved in the new text. The newsvendor quantile rule, pre-cutoff bookings, per-hotel training-period flat rate with round-down, calibration groups, and the feature check are all present. The new text adds a few loose points: the AUC resampling criterion is vaguer, the Phase 5 independence check is undefined, and the calibration margin ignores correlation.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | Step 2: newsvendor rule, 'number of cancellations that is exceeded with probability 1 − q, where q = c_empty/(c_walk+c_empty)'. Step 1: model = sum of independent yes/no events; flat rate per hotel. Example at 3:1 q=0.25. The simple expected-count variant is not kept as a reported variant, but that was optional. The flat-rate distribution (Binomial) is only implied. |
| R2-2 | yes | resolved | 'nights in the test period are also occupied by bookings made before the cutoff... scored by the model as well and included in each night's count.' Also 'The same boundary rule applies between the validation and test sets.' Slight gap: the validation/test rule is a bare sentence, not spelled out. |
| R2-3 | yes | resolved | '10 equal-sized groups... within 5 percentage points... or within the group's 95% sampling margin if that is wider'; 'Whole arrival weeks are resampled together'. |
| R2-4 | yes | resolved | 'each hotel's cancellation rate in the training period'; 'rounded down to whole rooms, in the same way for the model and the flat rate.' Baseline in 1.3 also says 'training-period'. |
| R2-5 | yes | resolved | 'cuts off bookings at both ends... Training bookings that are close to the cutoff are also skewed towards short lead times. In Phase 3 we will compare the lead-time distributions of the training, validation and test sets... start the training window later or report results by lead-time band.' |
| R2-6 | yes | resolved | Explainable row now has (a) 2.4 audit confirms timing, (b) one-line mechanism, implausible direction triggers leakage re-check. GBT claim softened to 'generally the strongest' and cites Grinsztajn, Oyallon & Varoquaux (2022). |
| R2-7 | yes | resolved | 'We check this by resampling the test data many times: the lead must hold in 95% of resamples.' Plain gloss, no jargon term. |

## New problems introduced by the revision

- Step 2 wording is confusing: 'overbooks by a number of rooms it is 75% sure will be cancelled' is correct, but 'cautiously... only by a number of rooms it is fairly sure' is loosely phrased. Also q=0.25 at 3:1 is correct (1/4), but the 'exceeded with probability 1−q' phrasing is not defined for the 1:1 case (median).
- The AUC criterion lost its explicit CI language: 'the lead must hold in 95% of resamples' is a looser, non-standard criterion. It is ambiguous whether it applies to the 0.05 margin or to just a positive lead.
- Independence assumption: the text says its uncertainty is 'too small' and 'checked in Phase 5', but gives no check method or pass/fail rule, and no fix if it fails. This is a new unstated criterion.
- Claim 'a model that ... can overbook more precisely than a flat rate at every ratio' is asserted as fact, but it is an expectation, not a guarantee. It is also stated in the method section as a reason for the criterion.
- Scoring pre-cutoff bookings that arrive in the test period: the 'not used for training' claim holds, but they may have been used in validation/tuning depending on the boundary. The nightly count for the flat-rate baseline for those bookings is not stated.
- Minor: a calibration check on 10 groups with the 'wider of' tolerance can be loose for large groups only if the margin is wider, which is fine. The tolerance sampling margin is not defined for correlated (group) bookings, unlike the AUC resampling.
