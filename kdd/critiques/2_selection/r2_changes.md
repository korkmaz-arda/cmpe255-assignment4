# Changes after round 2 critique: KDD · 2. Selection

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Stated the rule: a song under several genres is ranked within each and gets the mean percentile (3.3); 'same song' = same track name and artists ignoring case and spaces. | 2.2 text; 3.3 code |
| R2-2 | major | Fixed | Model estimates now has a consequence line: profiles describe Spotify's representation of music, G3 links may be model artefacts, and the feed can't be used to re-collect. | 2.2 text |
| R2-3 | major | Fixed | A table names the lowest and highest median genres and the most zero-heavy ones; the bullet now says the differences 'may largely reflect the collection', cites the 37% duplicate-zero finding, and ends with a consequence line. | 2.2 code + text |
| R2-4 | major | Fixed | Added a 'zero-heavy genres' bullet: after dedup the median genre has 3% zeros, only 2 have more than half (Iranian 65%), and G4 ranks only played songs (at least 304 per genre). | 2.2 text; 3.3 code |
| R2-5 | minor | Fixed | The MD5 is now computed on whichever copy is read, local or downloaded, and the data is parsed from those bytes. | 2.1 code |
| R2-6 | minor | Fixed | Uses the bias-corrected V (Bergsma) on one row per track and genre (key 0.08, mode 0.25), and says the two aren't directly comparable; key is described as adding little at genre level. | 2.2 code + text |
| R2-7 | minor | Fixed | Shows the column barely varies (89% of rows are 4/4) and that invalid values cluster in beatless or irregular genres (sleep 195, comedy, ambient, classical, grindcore). | 2.2 code + text; 3.2 |
| R2-8 | minor | Fixed | Leaving key out of the G3 rules is now stated as a scope choice. | 2.2 text |
| R2-9 | minor | Fixed | Added a consequence line: popularity reflects 2022 listening, favours recent releases, no trend claims. | 2.2 text |
| R2-10 | minor | Fixed | Popularity is defined where it is first used in 2.2. | 2.2 text |
| R2-11 | minor | Fixed | 'Exactly 1,000'. The G1–G4 line moved under the 2.2 heading, with a note that G3 and G4 split the brief's third goal. | 2.1, 2.2 |
| R2-12 | minor | Fixed | One statement per line; imports at the top; popularity extremes and Cramér's V / time-signature results shown as small tables. | 2.2 code |
