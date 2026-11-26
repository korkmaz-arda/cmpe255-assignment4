# Verification: CRISP-DM · 3. Data Preparation, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 05:31 UTC · cost $0.10 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> All eight issues are resolved in the new text. The numbers reconcile (192 removed = 180 + 12, and the set sizes add up to 119,198). I found only minor wording and evidence gaps, listed under new problems.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | 3.1 table: "Previous cancellations was an input in the first draft; the 2.4 history check (a loop back from this phase) found that it mostly counts the other copies of a block. Previous completed stays passes the same check (its share rises over time) and is kept." |
| R2-2 | yes | resolved | 3.3: "batch_size is always computed by this same construct() code from the day's booking export, never typed in." The manual-entry route is removed. The app field label sits outside this section. |
| R2-3 | yes | resolved | 3.3 'When scores are produced': day-end scoring serves overbooking and reminders, doesn't help "the 8.1% of bookings that arrive the same day or the next" (printed), deposits out of scope (5.3), and "This refines the 'moment a booking is made' wording in 1.1." |
| R2-4 | yes | resolved | construct() adds batch_size_no_adr; text: "kept for the 5.1 check that drops price everywhere"; the cleaning report row says "with block size rebuilt without price too". This takes the second option from the fix. |
| R2-5 | yes | resolved | Printed: "Bookings in blocks (batch_size > 1): 48,495 in 10,012 blocks; blocks with a single outcome: 91%". The text explains the gap to 2.4: "This key uses fewer columns than the copy check in 2.4, so it finds a few more, looser blocks." |
| R2-6 | yes | resolved | clean() sets children >= 10 and babies >= 9 to 0. 12 rows with more than 10 adults are removed. The cleaning report has both rows with reasons. The dictionary maxima now read adults 10, children 3, babies 2. Bookings with 0 adults but children or babies are still not discussed (minor). |
| R2-7 | yes | resolved | "4.3 tunes the models with time-based folds, and 4.4 calibrates with random folds grouped by block, so a block is never on both sides." |
| R2-8 | yes | resolved | 3.1: "3.2 removes 192 rows: 73 from training, 37 from validation, 63 from test and 19 from the rest", plus a printed per-set count. The dictionary column is now a "missing" count (adr = 1), and the text explains that the other bad price is in the test set. The sizes reconcile: 53,336 + 11,508 + 26,502 + 27,852 = 119,198. |

## New problems introduced by the revision

- The "8.1%" is the share of all 119,198 bookings with lead_time <= 1. It is not the share of test bookings, and the label "arrive before or on the day after a day-end score" is confusing.
- "the 2.4 history check (a loop back from this phase)" is ambiguous about the direction of the loop. The 2.4 finding is stated but not quantified here.
- The claim that the 12 group placeholders were "priced 0, all cancelled" is not shown in this section's output.
