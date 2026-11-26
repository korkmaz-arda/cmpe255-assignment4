# Verification: SEMMA · 2. Explore, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:43 UTC · cost $0.10 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Most issues are resolved. R1-1 is only partial because there is no permutation or null baseline and the folds are by year only. R1-2 is mostly done, with a minor count ambiguity. New problems are minor: an unsupported Evaporation skew of 1.1, a questionable cross-reference to 1.1, and an overstated missingness claim.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | partially_resolved | Out-of-fold by year and a 'days with a value only' column added (Sunshine 0.712 vs 0.798). But no permutation baseline. The text says 'All but month alone score clearly above 0.5' without a null reference. Folds are by year, not by station. Missing is still its own band in column 1. |
| R1-2 | yes | partially_resolved | Okta table added (0.8% at 0 to 59.1% at 8) and the text says 'More cloud means more rain, steadily'. Cloud 9 is flagged and set to missing in 3.3. But the text says '3 cases' when the code shows Cloud3pm has 1 day with 9 and Cloud9am has 2 (together 3 across two columns). Also the rain-rate-per-okta output for 9 (0.0%, n=1) is fine, but the 'Cloud3pm 3.8% lowest-band' stat was dropped, so that is OK. |
| R1-3 | yes | resolved | Code computes the share right after a missing day: 'Evaporation > 50: 30 days, 100% ... (all days: 3%)'. Text: 'Modify sets every Evaporation value that follows a missing day to missing (2,902 values)'. Rainfall: 13% vs 1%, kept; Coffs Harbour floods and Cyclone Yasi cited. |
| R1-4 | yes | resolved | 'Persistence is beaten on its own. RainToday scores 0.65, so afternoon humidity alone (0.79) already ranks days far better. Beating persistence is realistic; the question is by how much.' 'weak' is replaced by 'real' in 2.2. |
| R1-5 | yes | resolved | 'For 84% of missing 9 am directions the wind speed is 0'. Present vs missing rain rates are printed (Sunshine 22.8 vs 22.1). Calm coding is deferred to 3.3. |
| R1-6 | yes | resolved | 'The chosen models tolerate redundancy... individual coefficients within a cluster aren't read on their own (4.2). ... one representative per cluster (Temp3pm, Pressure3pm) is the fallback.' |
| R1-7 | yes | resolved | Month and station x month rows were added to the table. Drop-first list: 'Temp9am, MinTemp and one of the two pressures'. 'RainToday and Rainfall are redundant (1.1), and both are kept on purpose.' |
| R1-8 | yes | resolved | AUC is defined ('the chance that a randomly chosen rainy-tomorrow day gets a higher score...'), and band as tenths of the days. Figures have suptitle takeaways. The wind-direction table has no caption, which is minor. |

## New problems introduced by the revision

- Text claims Evaporation skew is 1.1 'once multi-day totals are removed in 3', but no output shows this. The table still shows skew 3.1. It is unsupported by the shown output.
- The 'RainToday and Rainfall are redundant (1.1)' pointer is wrong. Section 1.1 is not shown here, and the redundancy is never demonstrated in 2.5.
- Missingness 'carries no rain signal' is claimed from four variables with present/missing rates. But the screening table shows Sunshine 0.712 vs 0.798 and Cloud3pm 0.703 vs 0.771. Missing as its own band loses AUC, which is consistent with weak signal, but 'filling in values won't smuggle in information' is a stretch. Also there is no check by station.
- Text says Evaporation 'follows a missing day' for 100% of >50 mm days, yet 2,902 values are set to missing in total. That number is not derived in this section, so it is unverifiable here.
- The code in the AUC function sets screen.loc['month'] and 'station x month' with the same value in both columns. Fine, but the Location and station x month encodings are fitted per year-fold, so station x month has 49x12 levels. This is more prone to noise and was not discussed.
- Persistence is described as 'beaten on its own' on a single-input AUC. The comparison is of ranking, not precision (47% precision is dropped). It is mildly overstated.
- Cloud text says '3 cases' for code 9 in the changes table, while the okta table shows n=1 for Cloud3pm. This is consistent only when the two columns are summed; the text 'occurs 3 times' is OK.
