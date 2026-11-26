# Changes after round 1 critique: KDD · 7. Using the Discovered Knowledge

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added a screenshot of the explorer's genre page. The app code is in kdd/app/explorer.py (linked). | 7.1 |
| R1-2 | major | Fixed | Each summary finding now carries its number and section (variance shares, NMI, ARI, rule confidence and lift, held-out subgroup lifts). | 7.2 |
| R1-3 | major | Fixed | Reframed the 'beliefs' as our own hypotheses and assumptions (H1 in 5.2; the tempo assumption in 1.1), not straw men. | 7.2 |
| R1-4 | major | Fixed | Rules are keyed by one string throughout, and an assert checks that held-out columns joined. | 7.1 code |
| R1-5 | minor | Fixed | The explorer reads its CSVs relative to its own file; the notebook writes to app/ next to itself. | 7.1; explorer.py |
| R1-6 | minor | Fixed | Stated that the subgroups are associations, not recipes, and that explicit songs cluster in some genres. | 6.2; 7.1 |
| R1-7 | major | Fixed | Added three concrete uses (playlist editor, product team, curator), each with what to do differently. | 7.1 |
| R1-8 | minor | Fixed | Popularity is now within genre, so 'pop is popular' is no longer a finding. The summary leads with the within-genre result. | 7.2 |
| R1-9 | major | Fixed | Added plain glosses for NMI, ARI, lift, held-out and subgroups in the summary. | 7.2 |
| R1-10 | minor | Fixed | Stated which electronic genres join the loud cluster (EDM-adjacent dance) and which form the techno cluster. | 6.2; 7.2 |
