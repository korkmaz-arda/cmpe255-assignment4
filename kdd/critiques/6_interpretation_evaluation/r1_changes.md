# Changes after round 1 critique: KDD · 6. Interpretation / Evaluation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Cluster members and features are printed in 5.3; techno's own cluster (C2) is cited. Comedy's speechiness (0.51 vs 0.05) and liveness are shown; its neighbours are the next-most-spoken genres. | 5.3; 6.2 |
| R1-2 | major | Fixed | All family-based popularity patterns are now treated as confounded by sampling (pop included) and not claimed. G4 is answered within genre, from audio-only subgroups. | 5.3; 6.2 |
| R1-3 | major | Fixed | Cited the variance shares (tempo 8%, liveness 15%) from 4.2 and rephrased: tempo is weak overall but separates a few fast electronic genres. | 6.2 |
| R1-4 | major | Fixed | The surprise test now compares against shuffled family labels (500 permutations), so family size is accounted for. Result: no style genre passes, and the text says single-genre surprises are anecdotes. | 6.1 |
| R1-5 | major | Fixed | The held-out table includes the 5 most negative subgroups. | 6.1 |
| R1-6 | major | Fixed | Added the lift in B, a 95% binomial interval and a stated pass rule (lift ≥ 1.2 or ≤ 0.83, interval excluding the base rate). 4 of 13 pass. | 6.1 |
| R1-7 | minor | Fixed | The crosstab is now described by numbers (C4: 16 rock & metal, 9 electronic, 4 pop, ...). | 6.1 |
| R1-8 | major | Fixed | Added the caveat that the features are Spotify model outputs, and cited the 5.3/6.1 tables for every figure. | 6.2 |
| R1-9 | minor | Fixed | Called it 'moderately stable' and compared ARI across K = 10–13. | 6.1 |
| R1-10 | minor | Fixed | Item thresholds are fixed, not fitted, so nothing is learned from half B (stated in code and text). Replication is described as reliability, not novelty. | 6.1 |
| R1-11 | minor | Fixed | Reported ARI/NMI on the style families only (0.18/0.40) next to all labels. | 6.1 |
| R1-12 | minor | Fixed | Added loop-backs proposed by this evaluation: drop non-music labels, merge near-identical labels, treat unstable genres as bridges. | 6.2 |
| R1-13 | minor | Fixed | Clusters are named. Each hypothesis verdict cites its number. | 5.3; 6.2 |
| R1-14 | minor | Fixed | Split the dense one-liner into a named helper (check_rule) and a loop. | 6.1 |
