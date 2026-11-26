# Verification: SEMMA · 2. Explore, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:15 UTC · cost $0.13 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> R3-1, R3-2, R3-4, R3-6 and R3-7 are resolved in the new text. R3-3 and R3-5 are only partly verifiable: the raw-RainToday rule is stated in the text, but the 2.5 code still reads train['RainToday'], and the 100% match check now sits only in section 1.1. A few minor wording and consistency problems were introduced.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | single_auc now computes AUC within each held-out year and averages weighted by days; shuffled row 0.495; text: "with no signal it scores 0.495, as it should". Table values changed and text updated. |
| R3-2 | yes | resolved | Random tie-breaker, top set sized round(flag_rate*n); prints "persistence 22.21%, most humid afternoons 22.21%"; results updated to 55.5%/54.8%. |
| R3-3 | yes | partially_resolved | 2.5 states "Persistence uses `RainToday` as published... applies the rule as a forecaster would, to the raw reading. The masking... applies only to model inputs." But the RainToday_raw code lives in other sections (not shown); the RainToday screening row in 2.5 still uses the column that Modify will mask, and this isn't addressed here. The 2.5 code still reads train['RainToday'], with no visible RainToday_raw. |
| R3-4 | yes | resolved | Table by gap length added (evaporation 1.22/2.10/2.59x; rainfall 1.75/3.89/3.44x); "Why mask rather than divide by the gap length?" bullet; "A missing day here means no reading the day before: either the row exists with the value blank, or the date is absent." The rival 'stormy weather' explanation is not explicitly discussed, but the dose-response supports the conclusion. |
| R3-5 | yes | partially_resolved | Text now says "(see section 1.1)", which fixes the reference. The check is not repeated in this section, and the author relies on section 1.1 printing a 100% match. That is not verifiable here. |
| R3-6 | yes | resolved | Within-station weighted differences are printed: Cloud3pm −12.3 (28 of 34), Sunshine −0.8 (14 of 29). Text: "most of the pooled gap was the station... only the cloud flag clearly adds information beyond the station." |
| R3-7 | yes | resolved | "skew (how lopsided the distribution is; 0 = symmetric)"; "Regularised regression (penalised, so that correlated inputs share weight instead of competing)"; the import in 2.5 is removed (moved to 4.1, as claimed). |

## New problems introduced by the revision

- Cloud9am is omitted from the within-station gap check and the text, although it is a flagged variable. This is minor.
- The shortlist text says "All score above the shuffled reference", but month (0.529) and Temp9am (0.530) are only 0.03 above 0.495. The previous 'clearly above' wording was dropped, so this is acceptable but weak. It also conflicts with 'Temp9am is the first to drop'.
- The new gap table counts the previous missing reading as the 'day before' only via date gaps among recorded rows. The 'skipped' calculation uses only recorded rows, so a blank-valued row after a recorded one counts as skipped days. This is consistent, but it differs from the prev_gap definition used in the earlier block, whose figures (1,906 and 1,120) are in the same bullet list, so the two measures are mixed.
- The sentence "The other 'filled' flags in Modify are kept because they cost little" is a weak justification. Evaporation shows +3.6 points, which the text calls 'no consistent pattern' (9 of 30 lower), and the +3.6 is not tested.
- The Rainfall gap-length steps are non-monotone (3.89 then 3.44), and the text explains this only as 'rougher'.
