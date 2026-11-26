# Changes after round 2 critique: SEMMA · 2. Explore

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Showed that inflation is general: post-gap Evaporation averages 1.79× the station mean (others 0.97×) and Rainfall 2.87×. The rule now masks both (and RainToday), and the counts are printed in 3. | 2.4 code + text; 3 |
| R2-2 | minor | Fixed | Removed the unsupported skew figure; 2.1 now cites 3.1 and the accumulation finding. | 2.1 |
| R2-3 | minor | Fixed | Compared rain rates within recording stations: missing Sunshine 18.0% vs 22.8%, missing Cloud3pm 15.9% vs 23.2% (informative); Evaporation and Pressure show no difference. The text is reworded accordingly. | 2.4 code + text |
| R2-4 | minor | Fixed | Applied the same post-gap check to Rainfall (2.87× inflation) and mask it, and RainToday with it. | 2.4; semma_prep |
| R2-5 | minor | Fixed | Compared at persistence's own flag rate: the most humid 22% of afternoons are right 54.3% of the time and catch 56.4%, against 46.8% and 46.2%. | 2.5 |
| R2-6 | minor | Fixed | Stated the redundancy (RainToday = Rainfall > 1 mm) and the reason for keeping both: Rainfall adds the amount (0.68 vs 0.65). | 2.5 |
| R2-7 | minor | Fixed | Added a shuffled-input reference row (about 0.50) and reworded: Temp9am and month are near the floor; month is kept only for its interaction with station. | 2.5 |
| R2-8 | minor | Fixed | Glossed skew, regularised and structural, and added a takeaway for the wind table (3.3). | 2.1–2.4 |
