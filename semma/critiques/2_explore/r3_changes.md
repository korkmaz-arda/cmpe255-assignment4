# Changes after round 3 critique: SEMMA · 2. Explore

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | single_auc now computes the AUC within each held-out year and averages (weighted by days). The shuffled row is 0.495 (was 0.480), and every score in 2.5 and 3.5 was recomputed. | 2.5 code + text; 3.5 table |
| R3-2 | minor | Fixed | The humidity group is now exactly as large as persistence's (random tie-breaker); both flag 22.21% (printed). Result: right 55.5%, catches 54.8%. | 2.5 code + text |
| R3-3 | minor | Fixed | Persistence now uses RainToday as published (kept as RainToday_raw before masking) everywhere, in 2.5, 4.1, 5.4 and the scoring example; the text says masking applies only to model inputs. | 3 intro code; 2.5, 4.1, 5.4 code + text |
| R3-4 | minor | Fixed | Tabulated the post-gap ratio by days missing just before (1, 2, 3+) on all training-year rows; added why masking is used rather than dividing; defined 'missing day'. | 2.4 code + text |
| R3-5 | minor | Fixed | The text points to the check in section 1.1, which prints the 100% match; not repeated. | 2.5 text |
| R3-6 | minor | Fixed | Compared present vs missing within each station (weighted by missing days). Cloud holds (−12.3 points, 28 of 34 stations); Sunshine shrinks to −0.8, so most of its pooled gap was the station. The claim is narrowed to the cloud flag. | 2.4 code + text; 3.2 text |
| R3-7 | minor | Fixed | Glossed skew (2.1) and 'regularised' (2.3); brier_score_loss now imported in 4.1 where it is used. | 2.1, 2.3 text; 2.5/4.1 code |
