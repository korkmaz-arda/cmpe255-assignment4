# Verification: CRISP-DM · 5. Evaluation, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 05:31 UTC · cost $0.18 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are properly resolved: the two under-predictions are separated, the validation bootstrap is added and labelled post-hoc, there is a lead-band table, a two-model scorecard, and the pilot protocol is fixed. R2-8 is only partly done, because the switch rule is one-directional and has no margin for go-to-A. R2-10's 93-booking note lives in 3.4 and can't be checked here. The revision adds a few inconsistencies: deposit 'Probably' vs 'Yes', the ablation adr and batch_size rows are identical, and the refit numbers shifted without explanation."

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | New hotel×lead-band table (resort 31-90 −7.7, 91+ −10.1) in the test set; separate table for pre-2017 long-lead bookings on test nights. Calibration text cites the first. Minor: calibration text still says 'That is the long-lead weakness already seen in validation (4.4)', which loosely links it, but the two are no longer conflated. The old sentence 'cost analysis traces this to long-lead' is gone. |
| R2-2 | yes | resolved | Validation bootstrap added: 'chosen model cheaper ... {1: 64.1, 2: 33.3, 3: 21.3, 4: 19.0}'. Labelled 'post-hoc'. Text: 'the two periods agree in direction, though the validation evidence is weaker.' Decision reversed to logistic for overbooking, with the pilot deciding. |
| R2-3 | yes | resolved | summary_long table by lead band with fitting counts (39663/13020/5054/2622) and both models' predicted vs actual; boosting gap grows (47.7 vs 51.8; 40.2 vs 50.3; 51.2 vs 58.2). However, the prose in the final text no longer states the extrapolation mechanism, so no unsupported assertion remains. |
| R2-4 | yes | resolved | Scorecard has a column per model; cost row: '✅ both (logistic cheaper on test and validation nights)'; approval names logistic for overbooking and boosting for ranking. |
| R2-5 | yes | resolved | Option D: 'throws away models that cut the flat rate's cost by 35–49%'. |
| R2-6 | yes | resolved | 'To our knowledge, the later design changes came from critique of the method (see `critiques/`)... The validation-night cost check was added *after* seeing the test cost result.' Optimism caveat kept. |
| R2-7 | yes | resolved | 'Before seeing any suggestion, the revenue manager records their own overbooking level... Only the level actually used is observed directly. The others are computed from the night's actual cancellations.' |
| R2-8 | yes | partially_resolved | 'Switch the suggestion to boosting only if ... at least 5% lower and cheaper in at least 90% of week resamples'; 'Go to option A with the leading model'. Margin and leading-model rule present. Gap: the 'Revert to the flat rate' rule and 'leading model' are not defined for the case where boosting is the leader, and the switch rule is one-directional. |
| R2-9 | yes | resolved | Helpers moved to cost_model.py with a short comment summary; import cell; AUC/Brier/week-block glosses at start of 5.1. Platt gloss is claimed in 4.4, which is outside this section and cannot be verified here. |
| R2-10 | yes | partially_resolved | Reworded: 'the flat rate's cost equals 14.9% of them in empty-room equivalents'. The 93-booking difference is claimed explained in 3.4; the new 5.1 text has no 26,409 vs 26,502 table or note, and cannot be verified here. |

## New problems introduced by the revision

- Scorecard Calibration row for boosting says 'resort long-lead 8–10 points low', but the table shows 7.7 and 10.1, and 'groups 8-9' were replaced by groups 9-10. Minor rounding, and the text says 8.0 and 6.2 for groups 9 and 10.
- The criterion 4 table marks Deposit type 'Probably' known at booking, while the closing text says deposits are requested at booking, before a day-end score exists. The two statements are not reconciled. Explainability is still marked pass.
- Lead time ordering and the unchanged claim 'the model is weakest for last-minute bookings (0.624)' hold, but the narrative that 'Boosting won on AUC' while the first row of the 'Results moved during review' table cites a 23–26% first-draft saving, which cannot be traced to anything in the notebook.
- Large numeric changes between versions (AUC 0.791 to 0.790, saving 42–44% to 35–40%, ×3 sensitivity 40% to 33%) result from a refit. The 'Results moved during review' row mentions this but there is no explanation of what changed (e.g. block size rebuilt, new split), so it cannot be audited here.
- Ablation row 'adr ... with block size rebuilt' uses a column batch_size_no_adr that is not defined in this section, and the 'batch_size' drop row yields 0.7857, identical to the adr row, which is suspicious and unremarked.
- Pilot rule makes logistic the default, but only gives a switch rule to boosting. The 'Go to A' check compares 'its cost below the flat rate and the manager' without a margin, so a trivial difference can still trigger A.
