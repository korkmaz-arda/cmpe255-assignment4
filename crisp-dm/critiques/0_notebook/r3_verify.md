# Verification: CRISP-DM · Whole notebook, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:35 UTC · cost $0.73 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Six of eight issues are resolved: R2-1, R2-2, R2-4, R2-5, R2-6 and R2-7. R2-3 is only partial: the takeaways are grouped, not one line under each table, and there is no 'safe to skip' header. R2-8 is half fixed. The features.prepare printout is added, but declining to pin REPO_RAW is not justified. New problem: the 6.1 table has a duplicate step number 7.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | 6.1 step 6: 'riskiest 30% of *individual* bookings (not in a block, not Non Refund, not Groups). A random half is contacted.' New block-terms step 'High-risk agents, randomised... Sales manager... Agent log'. |
| R2-2 | yes | resolved | 6.2 table now has 'flat rate (recent nights)' column; alarm uses it; text lists four dearer hotel-months, alarm fires City end of August. 5.3 go/revert rules name 'per-night flat rate'. model_meta variance_factor adds 'flat rate (recent nights)'. App change claimed but app.py not shown. |
| R2-3 | yes | partially_resolved | One italic '*Diagnostics (safe to skip)...*' paragraph covers the three tables together, and one under the validation-night cost table. Not one line under each output as asked. No markdown 'safe to skip' header for the diagnostic cells. |
| R2-4 | yes | resolved | 5.2: '...against a fairer per-night flat rate, added in the notebook-level review, they are 19–25% and 31–36%'. |
| R2-5 | yes | resolved | 1.3: '(A second, fairer per-night flat baseline was added in 5.1 after review. It is harder to beat, and the criterion is reported against both.)' |
| R2-6 | yes | resolved | 5.3: 'Success: ...significant at 5% (two-sided). The test has 80% power for a drop of 3.4 points.' 5.1 and 6.2 use 3.4. |
| R2-7 | yes | resolved | Only '**Who is on the reminder list, and how big a test is needed**' remains; '**Reminder test size**' is gone. |
| R2-8 | yes | declined_unjustified | 6.1 now prints inspect.getsource(features.prepare), which fixes that half. REPO_RAW still points to 'main'. The reason for declining is weak: the pin could be set to the previous commit, which holds the same helper files, or updated in a follow-up commit. A warning that main may change is added in 5.1 but the URL is not pinned. |

## New problems introduced by the revision

- 6.1 table has two steps numbered '7' (Block terms and Go / no-go).
- 6.1 features.prepare printout calls add_dates, construct and clean without showing them, and uses inspect, which is only imported in 5.1. It is fine if run in order, but fragile.
- 5.1 'Reminder' paragraph says 'a drop of 3.4 points', yet the 3,395 per arm figure uses the 50% rate. Fine, but the 5.1 text before the code still says the code shows 3.4 at 80% power, consistent. No issue there.
- 5.1 scorecard 'Cost' row and the 'Revert' rule now use the per-night rate, but the 5.3 'Go' rule compares 'at least 5% below... the per-night flat rate' only. Per-booking rate dropped from go rule, which is intended but is not flagged.
- 6.2 dry run text on business alarm says it 'would never have fired' against the per-booking rate, but the table still shows Resort Feb and May dearer only against per-night. Consistent. The app.py change is claimed but cannot be verified from the notebook.
