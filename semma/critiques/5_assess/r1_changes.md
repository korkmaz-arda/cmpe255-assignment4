# Changes after round 1 critique: SEMMA · 5. Assess

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | blocking | Fixed | Corrected: at 0.16 the champion catches far more rain but has more false alarms (24% vs 16%). Added a cutoff that issues the same number of warnings as persistence (0.37): 67% caught vs 44%, and 9.4% false alarms vs 16.1%, a win on both counts. | 5.4 code + text |
| R1-2 | major | Fixed | Rewrote 5.1: the KS cutoff weighs the two error rates equally, which at this rain rate treats one miss like about 3.7 false alarms (printed). | 5.1 |
| R1-3 | minor | Fixed | Each model is now compared at its own KS cutoff, with the share of days flagged. Climatology flags 56% at 0.19. | 5.1 code + text |
| R1-4 | major | Fixed | Added the number of rainy days and week-resampled 95% ranges for every station's AUC. The coastal explanation is labelled a hypothesis. | 5.3 code + text |
| R1-5 | major | Fixed | Shows all 48 stations in a dot plot with persistence, plus predicted vs actual rates. Lists the under- and over-predicted stations (21 more than 2 points low, e.g. Penrith −9.8; 2 high). | 5.3 |
| R1-6 | major | Fixed | Added an 'always dry' row to the test cutoff table, with the sentence that misclassification flatters doing nothing. | 5.4 |
| R1-7 | minor | Fixed | Added a seed check and a week-block range for boosting minus the network (+0.002, −0.001 to 0.005): effectively tied. The tie-break is stated. | 4.6; 5.1 |
| R1-8 | minor | Fixed | Printed Melbourne's day count, validation mean predicted vs actual, and the share of rain caught at both cutoffs. | 5.3 code |
| R1-9 | minor | Fixed | Added persistence as a point on both charts. | 5.2 |
| R1-10 | minor | Fixed | Stated that the cutoff came from the earlier fit and that test calibration (22.5% vs 22.9%) shows the refit didn't shift the probabilities. | 5.4 |
| R1-11 | major | Fixed | Added a glossary at the start of 5.1, and kept only short summary tables in the text. | 5.1; 5.4 |
| R1-12 | minor | Fixed | Wrote 'at all 48 stations with at least 100 validation days'. | 5.3 |
