# Changes after round 3 critique: SEMMA · 1. Sample

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | MaxTemp has its own row, known by 9 am tomorrow (24 h from 9 am). The text now says a model with all inputs can only run once the window is over, so it describes the day; the gap between it and the morning model measures hindsight, not achievable skill. | 1.1 roles table + text |
| R3-2 | major | Fixed | Printed the 5 stations whose weight changes most (share in partition / share in training) and a stated criterion (outside 0.5–2). Melbourne 0.01 in validation; Uluru, Nhil, Katherine about 3x (joined 2013). The text says what this means for tuning on 2015. | 1.3 code + text |
| R3-3 | minor | Fixed | Printed Melbourne's 2015 missing targets by month (26–31 every month) and RainToday after a missing rain reading (47.1% Yes vs 22.4% overall), with a note pointing Explore to the multi-day totals. | 1.2 code + text |
| R3-4 | minor | Fixed | Persistence is now computed on train, validation and test in one table: accuracy, hit rate, false-alarm rate, AUC, 'always dry' accuracy, RainToday missing. | 1.3, new code cell |
| R3-5 | minor | Fixed | The roles table is now one row per variable (or per group with the same level): nominal (16 points) for directions, ordinal (0–8 oktas) for cloud, interval for the rest. A column shows which inputs the morning model uses. | 1.1 roles table |
| R3-6 | minor | Partially fixed | The data is now parsed from the exact bytes whose MD5 was checked (io.BytesIO). The morning-input list is shown in 1.1 as a table column; the list itself stays in semma_prep.py (MORNING) because the scoring script must use the same one. | 1.1 code |
| R3-7 | minor | Fixed | Dropped the clause about the 'standard SEMMA flow'. | 1.1 text |
| R3-8 | minor | Fixed | roc_auc_score is imported under its own name; the partition cell is split into partition checks and the persistence baseline. | 1.3 code |
