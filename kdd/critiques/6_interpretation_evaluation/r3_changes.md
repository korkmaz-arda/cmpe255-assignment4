# Changes after round 3 critique: KDD · 6. Interpretation / Evaluation

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | H3 and the G4 sentence are now based on the held-out table: largest lift 1.35 (electric and explicit), 1.10 for sound alone, so no audio-only subgroup raises the chance by more than 10%. The code prints these. | 6.1 code; 6.1, 6.2 text |
| R3-2 | major | Fixed | Planned checks come from the half-A ranking only; 'live' is flagged post hoc in the table and reported separately, not counted in '7 of 13'. | 6.1 code + text |
| R3-3 | major | Fixed | The multi-genre rule is stated (mean of the song's ranks), the full-data base rate is explained (3.3), and the change in list and pass count from the earlier draft is explained. | 6.1, 6.2 text; 3.3 |
| R3-4 | minor | Fixed | 6.2 gives each hypothesis's original wording and threshold, marks the later numeric criterion for H1, and says the earlier '1.3' for H3 was a misquote of 5.2's 1.5; verdicts are given under both. | 6.2 text |
| R3-5 | minor | Fixed | Now 'in 90% of the 100 resamples, NMI is between 0.38 and 0.44'. | 6.1 text |
| R3-6 | minor | Fixed | A note under the crosstab says C5 = grindcore (median 110 s) and C11 = comedy (speechiness 0.51, non-style, so only grindcore leaves the style-only comparison); also printed by the code. | 6.1 code + text |
| R3-7 | minor | Fixed | Replaced the powerless per-genre test with a family-level permutation test of same-family neighbours: four families are coherent (classical, electronic, rock & metal, Latin), pop, jazz/soul/funk, hip-hop and reggae are not. | 6.1 code + text; 6.2 |
| R3-8 | minor | Fixed | Crosstab columns carry the cluster labels; the four measures are glossed at the end of 6.1. | 6.1 code + text |
| R3-9 | minor | Fixed | Pachet and Roy (2008) are named inline; Tzanetakis and Cook (2002) are cited for tempo/rhythm as a weak genre cue, which agrees. | 6.2 text |
| R3-10 | minor | Fixed | The held-out check now also uses Bonferroni-corrected intervals for the 13 planned checks; all 7 passes survive. | 6.1 code + text |
