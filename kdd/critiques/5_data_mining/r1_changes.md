# Changes after round 1 critique: KDD · 5. Data Mining

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added a stability check at K = 10–13 (median ARI 0.56, 0.56, 0.51, 0.46) and stated that the structure is weak (silhouette 0.22–0.27). K = 11 is one reasonable resolution, chosen for the goal, not as a natural number of groups. | 5.2; 6.1 |
| R1-2 | major | Fixed | Popularity is now compared within genre, so the collector's genre-level sampling doesn't drive the subgroups. Family-level popularity is shown only as confounded context. Duplicates and family assignment are explicit (3.3). Held-out intervals are in 6.1. | 3.3; 5.3; 6.1 |
| R1-3 | major | Fixed | Explained why popularity 0 is left out (3.3), stated what each threshold refers to (support 3% ≈ 2,400 songs; at least 300 songs per subgroup), and gave one reason per threshold. | 5.2 |
| R1-4 | major | Fixed | Rules are pruned (a two-condition rule must beat each one-condition rule by 5%), and the cross-dimension rules are listed separately and named in 6.2 as the non-obvious ones. | 5.3; 6.2 |
| R1-5 | minor | Fixed | Each hypothesis now has a test (H1: NMI about 0.5; H2: more than half the rules; H3: no lift above 1.5). | 5.2; 6.2 |
| R1-6 | minor | Fixed | Added the PCA map coloured by the 11 clusters. | 5.3 |
| R1-7 | major | Fixed | Clusters are named by their two most distinctive features. The text gives takeaways (6.2), and each figure has a takeaway title. | 5.3; 6.2 |
| R1-8 | minor | Fixed | Set display.max_colwidth so rules show in full, fixed the comment wording, and removed the unused argument. | 2.1; 5.3 |
