# Changes after round 1 critique: KDD · 1. Domain Understanding and Goals

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added a limit: equal-sized genre samples from search, not a random sample of Spotify; frequencies and 'chance' refer to this mix. | 1.1 limits |
| R1-2 | minor | Fixed | The feature table now covers duration, key, mode, time signature, explicit and popularity, gives tempo's observed range, and notes the half/double-tempo risk (checked in 4.2). | 1.1 table; 4.2 |
| R1-3 | major | Fixed | Applied one rule: style labels go to style families; use/mood labels (sleep, study, chill, party, happy, sad, romance) and country labels go to two non-style families. The rule is written in the cell comment. | 1.1 cell |
| R1-4 | minor | Fixed | Added asserts: 114 labels, each in exactly one family, matching the data's labels. | 1.1 cell; 2.1 cell |
| R1-5 | minor | Fixed | Rephrased popularity as a 0–100 score from plays weighted towards recent ones, at collection time. | 1.1 table |
| R1-6 | major | Partially fixed | Noted that disputed placements follow common usage, and that family sizes are uneven (2–22), which 6.1 allows for. No outside taxonomy is quoted in detail: none covers Spotify's 114 search labels one-to-one. | 1.1; family-size note |
| R1-7 | major | Fixed | Stated the consequences of multi-genre and multi-release duplicates (handled in 3.1/3.3; held-out checks keep artists together), and added prior knowledge that popularity differs strongly between genres and is driven by more than sound. | 1.1 limits + prior knowledge |
| R1-8 | major | Fixed | Added a goal → user → decision → 'counts as new' table with numeric thresholds (lift ≥ 1.5 and confidence ≥ 0.6 for rules; lift ≥ 1.2 or ≤ 0.83 for subgroups; popular = top quarter within genre). | 1.2 |
| R1-9 | minor | Fixed | Notebook section numbers are used consistently, a takeaway is added under the family table, and 'endpoint' is replaced by 'data feed'. | 1.1–1.2 |
