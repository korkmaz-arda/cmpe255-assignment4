# Verification: SEMMA · Whole notebook, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:39 UTC · cost $0.61 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most items are fixed (R2-1, 2, 4, 5, 6, 7, 8, 10). R2-3 is only partly done: the alignment check covers one lag, and add_lags is still not shown. R2-9 (length) is not addressed. The author added only a reading-guide sentence, and the notebook grew.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | Summary leads with 'whatever false-alarm rate one accepts: ... AUC is 0.83, against 0.64', then KS cutoff '81% ... 31% false alarms against 16%', then default 'indicative ... about the same false-alarm rate (15.7% against 16.1%)'. |
| R2-2 | yes | resolved | 6.2 now: 'at the KS cutoff it catches 81% ... (31% vs 16%), and at the default cutoff 64% with about the same false-alarm rate. The default figures are indicative... ranking and calibration hold... share of days flagged drifted... re-checked each season.' |
| R2-3 | yes | partially_resolved | Added alignment check (only for Humidity3pm_yday, not all lags, and code not shown for add_lags), single-input AUCs for nine lags, six-setting grid with selection rule (31 leaves), gain +0.0038. Masking claim: lags hold no rainfall/evaporation, valid. But the check covers one lag and add_lags still not shown; text says 'each lag is the same station's reading' overclaiming. Also 4.6 text says +0.004 (−0.000 to +0.008) while 5.5 says 'about 0.004' fine. Missing-lag handling reported as 96% on record only. |
| R2-4 | yes | resolved | morning_types logistic and network use imputed_inputs(numeric=sp.MORNING, linear=True); imputed_inputs now drops only parents whose difference is in numeric; results updated (logistic 0.8139, network 0.8419); 5.1 rows updated; text 'use the same linear-safe preparation'. |
| R2-5 | yes | resolved | 'Morning network over 3 more seeds: mean 0.8412, range 0.8406-0.8418; morning boosting 0.8417' and text 'just below boosting's 0.8417. So boosting is kept: it is at least as good'. |
| R2-6 | yes | resolved | 5.4: 'about the same false-alarm rate (15.7% ... against 16.1%, a single figure with no range, at a cutoff chosen with test knowledge)'; 'any cost ratio' removed. |
| R2-7 | yes | resolved | Script adds warning_confidence ('low' when no previous day); example output shows the column; 5.5 and 6.2 say such warnings can be set aside. Warning still issued, but flagged, which is an acceptable control. |
| R2-8 | yes | resolved | 3.5: 'Yesterday's afternoon and end-of-day readings... are known by 9 am today; 4.6 tests whether they help.' 5.5: 'Yesterday's readings are not used... added about 0.004 AUC ... range just touching zero'. |
| R2-9 | yes | declined_unjustified | Only a 'Reading guide' sentence was added at 4.1. Full-model tuning tables, 4.6 and 5.3 bullets not trimmed, target restated still in many places; notebook grew (new lag grid, alignment check, seeds). The reason (each table is the SEMMA Model-node output) does not address the critic's point that a collapsed summary could keep code order. Author's own label was 'Partially fixed' but only a pointer was added. |
| R2-10 | yes | resolved | 4.1: 'Two kinds of model are built, because the 3 pm and end-of-day readings fall inside the target window (1.1).' |

## New problems introduced by the revision

- 4.6 alignment check verifies only Humidity3pm_yday, yet the text states 'A check confirms each lag is the same station's reading from the day before'; overclaim, and add_lags remains unshown.
- The 4.6 'Reading guide' claims 4.6 'reuses those settings for the 9 am inputs', but the deployed morning boosting is tuned on its own grid (15 leaves), not reused.
- The 3.6 imputed_inputs change (parents-only drop) leaves the change-log row 'Drop for linear models ... 4' unchanged; for morning inputs fewer columns are dropped, which is not stated in 3.5/3.6.
- The 5.1 summary text 'Boosting is kept ... ahead of the network's average over four seeds' is fine, but the morning boosting vs network is now a −0.000 'tie' and the 4.6 text justifies by 'at least as good' while the seed mean is 0.0005 lower; marginal.
- 5.5 'Rows without yesterday' says warnings 'can be set aside' while the script still emits rain_warning=1 (NewStation example warns with confidence low); control is advisory only.
