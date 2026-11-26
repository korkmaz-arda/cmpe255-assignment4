# Verification: CRISP-DM · 3. Data Preparation, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 04:55 UTC · cost $0.09 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Five of seven issues are resolved: R1-3, R1-4, R1-5, R1-6, R1-7. The blocking R1-1 is only partly fixed. Scoring time is defined, but batch_size is still computed over the full dataset, and the evidence for its effect sits in 5.1. R1-2 is also partial, because the duplicate count is missing and the 4.3/4.4 references conflict. The revision also silently drops previous_cancellations from the inputs, and the 27,852 and 27,871 counts are left unreconciled.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | partially_resolved | New text: "The model therefore scores bookings at the end of the day they are made... a daily batch, with a revenue manager entering the block size for a single booking." Scoring time is now defined. But batch_size still counts all matching bookings in the full dataset, including ones entered later the same day. It is not cut off at scoring time in a way that matches how history is built. For a single booking, the block size is a manual entry. The ablation (0.0016 AUC) and the re-profiling by band are only cited from 5.1, not shown here. Also, day-end counts of blocks cancelling the same way are not tested for the deployed manual-entry case. |
| R1-2 | yes | partially_resolved | "95% of copy groups have a single outcome (2.4)"; "the time split keeps them together, and the random folds in 4.3/4.4 are drawn by block"; early stopping off. The 31,994 duplicate count claimed in the table is not in the section. The text gives "4.4" for folds, while the code comment says the trees are chosen "with the time-based folds (4.3)", which is inconsistent. The claim that the time split keeps copies together is not shown, because blocks are keyed on booking_date and so sit on one side. That part is plausible. |
| R1-3 | yes | resolved | Code prints excluded_train and excluded_val. Output: "training 322, validation 259". Text cites them. |
| R1-4 | yes | resolved | Cleaning report rows: "Non Refund cancels 99% \| 14,587 \| Kept as recorded \| 2.4: set at booking, but it marks tour-operator blocks. Tested without it in 5.1." and "Price may be revised later \| — \| Kept \| 2.4 found no clear leak. Tested without it in 5.1." Decisions and links are stated. |
| R1-5 | yes | resolved | "No synthetic or resampled records are created. The only generated records are the booking-night rows built in 3.4." Expected output line now names generated records. |
| R1-6 | yes | resolved | Data dictionary output for 18 inputs with type, range/levels, missing %. Separate counts: "91,358 in the three sets, plus 27,852 long-lead bookings that are only scored..." |
| R1-7 | yes | resolved | Code prints "Test bookings with 0 nights ... 93"; text: "the 93 that are missing from the nights are day-use bookings". "The validation-night table built here is used for the independence check in 5.1." |

## New problems introduced by the revision

- Input count changed from 19 to 18 by silently dropping previous_cancellations from inputs and moving it to the excluded table ("each measured in 5.1"). The change table doesn't mention this. It also removes a real predictor with no stated reason.
- Counts don't reconcile: 27,852 'not used for fitting' here against 27,871 in the 3.1 table. The 3.1 text says the table is before the 180 no-guest rows are removed, but the 3.5 line only says the two figures differ, with no reconciliation. 91,358 + 27,852 = 119,210 does hold.
- Cross-reference inconsistency: 3.3 says random folds are drawn by block in 4.4, but the 3.5 comment and text say trees are chosen with time-based folds in 4.3.
- The 3.1 code says 'excluded_train' counts bookings with arrival < cutoff and departure > cutoff, while the rule also excludes bookings arriving after the cutoff only if departure is beyond. Bookings arriving on or after the cutoff are not counted, which is fine for booking-before-cutoff stays, but this is subtle and unexplained.
- Missing % = 0.0 for adr in the fitting data, but the text says two prices were set to unknown. These two may be outside the fitting sets, but the sentence 'nothing is missing except the two prices' is then unsupported by the dictionary.
- Dictionary shows adults up to 55 and lead_time etc. without comment on outliers; the table is shown but no cleaning decision is stated. Minor.
- The 'display(summary)' call replaces the bare expression, which is fine, but the figures 31,994 duplicate rows claimed in the author's table never appear in the text.
