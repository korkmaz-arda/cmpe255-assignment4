# Changes after round 1 critique: CRISP-DM · 2. Data Understanding

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added one comparable measure for every candidate input: the AUC of each input on its own. Agent (0.72) and country (0.70) lead in-sample, ahead of lead time (0.69). The claim is reworded to 'strongest numeric input', and the baseline choice is justified: one number, known for every booking, no per-category table. | 2.3 new cell + text after the tables; exploration report item 1 |
| R1-2 | major | Fixed | Added an agent analysis: the 12 largest agents, overall and within lead-time bands. Rates run from 7% to 73%, and from 4% to 54% within the 31–90-day band. The report now cites it. | 2.3 new cell + text; report item 2 |
| R1-3 | minor | Fixed | The output now reports both shares: 95% of groups and 94% of their rows. | 2.4 duplicates cell + text |
| R1-4 | minor | Fixed | Reworded: mostly set at check-in; the few cancelled ones were probably reassigned before cancelling. | 2.4 evidence notes |
| R1-5 | major | Fixed | Added price comparisons within hotel × segment × lead-time band (42 cells with ≥500 bookings): cancelled bookings are +5.5 higher at the median. The verdict is downgraded to 'no clear evidence of leakage', with both explanations given. Price is kept and tested without (5.1). | 2.4 new price cell + text; audit table row |
| R1-6 | minor | Fixed | Added a guest-history check by arrival year. Previous completed stays rise over time, which is consistent with 'prior to the booking'; the dataset paper's definition is cited. previous_cancellations behaves anomalously (99% of 2015 holders cancelled vs 17% in 2017) and is now excluded, with its effect measured in 5.1. | 2.4 new history cell + text; audit table rows |
| R1-7 | minor | Fixed | 2.2 now shows min, median and max for numeric columns. 2.4 prints the two impossible-price rows. | 2.2 table; 2.4 price cell |
| R1-8 | minor | Fixed | Corrected: 26 months of arrivals, so most months appear twice and July–August three times. Added that the month pattern may partly reflect the lead-time mix. | 2.3 text; report item 5 |
| R1-9 | minor | Fixed | States that the split is by booking date; 3.1 confirms it. | 2.4 duplicates safeguard 1; 3.1 rows paragraph |
| R1-10 | minor | Fixed | Glossed MD5 (a file fingerprint) and TA/TO (travel agents and tour operators). Added a one-line caption above the notes for each two-panel figure. | 2.1 report; 2.3 figure notes; 2.4 country text |
| R1-11 | minor | Fixed | The quality report is now a table with a decision for every problem. | 2.4 quality table |
