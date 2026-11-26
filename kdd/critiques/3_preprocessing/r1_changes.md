# Changes after round 1 critique: KDD · 3. Preprocessing

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Deduplicated at song level (name + artists), keeping the most popular version: 81,192 songs. Reported 4,747 songs with several IDs (21,610 rows). | 3.1; 3.3 |
| R1-2 | major | Fixed | No more first-listing rule: each song keeps all its genres; family is the shared family, or 'mixed' when they differ (8,011 songs). | 3.3 |
| R1-3 | major | Fixed | Printed the rows whose track ID sits under 2+ genres (40,108) and explained that shared tracks pull overlapping genres' profiles together. | 3.1 |
| R1-4 | major | Fixed | Printed the counts used (76,459 songs with popularity above 0) and added the step to the log. 'Popular' is now within-genre, so the overall 75th percentile is only context. | 3.3 |
| R1-5 | major | Fixed | Justified excluding the 4,733 remaining zero songs from the popularity analysis (likely old or niche; recency snapshot) while keeping them for rules, and stated that popularity is a recent-play snapshot. | 3.3 |
| R1-6 | minor | Fixed | Printed the maximum loudness (4.5 dB) and replaced 'scaled' with the 4.1 capping. | 3.2 |
| R1-7 | minor | Fixed | Printed the longest track (87 min, minimal-techno), the highest speechiness, and the genres of the 17 short tracks. | 3.2 |
| R1-8 | minor | Fixed | The time_signature column is now dropped in code, and the table says 'column excluded from all analyses'. | 3.2 |
| R1-9 | minor | Fixed | Replaced the jargon with 'a version with popularity above 0' and 'idle copies'. | 3.3 |
| R1-10 | minor | Fixed | Labelled the histogram's axes, with a takeaway title. | 3.3 |
| R1-11 | minor | Fixed | Argued that genre profiles use medians, which a few repeated songs can't move, and that the collector's sampling defines each genre; rules and popularity use the deduplicated table. | 3.1 |
