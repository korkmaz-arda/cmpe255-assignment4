# Changes after round 2 critique: SEMMA · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | The summary now leads with the cutoff-free ranking result (AUC 0.83 against 0.64), then gives the KS cutoff (81% caught, 31% false alarms against 16%) and the default (indicative: 64% caught, about the same false alarms, 15.7% against 16.1%). | Summary |
| R2-2 | major | Fixed | 6.2 now gives both cutoffs, marks the default figures as indicative, and replaces 'carry over' with the 5.4 finding: ranking and calibration hold, the share flagged drifted, so it is re-checked each season. | 6.2 |
| R2-3 | major | Fixed | Added an alignment check (each lag equals the same station's reading on the day before: True), single-input AUCs for the nine lags, and a full six-setting grid with the selection rule (31 leaves). The gain is now +0.004 (−0.000 to +0.008); not deployed, named as the first candidate for the next version. The lags hold no rainfall or evaporation, so the multi-day masking doesn't apply. | 4.6 code + text; 5.5 |
| R2-4 | minor | Fixed | The morning logistic regression and network now use linear=True. imputed_inputs drops a 9 am parent only when its difference is among the inputs, so on the 9 am inputs only the reference station applies. Results updated (logistic 0.814, network 0.842). | 3.6 code; 4.6; 5.1 |
| R2-5 | minor | Fixed | The morning network was refitted with seeds 1–3: mean 0.8412 (0.8406–0.8418), just below boosting's 0.8417; reported in 4.6. | 4.6 code + text |
| R2-6 | minor | Fixed | Now 'about the same false-alarm rate (15.7% against 16.1%, a single figure with no range, at a cutoff chosen with test knowledge)'; the 'any cost ratio' claim is removed. | 5.4 |
| R2-7 | minor | Fixed | The script now adds a warning_confidence column ('low' when the previous day is missing), and 5.5 and 6.2 say such warnings can be set aside. | score_rain.py; 5.5; 6.2 |
| R2-8 | minor | Fixed | 3.5 now says yesterday's afternoon readings are known by 9 am and are tested in 4.6; 5.5 gives the lag result. | 3.5; 5.5 |
| R2-9 | major | Partially fixed | Added a reading guide at the start of step 4 telling readers of the deployed model they can skip 4.2–4.5 to 4.6. Collapsing the full-model outputs into one summary table was not done, because each family's table is the SEMMA Model-node output for that family. | 4.1 |
| R2-10 | minor | Fixed | Now 'Two kinds of model are built, because the 3 pm and end-of-day readings fall inside the target window (1.1).' | 4.1 |
