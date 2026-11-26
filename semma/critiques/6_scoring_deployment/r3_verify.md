# Verification: SEMMA · 6. Scoring and Deployment, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 08:38 UTC · cost $0.07 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> The morning-model switch fixes the timing issue (R2-3), the column check and robustness demo work (R2-5), and the tally is added (R2-7). The hash check is added, but the release-tag pinning and exists() guard remain (R2-2). The evidence for R2-1, R2-4 and R2-6 is mostly deferred to 5.4 or claimed but not shown in 6.1. The text says the default cutoff is 0.33, but the script uses meta['cutoff'], which is the KS cutoff. Glossary and window-consistency fixes are only partial.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | partially_resolved | 6.2 only says 'the KS cutoff drifted between 2015 and 2016–17 (5.4)' and defaults to 0.33. The test-period KS cutoff (0.227) and the test TPR/FPR are not shown in 6.1/6.2; they are deferred to 5.4, which is not in this section. The meta still says cutoff 'maximises KS on the 2015 validation year' for a model refit on 2015, so the in-sample mismatch remains. The default is now the 0.33 volume-matched cutoff, but the script scores with meta['cutoff'], and meta['cutoff'] is still CUTOFF (the KS cutoff 0.165), not 0.33. The text and the script disagree. |
| R2-2 | yes | partially_resolved | score() now hashes semma_prep.py, raises RuntimeError on a mismatch, and warns on a sklearn mismatch. REQUIRED columns are checked. Still open: REPO_RAW is unpinned, and the `if not script.exists()` shortcut remains. The author said this was 'Partially fixed' and gave a reason for the pinning. |
| R2-3 | yes | resolved | The morning model is deployed. Meta: 'all inputs are known by 9 am today'. The docstring says it 'can be run each morning before the window it predicts'. This removes the 3 pm timing problem. |
| R2-4 | yes | partially_resolved | The text says 'Test AUC and calibration (23.3% vs 22.9%) are stated in 6.1', but 6.1 prints neither the AUC nor the calibration. They are only written to meta. The three-cutoff table and the persistence comparison are deferred to 5.4. The 0.02 AUC trigger still has no stated basis. |
| R2-5 | yes | resolved | A column check raises 'input is missing columns'. The odd_input demo scores NewStation and a row with three NaNs: 'Scored 2 station-days'. The second row has a previous day, though, so 'no previous day' is not exercised. |
| R2-6 | yes | partially_resolved | The text says 'Export: the morning model' and that the fit uses training + validation. It does not say that example scores changed from the earlier version, and it does not say whether the test AUC changed. The author's table says 6.1 explains why the example scores differ, but 6.1 does not say this. |
| R2-7 | yes | resolved | A tally table is given. 'That shows the mechanics only. The real comparison is the test-period table in 5.4.' |
| R2-8 | yes | partially_resolved | Cutoff is defined ('the probability at or above which a warning is issued'). Persistence and calibration are not glossed in this section. SHA-256 and joblib are still unglossed. The docstring now says 'notebook 2.4' and '5.1', which are section numbers, not names. |
| R2-9 | yes | partially_resolved | '2008–2015 (training + validation; the same window everywhere)'. The rattle reference is removed. The meta still says 'Nov 2007 - Dec 2015', so the two wordings differ. The BoM site is not named in this section, although the author's table says it is. |

## New problems introduced by the revision

- The cutoff in the script and in the text disagree. The Use and upkeep section says 'The default warning uses the cutoff that matches persistence's volume (0.33)', but score() uses meta['cutoff'] = CUTOFF, the KS cutoff (0.165 per the author's table). The 0.33 value is saved as cutoff_same_volume_as_persistence and the script never reads it. The script docstring says warnings use 'the cutoff chosen in the notebook, 5.1'.
- The example output shows RainToday NaN for 2017-06-23. The first row of each station has no previous day, so RainToday is blank in the data. The persistence rule then counts these rows as 0, which affects the tally (Melbourne 23 June counts as a persistence miss). This is not explained.
- The score_rain.py docstring says Rainfall is used by the morning model and refers to 'notebook 2.4'. The cross-references 1.1, 5.1 and 5.4 point to material that is not in this section. The claims about 0.227, 0.33 and 23.3% vs 22.9% cannot be checked here.
- The script builds a `full` frame with sorted columns and dummy 3 pm columns just to satisfy sp.add_features. This is unexplained, brittle code.
- The odd-row demo has one row with a new station and another row, Darwin, whose NaNs are in a different place from the one described. The 'no previous day' case is not clearly shown.
