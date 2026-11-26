# Changes after round 1 critique: SEMMA · 2. Explore

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Single-input AUCs are now out-of-fold (each training year scored with rates from the other years). Added a 'days with a value only' column to separate signal from missingness. | 2.5 code + text |
| R1-2 | major | Fixed | Added the rain rate per okta with counts (0.8% at 0 rising to 59.1% at 8). The text now says rain rises with cloud, and the 9 code is flagged (3 cases, set to missing). | 2.2 code + text; 2.4 |
| R1-3 | major | Fixed | Checked accumulation: 100% of Evaporation > 50 mm follow a missing day (vs 3% overall), so they are multi-day totals and are set to missing in Modify (2,902 values). Rainfall > 150 mm: only 13% follow a gap, so kept; cited the Coffs Harbour November 2009 floods and Cyclone Yasi at Townsville (3 February 2011). | 2.4 code + text; semma_prep.mark_accumulations |
| R1-4 | major | Fixed | Linked screening to persistence: RainToday scores 0.65, afternoon humidity alone 0.79. Reworded 'weak' to 'real'. | 2.2; 2.5 |
| R1-5 | minor | Fixed | Cross-tabulated missing direction against calm: 84% of missing 9 am directions have speed 0. Calm becomes its own coded level in Modify. Added the rain rate for present vs missing values. | 2.4 code; 3.3 |
| R1-6 | minor | Fixed | Reworded: the correlated inputs are kept because the models tolerate redundancy, coefficients within a cluster aren't read individually, and the cluster representatives are the fallback. | 2.3 |
| R1-7 | minor | Fixed | Added month and station × month to the screening table, noted the RainToday/Rainfall redundancy, and named the inputs to drop first. | 2.5 |
| R1-8 | minor | Fixed | Added plain definitions of AUC and band, and a one-line takeaway title on each figure. | 2.1–2.5 |
