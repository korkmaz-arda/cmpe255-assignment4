# Changes after round 1 critique: CRISP-DM · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added a fair flat baseline: each hotel's share of cancelled booking-nights on the completed Aug–Dec 2016 nights (0.435 / 0.297), known on 1 Jan 2017. Savings are reported against it (logistic 31–36%, boosting 19–25%) and against the per-booking rate (45–49%, 35–40%) in 5.1, the scorecard, the summary, 5.3 and 6.3; both models are cheaper in 100% of week resamples against both. The bias of the per-booking baseline is explained in 5.1 and listed in the 6.3 limitations. | 5.1 code + text; scorecard; summary; 5.3; 6.3 |
| R1-2 | major | Fixed | Computed the design effect from block sizes in the top decile (19): randomising whole blocks leaves about 82 effective units per arm and a detectable drop of about 18 points. The test is redesigned (R1-3) and the detectable drop and success threshold restated in 5.1, 5.3 and 6.2. | 5.1 code + text; 5.3; 6.2 |
| R1-3 | major | Fixed | Reported the top-decile mix: 91% in blocks, 48% Non Refund, 25% Groups, 93% any of these. Reminders are now limited to the riskiest 30% of individual bookings (about 3,400 per arm, 50% cancel, about 3 points detectable), and blocks get a separate, agent-level test of earlier release deadlines or attrition terms, which also serves objective 3. | 5.1 code + text; 5.3; 6.2; 6.3; summary |
| R1-4 | major | Fixed | The summary now says logistic regression was picked after the test (figures optimistic) and that both models under-predict long-lead resort bookings, which is why the result is a pilot. | Summary |
| R1-5 | major | Fixed | Rewritten in plain words: AUC as '79% of the time', 'a tree-based model' and 'a simpler scoring formula', the cost model in one clause, Streamlit as 'a small web app'. | Summary |
| R1-6 | major | Partially fixed | The scorecard now opens 5.1, with a note that the criterion sections give the evidence after it; the cost text labels its parts. Moving the diagnostic tables to an appendix was declined: later cells reuse their results, and moving them would break the run order. | 5.1 |
| R1-7 | minor | Fixed | Now 'as much as a model in which only identical blocks cancel together would'; against independent bookings the factor is about 6 (about 2.5 times the swing). | 5.1 (independence check) |
| R1-8 | minor | Fixed | Stated per model: for logistic regression the early and nightly-range alarms fire in July, weeks before the calibration alarm; for boosting the early alarm fires in May, about 3 months earlier. | 6.2 dry run; 6.3 |
| R1-9 | minor | Fixed | 1.1 and 1.3 now say 'by the end of the day a booking is made', with a note pointing to the 3.3 scope change. | 1.1, 1.3 |
| R1-10 | minor | Partially fixed | The notebook now prints the source of widen and overbooking_level. Pinning REPO_RAW to a commit is declined for now: the files are not yet in a tagged release; 5.1 says so. | 5.1 code + text |
