# Changes after round 1 critique: SEMMA · 4. Model

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Corrected the wording (more trees help a little at 31 and 63 leaves) and added 127 leaves, which adds nothing, so the leaves axis is bracketed. | 4.5 code + text |
| R1-2 | major | Fixed | Fit times are now printed from `results`, and the text quotes them (about 5–6 s each), so speed is no longer used as a tie-break. | 4.6 |
| R1-3 | major | Fixed | Restated the conclusion and added the same drop test on logistic regression (imputed + flagged: −0.010, range 0.008–0.013) next to boosting (−0.005, range 0.002–0.007). | 4.6 code + text |
| R1-4 | minor | Fixed | Extended the tree grid to depth 12, 15 and unlimited. AUC plateaus at about 0.854 from depth 10. | 4.3 |
| R1-5 | major | Fixed | Refitted the best network and boosting settings with 3 more seeds: boosting 0.9015 (no spread), network 0.8988 (0.8984–0.8995). The champion is chosen on the seed average. | 4.6 code + text |
| R1-6 | major | Fixed | Dropped the over-fitting claim: 'more epochs gave no gain'. | 4.4 |
| R1-7 | minor | Fixed | Reported the training AUC (0.877) next to validation (0.877) and reworded to 'regularisation makes little difference'. | 4.2 |
| R1-8 | minor | Fixed | With the new inputs, Temp9am no longer appears among the top ten. Added the general warning that coefficients of correlated inputs aren't read individually, and explained the collection flags among the top terms. | 4.2 |
| R1-9 | major | Fixed | Added an 'always dry' baseline (21.2% error, below persistence's 22.8%). The comparison is stated in 4.1 and 5.4. | 4.1; 5.4 |
| R1-10 | minor | Fixed | Rules now merge conditions on the same input into ranges and show rainfall in mm, as a table. Added glosses for odds ratio, C, depth, leaves and epochs. | 4.2–4.5 |
