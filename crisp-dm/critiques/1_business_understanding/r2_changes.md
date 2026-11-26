# Changes after round 2 critique: CRISP-DM · 1. Business Understanding

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Overbooking level is now the newsvendor quantile: the number of cancellations exceeded with probability 1 − q, q = c_empty/(c_walk + c_empty), from the sum of independent per-booking cancellation events (model) or the flat training-period rate (baseline). Plain example given for 3:1 (q = 0.25). Added why this lets the comparison reward per-booking risk at every ratio. | 1.2 "How the cost is computed", steps 1–2 and the paragraph after |
| R2-2 | major | Fixed | Bookings made before the cutoff but staying on test nights are scored by the model (they were not used in training) and included in each night's count. Same boundary rule stated for validation/test. Also noted that independence ignores group bookings, which understates uncertainty, and that this is checked in Phase 5 (verifier's "new problem" on nightly totals). | 1.2 "Two details keep the comparison fair"; 1.4 split paragraph |
| R2-3 | minor | Fixed | Calibration now uses 10 equal-sized groups; tolerance is 5 points or the group's 95% sampling margin, whichever is wider. Resampling is by arrival week, not by single booking. | 1.3 criteria table, rows 1–2 |
| R2-4 | minor | Fixed | Flat rate defined as each hotel's training-period cancellation rate; overbooking level rounded down to whole rooms for both methods. | 1.2 cost model steps 1–2; 1.3 row 1 |
| R2-5 | minor | Fixed | Truncation now described at both ends of the data, including the training window near the cutoff; Phase 3 compares lead-time distributions across sets before fixing the cutoff, and either starts training later or reports results by lead-time band. | 1.4 split paragraph |
| R2-6 | minor | Fixed | "Plausible" replaced by a defined check: 2.4 timing audit + a one-line mechanism per top feature; implausible direction triggers a leakage re-check. GBT claim now cites Grinsztajn, Oyallon & Varoquaux (2022) and is phrased as "generally the strongest on medium-sized tables". | 1.3 Explainable row; 1.4 tools list |
| R2-7 | minor | Fixed | Replaced "bootstrap confidence interval" with a plain description (resample the test data many times; the lead must hold in 95% of resamples; whole arrival weeks resampled together). | 1.3 criteria table, row 1 |
