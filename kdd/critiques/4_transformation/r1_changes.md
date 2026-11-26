# Changes after round 1 critique: KDD · 4. Transformation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Partially fixed | G4 is answered by subgroup discovery on within-genre popularity (5.3), which is the right tool. Popularity items are not added to the Apriori rules, because at 25% base rate and confidence ≥ 0.6 they would produce almost no rules; the subgroup search is the rule search for popularity. | 5.1; 5.3 |
| R1-2 | major | Fixed | Duration becomes log-minutes, and every feature is capped at its 1st/99th percentiles before scaling (skew table shown). | 4.1 |
| R1-3 | major | Fixed | Eta squared is now a helper using group counts with NaNs dropped consistently. The text notes that means are used for it, while the profiles use medians. | 4.2 |
| R1-4 | minor | Fixed | Stated that `clean` is the genre-labelled table (a song can appear under several genres) and `tracks` the song-level table, and which step uses which. | 2.2; 3.3 |
| R1-5 | major | Fixed | Reworded to 'variation between genre profiles'. Printed the PC3 loadings and extremes (what the map hides), and explained the equal weighting as deliberate. | 4.3 |
| R1-6 | major | Fixed | Justified each threshold (typical master loudness, dance and ballad tempos) and re-ran the rules with tercile cut points (3 of 4 cross rules survive). | 4.4; 5.3 |
| R1-7 | minor | Fixed | Commented on the surprising extremes ('happy' among the most energetic; Iranian among the least danceable) and printed the correlations between intensity items, with the plan to separate those rules. | 4.2; 4.4 |
| R1-8 | minor | Fixed | Checked tempo errors: only 1.2% of tracks are at about double or half their genre's median tempo. Valence is described as 'musical positivity'. | 4.2 |
| R1-9 | minor | Fixed | The map labels only 22 genres. Added a takeaway title and a definition of 'loading', and the G-labels are restated in 2.2. | 4.3 |
