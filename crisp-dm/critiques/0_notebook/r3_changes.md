# Changes after round 3 critique: CRISP-DM · whole notebook

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | The 'Criterion 3, cost' verdict now sits directly after the cost table and its bootstrap. The diagnostics are under a '#### Cost diagnostics (safe to skip)' header. The reminder-sizing text and its code moved to the end of 5.1 under '#### Sizing the reminder test (used in 5.3)'. | 5.1 structure |
| R3-2 | minor | Fixed | The sensitivity loop and the counterfactual now include the per-night flat rate. Logistic regression's saving stays 33–36% at ×3/×4/×6; boosting's falls to 10–16%, and against the per-night rate none of its saving at 3:1–4:1 comes from better forecasts (its forecasts are 14 rooms low against 7). The robustness bullet and the diagnostics takeaway say so. | 5.1 code + text |
| R3-3 | minor | Fixed | 6.2 now links City July to the +7.1-point summer over-prediction and the 65% nightly coverage, says the monthly per-hotel, per-band adjustment and the earlier nightly-range alarm are meant to catch it, and that a revert would apply to that hotel only (5.3 now says 'hotel by hotel'). | 6.2 dry run; 5.3 |
| R3-4 | minor | Fixed | 5.3, the 6.1 table and the app text now refer to both flat-rate levels (per booking and per night) and four model and flat-rate levels; 'Go / no-go' is step 8. | 5.3; 6.1 |
| R3-5 | minor | Partially fixed | Check 3 now covers all four levels the app shows (logistic, boosting and both flat rates), using the saved models, rates and factors; all match. model_meta.json stores the flat rates unrounded so the app's levels are exact. Pinning REPO_RAW is declined: the last pushed commit (9984089) does not yet contain cost_model.py or features.py, so there is no commit to pin to until this work is pushed. | 6.1 code; model_meta.json |
