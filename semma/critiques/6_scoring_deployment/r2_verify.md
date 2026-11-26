# Verification: SEMMA · 6. Scoring and Deployment, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:44 UTC · cost $0.05 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> R1-1, R1-2, R1-6 and R1-7 are resolved. R1-3, R1-4, R1-5 and R1-8 are only partly fixed. The remote files are still unpinned and the hash is never verified. The cutoff logic after the refit is not argued in the text. Calibration numbers are not shown. Jargon glosses are incomplete. The example numbers changed silently, and the new text adds a few unverifiable claims.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | "Darwin's last row (25 June) has no recorded outcome. That is the real use case: scoring a day whose tomorrow is still unknown." The table shows only Darwin NaN. |
| R1-2 | yes | resolved | The script is printed with print(script.read_text()). Its docstring and the 'Input rules' list give the columns, missing values, previous-day need and unseen-station behaviour. The cutoff comes from meta["cutoff"]. |
| R1-3 | yes | partially_resolved | The meta now holds semma_prep_sha256 and the python/sklearn/numpy/pandas/joblib versions. REPO_RAW is still unpinned and score_rain.py is still fetched remotely. The scorer never checks the hash: score() only reads meta["cutoff"]. The author's reason that a commit can't be pinned before it exists is weak. A tag or hash could be added at release. The text says only 'A future scorer can check'. hashlib is also not imported in the cell (it may be imported earlier). |
| R1-4 | yes | partially_resolved | The text states 'The fit on 2008–2015 (training + validation)' and gives the reason the test period was kept out. It also names the 2016-17 refit as the first step of retraining. It never explains why the KS cutoff chosen on 2015 still applies after refitting on that year (the author's table cites 'test calibration', which is not in the text). The meta line 'refit on ... (training + validation)' conflicts with the cutoff being chosen on the validation year. The trained_on window 'Nov 2007' vs '2008–2015' is inconsistent. |
| R1-5 | yes | partially_resolved | The meta stores test_mean_predicted_vs_actual, and the text says the meta records 'the test AUC and calibration'. The notebook never shows the numbers (22.5% vs 22.9% are in the table only). The column is still named rain_probability. No reliability or Brier result is cited, and the 0.16 cutoff versus the base rate is not explained. |
| R1-6 | yes | resolved | The output has RainToday and persistence_warning columns. The text covers the cutoff trade-offs ('0.16: catch most rain; 0.37: the same volume as persistence...; 0.5: few false alarms') and a Melbourne 24 June persistence example. The upkeep section says 'Each season, re-check AUC, KS and calibration' and 'Refit once a year, or sooner if the AUC drops by more than 0.02'. |
| R1-7 | yes | resolved | The parity check uses scored.merge(ref[...], on=["Date","Location"]). The reload check uses predict_proba(test[INPUTS]) on all 25,974 test rows. |
| R1-8 | yes | partially_resolved | 'Perth on 23 June (30%)' is added, and the pipeline is glossed as '(preparation steps and model together)'. The cutoff is still not defined as the score above which a warning is issued. KS and joblib are unexplained, and new jargon ('persistence', 'calibration', 'SHA-256 fingerprint') is unglossed. |

## New problems introduced by the revision

- The example numbers changed (Melbourne 44%→56%, Darwin 0.0084→0.0026, and others) with no explanation. The champion or its fit apparently changed between versions, and the model size went from 1.0 to 2.0 MB. The 'deployed_fit' text now says refit on train+validation, so the cutoff is no longer clearly out-of-sample.
- The text claims 'A future scorer can check it runs with the same preparation code and library versions', but score_rain.py does no such check.
- The new text mentions 'the rattle package's later years' as a check dataset without any explanation or reference.
- The script docstring refers to 'notebook 3' and '5.1', which readers of this section cannot resolve. The cutoff 0.37 'same volume as persistence' is asserted without evidence in this section.
- The sentence 'Two false alarms ... Perth on 23 June (30%) and Sydney on 23 June (21%). Both would be silent at ... 0.37' is plausible against the table, but Melbourne 24 June 14% and Sydney 21% are not tied to any shown precision result.
