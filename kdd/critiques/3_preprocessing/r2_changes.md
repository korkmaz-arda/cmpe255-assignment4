# Changes after round 2 critique: KDD · 3. Preprocessing

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | genres_per_id is computed in 3.1 itself, and the number of distinct multi-genre track IDs (16,299) is printed. | 3.1 code |
| R2-2 | major | Fixed | Explicit rule: each song is ranked among the played songs of every genre it is listed under and gets the mean percentile; 11,986 songs are affected. | 3.3 code + text |
| R2-3 | major | Fixed | Added live['popular'] (top quarter) and live['unpopular'] (bottom quarter) with counts (16,927 and 19,441); the text explains why the popular share is 22.1% (ties). | 3.3 code + text |
| R2-4 | major | Fixed | The log now ends with 'popularity analysis: songs with popularity > 0' (76,459). | 3.3 code |
| R2-5 | minor | Fixed | Sorting is stable, by popularity then track ID. | 3.3 code |
| R2-6 | minor | Fixed | Printed within-genre repeats: 13,506 rows, median 6.4% of a genre, but 52% in jazz; the text drops 'a handful' and flags jazz as a caveat. | 3.1 code + text |
| R2-7 | minor | Fixed | Printed the top genres among time signature 0/1 rows and the 4/4 share, and gave the reason for dropping the column rather than setting values to missing. | 3.2 code + table |
| R2-8 | minor | Fixed | Now stated as an untested assumption, with its cost for G4 (the bottom group excludes songs nobody plays). | 3.3 text |
| R2-9 | minor | Fixed | Printed the quartiles of non-zero popularity (23, 39, 53); the chart title uses them and the text gives the takeaway. | 3.3 code + text |
| R2-10 | minor | Fixed | 'Idle copies' replaced by 'unplayed duplicate copies'. | 3.3 text, 6.2 |
