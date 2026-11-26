# Verification: SEMMA · 1. Sample, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 07:00 UTC · cost $0.09 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Fixed: R2-3, R2-4, R2-6, R2-7, R2-8, R2-9. Partial: R2-1 (the known-by column is added and the morning model chosen, but no explicit 9 am variable list), R2-2 (by-year and by-station rates are shown, but no check of rain after a missing reading, no by-partition view, and no flag for multi-day totals), R2-5 (no validation/test persistence numbers). New issues: the roles table's 'mixed' level loses detail, the 'Melbourne gap' claim is unsupported, and the framing of the deployed model changes."

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | partially_resolved | A 'known by' column is added (MaxTemp, Sunshine, WindGust* = 'midnight tonight'), and the morning model is defined as the deployed model. But the 9 am-only set is not listed explicitly as a variable list. Roles lump 'Evaporation' and MinTemp as 9 am without any code that builds the set. Evaporation is 'in the 24 h to 9 am' (fine). Also the text says 'a model using all inputs can only run after midnight' while 3 pm readings are known at 3 pm, so the full model's decision time is stated roughly. The claim that the notebook keeps the 'standard flow' full model as reference is OK. The explicit 9 am-only list for 4.6/5.4 is still missing from this section. |
| R2-2 | yes | partially_resolved | Code prints the share without a target by year (1.1–3.7%) and by station (0.0–23.7%, Melbourne), and the claim is reworded. Still missing: the comparison of the rain rate after a missing reading with the overall rate, the by-partition breakdown, and the flag for multi-day totals for Explore. 'Melbourne, which has a long gap in 2015' is asserted with no code. 'Doesn't change the overall rain rate much' is also unsupported. |
| R2-3 | yes | resolved | Code prints 'Cloud code 9 ... {'Cloud9am': 2, 'Cloud3pm': 1} -> set to missing in Modify (3.3)'. The text says 'occurs 3 times, and is set to missing in Modify'. |
| R2-4 | yes | resolved | Prints 'RainToday missing on 1.0% of training days (counted as 'no rain' by persistence)' from train['RainToday'].isna().mean(). |
| R2-5 | yes | partially_resolved | States persistence is 'a single point on a ROC curve' with 46.2%, 15.2%, AUC 0.655, and 'A model beats it if it catches more rain at the same false-alarm rate'. The same three numbers for validation and test are not reported, which the fix asked for. The 'beats' rule is also loose, because a curve must pass above the point. |
| R2-6 | yes | resolved | raw_bytes = DATA_PATH.read_bytes() if exists else urllib.request.urlopen(source).read(); md5 computed on raw_bytes and asserted in both cases. |
| R2-7 | yes | resolved | Prints the station share differences 'validation 2.0 points, test 1.4 points', and cites 'The Bureau's Annual Climate Statement 2015' for El Niño. The citation has no link or detail, but it names a source. |
| R2-8 | yes | resolved | The wide df.head() cell is gone; only df.head(3).T remains. |
| R2-9 | yes | resolved | 'SEMMA's ranking measures are used: ROC/AUC, Gini, KS and lift, all of which ask how well rainy days are ranked above dry ones.' |

## New problems introduced by the revision

- The cloud-9 count is 3 but nothing shows the 3 are outside the 3 pm/9 am code lists elsewhere; minor. More important: the cell prints the 9 count after the fact, yet the roles table level 'mixed' hides the measurement levels (nominal wind direction, ordinal cloud) that the old table gave per variable, a regression in the Input Data role table.
- Redefining the deployed model to the morning model changes the case's headline claim; the section says the full model 'can only run after midnight', which conflicts with the earlier 'cutoff by mid-afternoon' framing and with 3 pm readings being known at 3 pm. The 'full model' is called 'the standard SEMMA flow' without support.
- The code imports roc_auc_score under the alias roc_auc_score_simple, an odd name. The persistence AUC of 0.655 is computed from a binary prediction, which is fine, but the AUC is only shown on training.
- The claim 'Melbourne ... has a long gap in 2015' and 'doesn't change the overall rain rate much' have no supporting code or output.
- The 'Station mix' sentence says 'no station's share ... differs by more than 2.0 points' without naming the stations. The 2.0-point threshold is not judged against a stated criterion, so 'close to training' is asserted, not tested.
- Forward references (3.3, 4.6, 5.3, 5.4, step 6) are used to justify claims in this section, and those sections are not visible here.
