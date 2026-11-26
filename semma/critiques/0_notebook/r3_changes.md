# Changes after round 3 critique: SEMMA · whole notebook

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Partially fixed | 4.6 is split into short parts, each with its own code cell and a three-bullet note: 4.6b the deployed model, 4.6c the other model types on the 9 am inputs, 4.6d yesterday's readings, with the full-model choice summarised after them. The per-family grids of 4.2–4.5 were not moved: each is the SEMMA Model-node output for that family, and the reading guide in 4.1 lets readers skip them. | 4.6 code + text; 4.1 |
| R3-2 | minor | Fixed | Added the like-for-like gap at the same setting (31 leaves for both): +0.002 (−0.002 to +0.006). 4.6d explains that half the earlier +0.004 comes from the leaves setting, and 5.5 says 0.002–0.004 depending on the setting. | 4.6d code + text; 5.5 |
| R3-3 | minor | Fixed | The alignment check now loops over all nine lags, checking the 24-hour changes as today minus yesterday; all are True. | 4.6d code + text |
| R3-4 | minor | Fixed | The reading guide now says 4.6 tunes the deployed model on its own grid and refits the other types with their 4.2–4.4 settings for comparison. | 4.1 |
| R3-5 | minor | Fixed | Now: the simplest, 15 leaves (0.8417), is just within 0.002 of the best (0.8437), so the rule keeps it. | 4.6b |
| R3-6 | minor | Fixed | 3.6 now says a parent is dropped only when its difference is among the inputs, so on the 9 am inputs only the reference station is left out; 4.6c prints the column count (69). | 3.6 text; 4.6c code + text |
| R3-7 | minor | Fixed | The scoring script has a --withhold-low option that leaves rain_warning blank for low-confidence rows; the docstring and 6.2 document it. It stays optional so that a new station, which also has no previous day in the file, can still get a warning. | score_rain.py; 6.2 |
| R3-8 | minor | Fixed | Removed the draft-history notes from 4.6 and 6.1 (the history is in the critique logs); the 5.1 disclosure about the cutoff rule stays. | 4.6, 6.1 |
