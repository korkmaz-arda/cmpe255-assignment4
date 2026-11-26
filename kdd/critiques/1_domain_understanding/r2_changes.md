# Changes after round 2 critique: KDD · 1. Domain Understanding and Goals

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Moved 'brazil' to national/regional and 'afrobeat' to jazz, blues, soul & funk; 'kids, comedy & stage' is now a non-style group (NON_STYLE is every '(non-style)' family). Added a note that instrument labels (acoustic, guitar, piano) count as styles. Now 9 style families and 3 non-style groups. | 1.1 code + text |
| R2-2 | major | Fixed | The table has separate 'documented range' and 'observed in this file' columns (observed values printed in 2.1). Time signature 0/1, tempo 0 and loudness above 0 dB are flagged and pointed to 3.2. | 1.1 table; 2.1 code |
| R2-3 | major | Fixed | Minimums stated (rules ≥ 3% support, subgroups ≥ 300 songs); multiple testing controlled by a Bonferroni correction (5.3) and the held-out check (6.1); ties at the top-quarter cut are defined in 3.3 (ties share a rank). | 1.2; 3.3; 5.3 code |
| R2-4 | major | Partially fixed | The popularity prior now cites Pachet and Roy (ISMIR 2008). The disputed placements are stated as our judgement, with Every Noise at Once named as the reference to check against; we say plainly that we did not check them systematically. | 1.1 text |
| R2-5 | minor | Fixed | One sentence of reasons per threshold (lift 1.2 = 25% to 30%; 0.83 = 1/1.2; confidence 0.6 = most covered songs; lift 1.5 = 50% more often). Says which were set before results (rule thresholds, 300 minimum) and which were added during review (G4 bar, G2 bands, Bonferroni). | 1.2 text |
| R2-6 | minor | Fixed | G1 states the expected answer (energy and acousticness first; tempo should matter). G2 has stability bands: median ARI ≥ 0.8 stable, 0.5–0.8 moderately stable, below 0.5 unstable, disclosed as added during review. | 1.2 table |
| R2-7 | major | Fixed | Added a glossary under the table: support, confidence, lift, held-out artists, resampling. | 1.2 text |
| R2-8 | minor | Fixed | The family table is one row per family, sorted by size; the takeaway says 6.1 uses size-aware measures (ARI, NMI) and a size-aware chance test. | 1.1 code + text |
| R2-9 | minor | Fixed | Added: search results are ranked by Spotify, so each genre's sample likely leans to better-known tracks, and G4 compares within this sample only. | 1.1 limits |
