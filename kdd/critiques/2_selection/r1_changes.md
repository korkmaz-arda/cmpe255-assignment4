# Changes after round 1 critique: KDD · 2. Selection

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Added a bullet: the features are Spotify model estimates with undocumented methods; the feed is closed to new applications; patterns between features may be partly model artefacts. | 1.1; 2.2 |
| R1-2 | major | Fixed | Shows the popularity spread per genre (median 0–66; share of zeros 0–68%) and draws the consequence: compare popularity within genre. | 2.2 code + text |
| R1-3 | minor | Fixed | Checked: key's association with genre is negligible (Cramér's V 0.09); mode is stronger (0.25) and used. | 2.2 |
| R1-4 | minor | Fixed | Gave the evidence here: 1.0% of rows have the invalid values 0/1; the column is excluded (confirmed in 3.2). | 2.2 |
| R1-5 | major | Fixed | Added a 'consequence' line to each bias: support and baselines describe the genre-balanced mix; popularity is compared within genre. | 2.2 |
| R1-6 | minor | Fixed | Planned handling stated: near-identical label pairs are flagged when interpreting the map (6.2), not counted as discoveries; merging them is proposed as a loop-back. | 2.2; 6.2 |
| R1-7 | major | Fixed | Added a feature table with meanings and ranges (1.1), referenced from 2.2. | 1.1; 2.2 |
| R1-8 | minor | Fixed | Restated G1–G4 in one line at the top of 2.2. | 2.2 |
| R1-9 | minor | Fixed | The file's MD5 is asserted on load. | 2.1 |
