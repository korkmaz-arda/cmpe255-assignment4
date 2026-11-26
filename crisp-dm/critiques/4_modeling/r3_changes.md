# Changes after round 3 critique: CRISP-DM · 4. Modeling

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | Retitled to 'The arrival week adds nothing measurable and distorts the autumn level'. The gap sentence is rewritten with the correct direction, and the mixed March–July level is stated. | 4.4 arrival-week text |
| R3-2 | major | Fixed | Reported directly that the runner-up ranks better in August–December (ahead in 99.5% of resamples) and the chosen setting in March–July (not resolved). The reason to keep it is the August–December level (−0.1 vs −0.8 points); the Brier tie-break is close. | 4.4 second-round text; assessment table |
| R3-3 | major | Fixed | The table now says 'tied best on groups, lower Brier than the tied option'. The unresolved August–December Brier difference and Platt-by-block's lower Brier are stated. | 4.4 calibration text + table |
| R3-4 | major | Fixed | Stated the trade-off in business terms (about 5 vs 11 cancellations missed per 300 bookings in March–July) and the smaller fit-set handicap. Raw scores are kept by the rule; the level is handled by the pilot's per-hotel, per-band adjustment. | 4.4 calibration text; 5.3 |
| R3-5 | minor | Fixed | Described the actual pattern: bookings made more than a month ahead are under-predicted, short-lead bookings are right or high, and ranking is weakest at 31–90 days. | 4.4 level text |
| R3-6 | major | Fixed | Added fit-set actual rates per band. Long-lead fit-set rates are higher than the check sets', so the long-lead shortfall is not drift; for 0–90 days in March–July part of it is. | 4.4 band table + text |
| R3-7 | minor | Fixed | Linked the flat lead-time curve to the 91+ shortfall and to Phase 5. | 4.4 model description |
| R3-8 | minor | Fixed | Glossed 'block'. Replaced 'in round 1' with 'we expected', and wrote 'requirement R2 from 1.2'. The band table is rounded to 1 decimal, and Brier is given to 4 decimals in the prose. | 4.4 |
