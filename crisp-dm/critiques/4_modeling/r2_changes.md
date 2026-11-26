# Changes after round 2 critique: CRISP-DM · 4. Modeling

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Extended the grid to 25 and 50 trees. The chosen setting (50 trees) is now inside the grid: every 25-tree setting is worse (≤0.742). | 4.3 grid; 4.4 text |
| R2-2 | major | Fixed | The March–July check set now includes every booking made in the window whose outcome is known by 1 Jan 2017 (32% long-lead). Added a lead-band table for both periods, which shows the under-prediction grows with lead time. The limit for August–December is stated. | 4.2 fold code + text; 4.4 band table |
| R2-3 | major | Fixed | Calibration is now compared on both periods, with mean predicted − actual and the largest gap for each option. No option fixes the March–July level (at least 1.6 points low); the text says so and carries it to Phase 5. | 4.4 calibration cell + text |
| R2-4 | major | Fixed | The calibration rule is moved into 4.2 and applied over both periods (groups in total, then Brier, then largest gap). Added a week-block bootstrap of the Brier difference against the runner-up. Result: raw scores win. | 4.2; 4.4 |
| R2-5 | minor | Fixed | Added a with/without-week bootstrap (+0.004 and −0.000) and a final-fit table of arrivals by month × year (Jan–Jun from 2016 only). With the larger validation set, dropping the week helps both periods, so the trade-off sentence is replaced by the evidence. | 4.4 uncertainty and autumn cells + text |
| R2-6 | minor | Fixed | Added the sentence: the ranges cover the luck of which weeks were checked, not refitting variation. | 4.4 code comment + text |
| R2-7 | minor | Fixed | Added the direction of the lead-time effect for the boosting model (12% at 0 days to 31% at 30 days, then flat). | 4.4 description cell + text |
| R2-8 | minor | Fixed | make_final is built from CAL_CHOICE (all options except time-ordered, which raises a clear error if it ever wins). The assert is removed. booster.early_stopping is printed (False). | 4.4 calibration and description cells |
| R2-9 | minor | Fixed | Glossed AUC in prose; blocks are explained in 3.3. Prefixes are stripped from the odds table. The column is renamed 'cancellations missed per 300 bookings'. Brier is shown to 4 decimals. | 4.2; 4.4 |
