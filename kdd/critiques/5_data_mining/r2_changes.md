# Changes after round 2 critique: KDD · 5. Data Mining

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | The text says the 8–14 range is set by the comparison goal; stability is referred to 6.1 (not claimed here); H1 is reported with and without the two one-genre clusters (NMI 0.40 both). | 5.2 text; 5.3 code + takeaway |
| R2-2 | major | Fixed | Each subgroup now has a 95% interval and a Bonferroni-corrected test (47 of 154 significant), using binomtest. | 5.3 code |
| R2-3 | major | Fixed | Reasons restated correctly (confidence 0.6 = most covered songs; 300 songs = about ±5 points), and a check with a 1,000-song minimum: the top 8 and bottom 8 lists don't change. | 5.2 text; 5.3 code |
| R2-4 | minor | Fixed | One sentence summarises why popularity-0 songs are left out (3.3), and the cost for G4. | 3.3, 5.3 text |
| R2-5 | major | Fixed | A new cell checks H1–H3 against the outputs: NMI 0.40 (H1 not supported), 38 of 42 (H2 supported), largest lift 1.44, audio-only 1.17 (H3 supported). | 5.3 code |
| R2-6 | major | Fixed | Reports the middle-ground count (18 rules with a non-intensity conclusion), prints which cross rule failed the tercile check ('danceability=low => valence=low'), and says why the instrumental rule matters. | 5.3 code + takeaway |
| R2-7 | major | Fixed | Cluster names now add the feature that separates each cluster from its nearest one (e.g. C9 vs C10: less danceability); '1 genre' grammar fixed. | 5.3 code |
| R2-8 | major | Fixed | Added a takeaway after each output (clusters, rules, subgroups and the family table). The dendrogram is cut at the K clusters, with leaves labelled by cluster and size. | 5.3 |
| R2-9 | minor | Fixed | Stated once: 9 style families and 3 non-style groups (plus 'mixed' for songs); H1 uses the 9 style families. | 1.1 code; 5.2 |
