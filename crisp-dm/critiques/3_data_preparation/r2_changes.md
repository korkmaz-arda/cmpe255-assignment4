# Changes after round 2 critique: CRISP-DM · 3. Data Preparation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Explained the exclusion of previous_cancellations as a loop back to 2.4 (it mostly counts block copies), and why previous_bookings_not_canceled differs (its share rises over time, as a count before booking should). | 3.1 column table |
| R2-2 | major | Fixed | batch_size is now always computed by construct() from the day's booking export (6.1, step 4), never typed in. The app's single-booking field is labelled to match BATCH_KEY. | 3.3; 6.1; app |
| R2-3 | major | Fixed | Stated the trade-off. Day-end scores serve overbooking and reminders; they don't help the 8.1% of bookings arriving the same or next day (now printed). Deposits are out of scope. The text notes that this refines 1.1's wording. | 3.3 code + text; 5.3 |
| R2-4 | minor | Fixed | Added batch_size_no_adr. The 5.1 test without price now rebuilds the block size without price too. | 3.3 code; 5.1 ablation |
| R2-5 | minor | Fixed | Printed the bookings in blocks (48,495 in 10,012 blocks) and the share of blocks with a single outcome (91%), and explained why it differs from 2.4. | 3.3 code + text |
| R2-6 | minor | Fixed | Added cleaning rows: 12 group placeholders with more than 10 adults removed; 10 children or 9–10 babies set to 0. | 3.2 code + report |
| R2-7 | minor | Fixed | One sentence: 4.3 tunes with time-based folds; 4.4 calibrates with random folds grouped by block. | 3.3 text |
| R2-8 | minor | Fixed | Added a reconciliation: 192 removed = 73 training + 37 validation + 63 test + 19 other (printed). The dictionary now shows missing counts. | 3.2 code; 3.1 text; 3.5 dictionary |
