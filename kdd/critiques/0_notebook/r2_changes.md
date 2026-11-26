# Changes after round 2 critique: KDD · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | 6.2 item 3 and 7.2 item 3 now lead with the robust form (about 90% of hard-to-dance-to tracks that are also instrumental or slow; 63% of instrumentals) and give the 80% figure only with 'depends on the cut points'. | 6.2, 7.2 |
| R2-2 | major | Fixed | Added the shared-track check: 374 of 3,619 techno-cluster track IDs (10%) are shared among its four genres, and rebuilt from single-genre tracks only, the four still cluster together and apart from EDM and house. | 6.1 code + text; 6.2; 7.2 |
| R2-3 | major | Fixed | Reworded: with artist resampling the map sits on the edge and with a 0.6 cut it is unstable, so the verdict is 'unstable to moderately stable, depending on the cut'; only C1, C2 and C9 are robust. Carried into the summary and 7.2 item 2. | 6.2, 7.2, summary |
| R2-4 | major | Fixed | The summary names the firm small clusters (techno and house apart from EDM, ambient and classical, soft vocal) and says the big clusters, including the loud-and-electric merger, are not findings. | Summary |
| R2-5 | major | Fixed | The artist-block loop now builds its own co-assignment matrix; the per-cluster table shows both schemes and a stated 80% bar (the per-cluster counterpart of the 0.8 ARI band), disclosed as set during review. Only C1, C2 and C9 pass under both. | 6.1 code + text |
| R2-6 | minor | Fixed | NMI is now described as not corrected for chance (shuffled labels give 0.19), and AMI 0.26 is reported in 6.1, 7.2 and the summary. | 6.1, 7.2, summary |
| R2-7 | minor | Fixed | The sensitivity check applies the full pass rule (bar plus interval) and lists which groups enter at 1.1 and leave at 1.3; 6.2 shows that every group keeps its direction. | 6.1 code; 6.2 |
| R2-8 | minor | Fixed | Both places now say seven labels: brazil, afrobeat and the five kids, comedy and stage labels. | 6.2, revision log |
| R2-9 | minor | Fixed | Genre counts are integers, one-genre clusters show '— (one genre)', and the takeaway is in the text right after the table. | 6.1 code + text |
| R2-10 | minor | Fixed | The summary says explicit songs are about 30% more often popular, a lyrics flag, not sound. | Summary |
