# Verification: SEMMA · 6. Scoring and Deployment, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:16 UTC · cost $0.11 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> The blocking cutoff issue and the main soundness and evidence issues (R3-1 to R3-6, R3-8, R3-9) are fixed in the text and the rerun outputs. R3-7 is only partly fixed: the model is now hashed, but the script is not and the exists() guard stays. R3-10 is partly fixed: KS is still unglossed and the window wording differs slightly. New minor problems are the docstring's 0.33 against the 0.32 default, undefined variables in the 6.2 code, and the thin basis for the refit threshold.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | meta "cutoff": round(DEFAULT_CUTOFF, 4) with rule "issues as many warnings as persistence did"; "cutoff_ks" kept; score(raw, cutoff=None) uses meta["cutoff"]; --cutoff argument added. Melbourne 0.324 >= 0.3218 gives warning 1; the example was rerun. The docstring usage still shows "[--cutoff 0.33]" (minor). |
| R3-2 | yes | resolved | Usage is now yesterday_and_today.csv. "Send yesterday's and today's rows... This is required for normal use, not optional." The script adds previous_day_in_file and warns. The with/without table shows Sydney 0.072 vs 0.152, and the stated 0.04–0.08 matches it. The script still outputs every row rather than only the latest day, which is acceptable. |
| R3-3 | yes | resolved | The example takes tail(4) and reports the last 3. Persistence takes RainToday from the raw example ("as published (before any masking)"). The tally was recomputed (model 1/1/1, persistence 0/1/2) and matches the table. |
| R3-4 | yes | resolved | Prints "test AUC 0.834; mean predicted vs actual [0.234, 0.229]" and the six-row test_cutoffs table (0.32, 0.191, 0.50, full model, persistence, always dry). Adds the carry-over argument: "probabilities stay calibrated... test period's own KS cutoff (0.218) is close to the validation one (0.191)". The 'fewer false alarms' claim is marginal (15.7 vs 16.1). |
| R3-5 | yes | resolved | REFIT_DROP = max(0.02, 2*changes.max()); the printed changes are [0.009, 0.001]; the text says "twice the largest year-to-year change seen so far (0.009...), rounded up to 0.02". The basis is stated but thin: only 2 changes, one of them in the test period. The code uses a 0.02 floor, not rounding. |
| R3-6 | yes | resolved | "What changed from earlier drafts. Earlier drafts deployed the full model with the 3 pm readings (test AUC about 0.89, 2 MB). This version deploys the morning model (test AUC 0.834), so its scores and file size differ." |
| R3-7 | yes | partially_resolved | model_sha256 is stored and checked in score(). But score_rain.py is not hashed, the `if not script.exists()` guard remains, and REPO_RAW is unpinned. A stale local script can still be printed and run. The Colab reason does not justify the exists() guard. |
| R3-8 | yes | resolved | "the deployed model loses 0.056 AUC against the full 3 pm model, but still beats persistence... catches 64% of rainy days against 44%"; the table supports it (63.6 vs 44.3). |
| R3-9 | yes | resolved | UNUSED constant with comment: "add_features expects the full raw schema; these afternoon and end-of-day columns are not used by the morning model." |
| R3-10 | yes | partially_resolved | AUC, calibration, SHA-256 and joblib are glossed, and section names replace numbers. KS ("KS cutoff", "KS alternative") and persistence (outside the docstring) have no gloss in this part. The window is "Nov 2007 - Dec 2015" in meta vs "November 2007 – December 2015" in the text, which is the same dates but a different form. |

## New problems introduced by the revision

- The docstring usage shows "--cutoff 0.33" but the default is 0.32 (0.3218). The text still calls it "persistence's volume", yet on the test period the default flags 26.6% of days vs persistence's 22.6%, which may confuse readers.
- The 6.2 code uses names not defined in this section (AUC_BY_YEAR, DEFAULT_CUTOFF, KS_CUTOFF, TEST_KS) and reads test_cutoffs.csv, which this section never writes. The section cannot be run or checked standalone.
- The refit threshold is described as "rounded up to 0.02", but the code is max(0.02, 2*max change), a floor. 2*0.009 = 0.018, so the 0.02 comes from the floor. The basis is only two year-to-year changes, one involving the test period.
- The "Scored 16 station-days; 4 rain warnings" line counts the 4 first-day rows, but the displayed and tallied 12 rows contain only 2 warnings. The mismatch is not explained.
- The script scores and returns yesterday's rows too, not only the latest day per station. Users must filter them themselves.
