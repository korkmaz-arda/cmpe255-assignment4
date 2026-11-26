# Verification: CRISP-DM · Whole notebook, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 10:25 UTC · cost $0.72 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Major issues R1-1 to R1-4 are genuinely fixed with new code, outputs and propagated text. Minor R1-7 to R1-9 are resolved. R1-5 is mostly done with some jargon left. R1-6 and R1-10 are only partly resolved, and the declines are weakly justified (pinning to a commit hash needs no release). The revision left some inconsistencies: 6.1 still has the top-10% reminder list, the 6.2 business alarm still uses the per-booking flat rate, and 5.2 and the 1.3 baseline were not updated. A duplicate heading was also added.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | Adds night_rate baseline (0.435/0.297), savings vs both (logistic 31–36%, boosting 19–25%), bias explained in 5.1, and listed in 6.3 limitations. Also in scorecard, summary, 5.3 option D. |
| R1-2 | yes | resolved | Design effect computed (19.0; 82 effective units; MDE 17.9 pts if blocks randomised whole). Test redesigned to riskiest 30% of individual bookings (3 pts); restated in 5.3 and 6.2. Block test randomises by agent. |
| R1-3 | yes | resolved | Top-10% mix printed (91.4% blocks, 47.9% Non Refund, 25.4% Groups, 92.6% any). Reminders limited to individual bookings; separate agent-level test of release deadlines/attrition terms in 5.3, 6.2, 6.3. |
| R1-4 | yes | resolved | Summary 'Two caveats': LR 'picked for overbooking after the test results were seen, so its figures are optimistic' and both models' probabilities 'run too low for resort bookings made more than 30 days ahead'; 'pilot, not a rollout'. |
| R1-5 | yes | partially_resolved | AUC explained as '79% of the time', 'tree-based model', 'simpler scoring formula', cost model described in a clause. But still names gradient boosting, logistic regression, AUC, Streamlit in parentheses; 'tree-based' wording only partly plain. Mostly fixed, minor residual jargon. |
| R1-6 | yes | partially_resolved | Scorecard now opens 5.1 with a note. But no per-criterion subsections with one-line takeaways; the long cell sequence remains (sensitivity, validation cost table still lack takeaways), and the appendix move was declined with a reason (run order) that is plausible but not addressed by e.g. collapsing/labelling. Declined part is partially justified. |
| R1-7 | yes | resolved | 'as much as a model in which only identical blocks cancel together would. Against fully independent bookings ... a factor of about 6 ... about 2.5 times the swing.' |
| R1-8 | yes | resolved | 6.2: boosting early alarm May, 'about 3 months before'; logistic early alarm July and nightly-range alarm during July. 6.3 states per model. |
| R1-9 | yes | resolved | 1.1: 'by the end of the day a booking is made... 3.3 moved it'; 1.3: 'by the end of the day it is made (the 3.3 scope change)'. |
| R1-10 | yes | partially_resolved | inspect.getsource prints widen and overbooking_level; text notes main-branch fetch and planned pinning. Pinning declined 'not yet in a tagged release', but a commit hash could be pinned without a release, so justification is weak. features.py still not shown. |

## New problems introduced by the revision

- Reminder paragraph in 5.1 has a stray duplicate heading ('**Reminder test size**' then '**Who is on the reminder list...**').
- 6.1 table step 6 still says reminders go to 'top 10%' with a random half contacted, contradicting 5.3's riskiest 30% of individual bookings.
- Scorecard cost row and criterion 3 text say the savings against the 1.3 baseline pass, but the 1.3 target still defines the flat baseline as the per-booking rate; the criterion was not formally amended and the per-night rate was introduced after seeing results.
- 6.2 business monitoring row says flat rates (per booking and per night), but the dry-run business alarm code still compares only against 'flat rate' (per booking), and the Business alarm text claims logistic beats flat rate in every month; the per-night comparison was not rerun.
- 'Results moved during review' row in 5.2 still lists 35–40% / 45–49% as the headline; the per-night figures (19–36%) are not reflected there.
- 6.3 summary says 'The overall gap is about 2 points' — unchanged and loosely sourced; and 5.3 pilot text 'Go to option A ... cost at least 5% below both the flat rate's' doesn't specify which flat rate.
- Meta flat_rate_recent_nights added to model_meta.json but the app's flat-rate level and variance_factor for it are not described; app/pilot still uses the per-booking flat rate.
