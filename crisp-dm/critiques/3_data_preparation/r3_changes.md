# Changes after round 3 critique: CRISP-DM · 3. Data Preparation

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | Gave the real reason. A deposit is part of the rate chosen at booking, and asking for one after confirmation would change a confirmed booking's terms. Deposit policy is moved out of scope, recorded as a scope change to the 1.1 objectives (3.3) and confirmed in 5.3. | 3.3; 5.3 |
| R3-2 | minor | Fixed | Printed 'price 0 in 12/12, cancelled in 12/12' for the group placeholders. | 3.2 code |
| R3-3 | minor | Fixed | Quoted the numbers: 88% of 2015 bookings with previous cancellations are block copies (99% cancelled); previous completed stays rise from 1.4% to 3.5%. | 3.1 table |
| R3-4 | minor | Fixed | The share is now computed on the 2017 test bookings: 10.4% arrive the same or the next day. | 3.3 code + text |
| R3-5 | minor | Fixed | Both row filters are now in scorable(). In deployment, failing rows are flagged for manual review (6.1 step 4). app/features.py applies the same rule. | 3.2 code + report; 6.1 |
| R3-6 | minor | Fixed | Added a cleaning-report row: 223 bookings with no adults but with children are kept (plausible; 38% cancelled). | 3.2 |
| R3-7 | minor | Fixed | Added a sentence: tuning and calibration use the 4.2 validation periods, the earlier of which is widened to include long-lead bookings, and per-band reporting applies there too. | 3.1 decision |
| R3-8 | minor | Fixed | Clarified the direction of the loop-back and relabelled the lead-time line. | 3.1; 3.3 |
