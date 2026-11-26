# Changes after round 1 critique: KDD · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Removed the four extra copies. Cause: the summary text itself ended with that paragraph, so each markdown refresh added one; the summary text no longer includes it. | Summary cell; build script |
| R1-2 | major | Fixed | Draft-to-draft notes are removed from 4.4, 5.2, 6.1, 6.2 and 7.2 and collected in one 'Revision log' cell at the end. | 4.4, 5.2, 6.1, 6.2, 7.2; new Revision log |
| R1-3 | major | Fixed | The summary now uses the robust form: about 90% of tracks that are hard to dance to and instrumental or slow are low in valence, and 63% of instrumental tracks. | Summary |
| R1-4 | major | Partially fixed | The summary marks live recordings as a post-hoc check. A fresh artist split was not used: any split of this data still includes the songs 'live' was noticed on, so it would not be independent; new data would be needed. | Summary |
| R1-5 | major | Fixed | Added a permutation baseline for NMI (0.19 with shuffled labels) and AMI (0.26) next to ARI (0.18); reported in 5.3c, 7.2 and the summary. | 5.3 code + text; 7.2; summary |
| R1-6 | major | Fixed | Added per-cluster stability (how often members stay together). C4 holds together in only 54% of resamples and C7 in 50%, so 6.2 now says the loud-and-electric merger does not meet the G2 bar, while the techno split (C2, 100%) does. | 6.1 code + text; 6.2; 7.2 |
| R1-7 | major | Fixed | 6.2 adds a paragraph on each post-hoc threshold: the G4 bar at 1.1 / 1.2 / 1.3 gives 9 / 7 / 2 passes, the stability verdict under a 0.6 cut and under artist resampling, and Bonferroni changing nothing; 7.2's limits list them. | 6.1 code; 6.2; 7.2 |
| R1-8 | minor | Fixed | Added an artist-block bootstrap as a check: median ARI 0.50 (0.38–0.63) against 0.56 with track resampling; reported in 6.1 and 7.2 as a limit on the stability figures. | 6.1 code + text; 7.2 |
| R1-9 | minor | Fixed | Added the limit: within-genre popularity patterns may reflect artist fame or sub-style rather than sound. | 7.2 |
| R1-10 | minor | Fixed | Reworded to list the labels: brazil, afrobeat, and the five kids, comedy and stage labels. | 6.2 |
| R1-11 | minor | Fixed | cluster_label is added in the first assign, and genres.csv is written once. | 7.1 code |
