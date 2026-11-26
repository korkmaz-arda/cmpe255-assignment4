# Verification: SEMMA · 1. Sample, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:15 UTC · cost $0.10 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Seven of eight issues are resolved. R3-6 is only partly fixed: the MD5-checked bytes are now re-parsed, but the first cell still reads the file unchecked, and the morning-input list is not defined in code in this section. Minor wording slips remain, such as 'four stations' and '45 stations' applying only to validation.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | MaxTemp own row, known by '9 am tomorrow'; text: 'only complete at 9 am tomorrow, when the window is over... It describes the day rather than forecasting it'; 'The gap... measures how much hindsight is worth, not skill a forecaster could achieve.' |
| R3-2 | yes | resolved | Ratio table of top 5 stations, criterion 0.5-2, list of flagged stations (Katherine, Melbourne, Nhil, Uluru); text: 'Tuning on 2015 therefore says almost nothing about Melbourne, and slightly over-weights those three inland stations.' Minor: 'Four stations cross it' is true only for validation; the test list has three. |
| R3-3 | yes | resolved | Prints Melbourne 2015 missing-target counts by month (26-31); RainToday Yes 47.1% after a missing reading vs 22.4%; note to Explore 2.4 about multi-day totals. Overall rate is computed on RainToday while 22.4% is also the target rate; this is a small mismatch. |
| R3-4 | yes | resolved | persistence_row table for train, validation and test, with accuracy, hit rate, false-alarm rate, AUC, always-dry accuracy and RainToday missing; text discusses ranges across partitions. |
| R3-5 | yes | resolved | Roles table has a level column per variable or group: nominal (16 points), ordinal (0-8 oktas), interval; text says 'one per variable in the table'. |
| R3-6 | yes | partially_resolved | Single read of the bytes is fixed (df = pd.read_csv(io.BytesIO(raw_bytes)...)). However, the first cell still does pd.read_csv(source), so the file is still read earlier, from a separate download if URL fallback applies, and df is overwritten later. MORNING_INPUTS is not defined in code; the author says it is kept in semma_prep.py, and the table column derives it only in display. |
| R3-7 | yes | resolved | The 'standard SEMMA flow' clause is gone: 'The full model (reference) uses every input.' |
| R3-8 | yes | resolved | 'from sklearn.metrics import roc_auc_score' without alias; the 1.3 code is split into the partition/station-mix cell and a separate persistence cell. |

## New problems introduced by the revision

- The first cell still parses the file with pd.read_csv(source), before the MD5 check. The 'Rows: 145,460' and date and year outputs come from that unverified read. This contradicts the claim that the analysis reads exactly the checked bytes, and the file is downloaded twice under the URL fallback.
- Text says 'Four stations cross it' for the 0.5-2 criterion and then says Uluru, Nhil and Katherine are heavier 'in validation and test'. In the test column Melbourne is 0.80, so only three cross there. This is imprecise but not wrong.
- The text says 'The other 45 stations are within 0.5-2'. This holds only for validation; in test 46 stations are within the range.
- Text cross-references 'Explore (2.4)' and 'Modify masks such readings'. These are forward promises that cannot be checked here.
- The Melbourne text, 'so it has almost no validation year (1.3, 5.3)', gives bare cross-references that are unclear.
- The 'in the morning model?' column is computed from 'known by' with a rule (isin always / 9 am today) but the list is not stored as a reusable variable (MORNING_INPUTS), so downstream steps cannot import it from this section.
