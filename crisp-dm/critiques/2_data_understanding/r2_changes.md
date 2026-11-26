# Changes after round 2 critique: CRISP-DM · 2. Data Understanding

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Added two checks. 97% of cancelled Non Refund blocks were cancelled on a single day (block release). The 93 Non Refund bookings that went ahead are mostly groups/corporate and priced slightly below average. Cited the paper's deposit definition. The verdict is now 'Probably', with the 5.1 test without deposit_type named as the main safeguard. | 2.4 Non Refund cell + text; audit table |
| R2-2 | major | Fixed | Added a 'So what?' paragraph: deposit_type describes the channel, so scores must not be used to judge deposit policy. Block releases months ahead differ from guest cancellations, so the cost model overstates them; this is carried into 5.2 as a limit. | 2.4 country/NR text; 5.2 |
| R2-3 | minor | Fixed | Counted and printed implausible party sizes (12 bookings with more than 10 adults, all group placeholders; 3 rows with 10 children or 9–10 babies), with decisions in the quality table. | 2.4 quality cell + table |
| R2-4 | minor | Fixed | Category rates are now computed out-of-fold (5 folds, identical bookings kept together). The corrected AUCs are agent 0.70, country 0.69, lead time 0.69. 'Text columns' is replaced by plainer wording, and the in-sample caveat is gone because it no longer applies. | 2.3 single-input cell + text |
| R2-5 | minor | Fixed | Numbers are binned into deciles and week is treated as a category, so curved patterns count. Week now scores 0.53 and price 0.57. | 2.3 single-input cell |
| R2-6 | minor | Fixed | Repeated the Portugal comparison on No Deposit bookings only: 45% vs 1% (offline TA/TO) and 57% vs 2% (groups). The gap stays, which supports the check-in-correction reading. | 2.4 country cell + text |
| R2-7 | minor | Fixed | Tested it: 88% of 2015 bookings with previous cancellations are block copies, and 57% are Non Refund (4% and 0% in 2017). The text reports this. | 2.4 history cell + text |
| R2-8 | minor | Fixed | Quoted the paper's adr definition (lodging transactions / nights stayed). The verdict is changed to 'Unclear'. | 2.4 price text; audit table |
| R2-9 | minor | Fixed | Added a Non Refund % column to the agent table. The text notes that agents 1, 3 and 37 take about half their bookings as Non Refund, so agent overlaps with deposit type; 5.1 measures each. | 2.3 agent cell + text |
| R2-10 | minor | Fixed | TA/TO is explained right after the segment table, and the captions are rewritten as takeaways. | 2.3 text |
| R2-11 | minor | Fixed | The impossible-price row now says 'set to missing; boosting handles it, logistic regression uses the median'. 'In-sample' is removed. | 2.4 quality table; 2.3 text |
| R2-12 | minor | Fixed | Printed the no-guest rows' cancellation rate (14%) and copy share (13%). They are 0.15% of rows, so removing them changes no figure in this phase. | 2.4 quality cell + table |
