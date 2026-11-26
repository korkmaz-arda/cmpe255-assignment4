# Changes after round 3 critique: SEMMA · 6. Scoring and Deployment

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | blocking | Fixed | One default: meta['cutoff'] is the volume-matched cutoff (0.32); the KS cutoff is kept as cutoff_ks. The script has a --cutoff option and its docstring says how the default was set. | 6.1 code; score_rain.py |
| R3-2 | major | Fixed | Daily use now requires yesterday's and today's rows (yesterday_and_today.csv). The script marks rows without their previous day (previous_day_in_file) and warns. A new table scores each station's last day with and without yesterday (probabilities rise by 0.04–0.08 without it). Rows lacking a previous day are still scored rather than dropped, so a new station can be scored. | score_rain.py; 6.2 code + text |
| R3-3 | major | Fixed | The example uses four days per station and reports the last three, each with its previous day; persistence takes RainToday from the raw input. | 6.2 code + text |
| R3-4 | major | Fixed | 6.2 prints meta's test AUC and calibration and the saved test cutoff table (scoring/test_cutoffs.csv), and says why the cutoffs carry over (calibrated refit; test KS cutoff 0.218 vs 0.191). | 5.4, 6.2 code + text |
| R3-5 | minor | Fixed | The refit threshold is computed: twice the largest year-to-year AUC change (0.009), rounded up to 0.02, stored in meta. | 6.1 code; 6.2 text |
| R3-6 | minor | Fixed | 6.1 says this version deploys the morning model (test AUC 0.834) where earlier drafts deployed the 3 pm model (about 0.89, 2 MB). | 6.1 text |
| R3-7 | minor | Partially fixed | The model's SHA-256 is stored in meta and verified in score(). The download guard for the script is kept (needed in Colab), and REPO_RAW is not pinned to a tag because no release tag exists yet. | 6.1 code; score_rain.py |
| R3-8 | minor | Fixed | Added: the deployed model loses 0.056 AUC against the full model but catches 64% vs 44% of rainy days at the default cutoff. | 6.2 text |
| R3-9 | minor | Fixed | The script lists the unused afternoon columns in a named constant with a comment (add_features expects the full raw schema). | score_rain.py |
| R3-10 | minor | Fixed | Glossed AUC, calibration, SHA-256 fingerprint and joblib; section numbers replaced by section names in step 6 and the docstring; the window is written 'November 2007 – December 2015' in both meta and text. | 6.1, 6.2 text; score_rain.py |
