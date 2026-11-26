# Changes after round 2 critique: SEMMA · 6. Scoring and Deployment

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | The deployed model (morning) uses the validation cutoffs; the test period's own KS cutoff (0.227) and the flagged-share drift are reported. The default is the volume-matched cutoff 0.33, which is more stable. | 5.4; 6.2; meta |
| R2-2 | major | Partially fixed | score_rain.py now checks the prep file's SHA-256 against the metadata and refuses to run if it differs, and warns on a scikit-learn mismatch. Pinning REPO_RAW to a release tag will follow once the repository is tagged. | score_rain.py; 6.1 |
| R2-3 | major | Fixed | Resolved by deploying the morning model: all its inputs are known by 9 am, before the window it predicts. The metadata records this. | 1.1; 6.1; meta |
| R2-4 | major | Fixed | 6.2 refers to the 5.4 test table, which now includes the deployed cutoffs (0.165, 0.33, 0.5) and persistence, with rates. Test AUC and calibration (23.3% vs 22.9%) are stated in 6.1. | 5.4; 6.1 |
| R2-5 | minor | Fixed | The script checks required columns. A demo scores an unseen station and a row with three gaps and no previous day. | score_rain.py; 6.2 |
| R2-6 | minor | Fixed | Stated that the deployed model is the morning model refit on training + validation, which is why the example scores differ from earlier versions. | 6.1 |
| R2-7 | minor | Fixed | Added the tally (model 2 hits, 2 false alarms, 0 misses; persistence 0, 1, 2) and said it only shows the mechanics. | 6.2 |
| R2-8 | minor | Fixed | Defined cutoff, persistence and calibration in place. | 6.1; 6.2 |
| R2-9 | minor | Fixed | One training window is used everywhere (2008–2015), and rattle is replaced by the BoM site. | 6.1; 5.5 |
