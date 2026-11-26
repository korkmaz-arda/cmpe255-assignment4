# Verification: SEMMA · 1. Sample, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:43 UTC · cost $0.08 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Most issues are resolved in the text: the target restatement, the missing-target causes, El Niño, the MD5 assert, the roles, the transposed head and the persistence numbers. R1-4 is only partial: the 9 code is labelled in the roles table, but the section has no count and no Modify treatment. There are a few small new gaps: an uncomputed 1% figure and a loose \"no period favoured\" claim.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | Target restated: "More than 1 mm in the 24 h from 9 am today to 9 am tomorrow"; text says 3 pm inputs "fall inside that window" and the model is "partly a 'nowcast'"; use case now "by mid-afternoon about tonight and the next morning"; morning-only model committed to 4.6 and 5.4. The morning model is only promised, not shown here, which is acceptable for a Sample section. |
| R1-2 | yes | resolved | The code splits causes: {"next day's rain reading missing": 3251, last day: 8, next date missing: 8} and gives counts by year. The claim is reworded to "Almost all (3,251) have a next day on record but no rain reading". The by-station spread and the check against missing Rainfall are not shown, and the by-year figures are not tied to partitions. "Spread over all years... doesn't favour any period" is a loose reading, since 2015 has 654 against 24 in 2008. Minor gaps. |
| R1-3 | yes | resolved | "in line with the strong 2015–16 El Niño... tuning results rest on a single, somewhat atypical year, and 5.4 checks the test period year by year." This covers the cause, the single-year caveat and the Assess commitment. The year-by-year check is on the test period, not a rolling-origin check on validation, but it is acceptable. |
| R1-4 | yes | partially_resolved | The roles table now says "ordinal (0-8)... 9 = sky obscured". This section never counts the 9 values or says how Modify treats them. The 'set to missing' handling and the count of 3 appear only in the author's table, not in the text. |
| R1-5 | yes | resolved | The code runs hashlib.md5 and `assert md5 == "a65cf8b8719b1a65db4f361eeec18457"`, and the output prints the MD5. The check runs only if DATA_PATH exists, so the URL fallback is not verified. This is a small gap. |
| R1-6 | yes | resolved | Date has role "time ID". RainToday is "input (redundant)" with "Exactly Rainfall > 1 mm; kept as the persistence signal". The text calls them a "known redundant pair". It does not mention that screening in 2.5 handles the pair, which is minor. |
| R1-7 | yes | resolved | df.head(3).T is shown. The text glosses interval, nominal, ordinal, the MD5 ("a fingerprint of its contents") and the Class A pan ("standard open water pan"). |
| R1-8 | yes | resolved | Output: "Persistence on training: accuracy 76.1%; catches 46.2%... false alarm on 15.2%... 'Always dry' 77.5%". The text says a missing RainToday counts as dry and puts the share at 1%. That 1% figure is not computed in the code. |

## New problems introduced by the revision

- The "missing RainToday (1%)" figure is not produced by any code or output.
- The 9 = sky obscured values are only labelled in the roles table. There is no count and no Modify handling in the section, although the author's table cites "3 cases" and "set to missing".
- The by-year counts show 2015 with 654 rows without a target against 24 to 485 in other years. "Doesn't favour any period" is loosely worded, and the 2015 row falls in the validation partition. No spread by station or partition is shown.
- The "Always dry" baseline beats persistence on accuracy. The text handles this well, but the Who-would-use-this paragraph still says "the bar to beat is persistence" without noting that always-dry is the higher accuracy bar. The inconsistency is small.
- The MD5 value is shown in full in the assert, while the prose says to see data/README.md. This is harmless.
- The new text cites 4.6 and 5.4 for the morning model and the year-by-year check. These forward commitments cannot be verified from this section.
