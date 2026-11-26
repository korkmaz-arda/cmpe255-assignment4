# Verification: CRISP-DM · Whole notebook, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:52 UTC · cost $0.73 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> R3-1, R3-3 and R3-4 are resolved. R3-2 is partial: the data is added, but one 5.1 bullet contradicts it. R3-5's check extension is done and the pin decline is justified. The new text has a few inconsistencies about boosting's saving.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | The cost verdict follows the bootstrap cell. Next comes '#### Cost diagnostics (safe to skip)'. The reminder sizing sits at the end of 5.1 under '#### Sizing the reminder test (used in 5.3)'. One gap: the criterion-3 prose now comes after the cost table and bootstrap but before the diagnostics, as requested. |
| R3-2 | yes | partially_resolved | The sensitivity loop and the counterfactual now use both flat rates. The table reports per-night savings at x3/x4/x6 (logistic 33–36%, boosting 10–16%). The share of saving from better forecasts against the per-night rate is shown (about -6% at 3:1 and -17% at 4:1). However, the takeaway line says 'none of it' for 3:1–4:1, which is correct, but the 5.1 'Where the saving comes from' bullet still says 'So most of the saving comes from better forecasts', which is true only against the per-booking rate. The logistic regression forecast share is not reported. |
| R3-3 | yes | resolved | 6.2: 'City July is the over-prediction risk 5.1 warned about: logistic regression ran 7.1 points too high... nightly ranges held on only 65%... The monthly per-hotel, per-lead-band adjustment in 5.3 is meant to catch exactly this drift... only the city would go back to the flat rate'. 5.3 now says 'hotel by hotel'. |
| R3-4 | yes | resolved | 5.3: 'both flat-rate levels (per booking and per night)'. 6.1 step 4: 'four model and flat-rate levels per night'. Step 5 is consistent. 'Go / no-go' is step 8. The app text says 'both flat-rate levels (per booking and per night)'. |
| R3-5 | yes | declined_justified | Check 3 now loops over logistic, boosting and both flat rates, using meta['flat_rate'], meta['flat_rate_recent_nights'] and the saved variance factors. All four print True. REPO_RAW is still unpinned, with the reason that the pushed commit lacks cost_model.py and features.py. This is plausible, but the notebook text never records it. 5.1 does mention that a later change on main could change the results. |

## New problems introduced by the revision

- Robustness bullet in 5.1 says 'Boosting's falls to 10–16% (28–33%)', and the 'Where the saving comes from' bullet directly below still concludes 'most of the saving comes from better forecasts', which contradicts the diagnostics (none of it against the per-night rate at 3:1–4:1).
- The scorecard, 5.3 option D ('cut the cost by 19–36% against a fair flat rate') and the 6.3 summary still quote boosting's 19–25% without the caveat that this relies on narrower ranges and drops to 10–16% under a common widening factor.
- model_meta.json is said to store unrounded flat rates, but the visible notebook cell only changes the code (rounding was removed); the claim is not itself checkable in the text. The REPO_RAW pin reason appears only in the changes table, not in the notebook.
- The Cost diagnostics text says logistic 'saving doesn't depend on the factor' while the table shows a 33–36% range. This is a minor overstatement.
