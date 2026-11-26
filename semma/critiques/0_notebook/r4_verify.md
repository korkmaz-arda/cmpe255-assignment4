# Verification: SEMMA · Whole notebook, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:49 UTC · cost $0.61 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Seven of eight issues are resolved in the text and outputs. R3-1 (the major one) is only partly resolved: 4.6 was split into 4.6b–d with short notes, but the per-family grids in 4.2–4.5 were not moved, and the reason given for declining that part is weak. Small leftovers: a dead duplicate `prev`/`ok` in the 4.6d code, an unqualified '4' in the 3.6 change log, and no example of --withhold-low in the 6.2 run.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | partially_resolved | 4.6 now split into 4.6b/c/d with three-bullet notes and short cells, plus a summary. But the author declined to move the 4.2–4.5 per-family grids; reading guide still only says skip. The 4.6 first cell and the bootstrap/drop-inputs cell remain long, and no 4.6a heading or collapsed block was added. |
| R3-2 | yes | resolved | 4.6d prints 'Same setting for both (31 leaves, 300 trees): gain +0.0018 (95% range -0.0019 to +0.0058)'; text says '+0.002 (−0.002 to +0.006)... half of which is the leaves setting'. 5.5: 'about 0.002–0.004 AUC on validation, depending on the setting'. |
| R3-3 | yes | resolved | Alignment check loops over all sp.LAG_COLS, with changes checked as today minus yesterday; prints a dict of nine True values. |
| R3-4 | yes | resolved | 4.1: '4.6, which tunes the deployed model on its own grid (4.6b) and refits the other model types with their 4.2–4.4 settings for comparison (4.6c).' |
| R3-5 | yes | resolved | 4.6b: 'The simplest, 15 leaves and 300 trees (0.8417), is just within 0.002 of the best (0.8437, 31 leaves), so the rule keeps it.' |
| R3-6 | yes | resolved | 3.6 says on the 9 am inputs nothing is dropped and only the reference station is left out. 4.6c prints 'Linear-safe table on the 9 am inputs: 69 columns'. The 3.6 change-log table row still says 'Drop for linear models ... 4' without qualification, a minor leftover. |
| R3-7 | yes | resolved | score_rain.py adds --withhold-low flag, which blanks rain_warning (Int64) for low-confidence rows; the docstring and 6.2 input rules document it. Left optional, with a stated reason in the table (new station with no previous day can still get a warning). That reason is only partly in the text. |
| R3-8 | yes | resolved | The 'settings differ from earlier drafts' sentence is gone from 4.6 and the 'What changed from earlier drafts' bullet is gone from 6.1. The 5.1 cutoff disclosure remains. |

## New problems introduced by the revision

- 4.6d code: `prev` and `ok` are computed twice; the first (Humidity3pm-only) pair is dead code left over.
- The 3.6 change-log table row 'Drop for linear models ... 4' is unqualified, though the text under it now says nothing is dropped on the 9 am inputs.
- 4.6d prose says 'Both ranges include zero', but this is only stated in the bullet and the 4.6 summary still carries no mention of 4.6d's like-for-like gap; fine, but the notebook output order (text before code in each 4.6x) is inconsistent with the rest of the notebook, where notes follow the outputs.
- 6.2 odd example: the NewStation row still shows rain_warning = 1 in the printed output. --withhold-low is not demonstrated anywhere in the example, so its behaviour is untested in the notebook.
- The 5.4 headline says full-model fit time and 4.5 fit-second values changed between runs (e.g. 2 s vs 5 s) with no effect on the text; harmless but shows reruns changed unmarked numbers.
