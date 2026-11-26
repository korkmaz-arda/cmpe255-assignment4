# Changes after round 1 critique: CRISP-DM · 4. Modeling

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Wrote the selection rule into 4.2: highest mean AUC; within 0.002, the lower mean Brier wins. Re-run with the new grid, the chosen setting has both the best mean AUC (0.750) and no rival within 0.002. The assessment table claims only what the grid shows. | 4.2 rules; 4.3 choose(); 4.4 text and table |
| R1-2 | major | Fixed | Tested the hypothesis. Scaling fitted on 5 folds by block reaches 9/10 groups (vs 1–2/10 on random folds), and a time-ordered calibration on the last 3 months also reaches 9/10. Decision by a stated rule: Platt on block folds (Brier 0.160), now used in the final model. | 4.4 calibration cell + text; Phase 5 make_final |
| R1-3 | major | Fixed | Internal early stopping is turned off. The number of trees (150/300/600) is now a grid parameter chosen with the time-based folds, and the model description reports the trees kept (150). | 3.5 pipeline; 4.3 grid; 4.4 model description |
| R1-4 | major | Fixed | Added week-block bootstrap ranges for the AUC gaps in each validation period: vs logistic regression (+0.059 and +0.018, both above 0), vs lead time only (+0.066 and +0.070), and vs the runner-up setting (+0.004 and +0.002, ranges include 0). The text says which gaps are real. | 4.4 new cell + text |
| R1-5 | major | Fixed | Added a model description: trees, leaves and leaf size; the top permutation importances on validation; and the logistic odds ratios as a reference, with a plain-language summary. | 4.4 new cell + text before the assessment table |
| R1-6 | major | Fixed | Mean predicted vs actual is reported per period for every grid row and for the chosen model (−3.6 and −1.0 points), and translated into rooms on a 300-booking night. The ranking choice is justified: AUC to rank, Brier tie-break for the level, and calibration to fix the level. | 4.3 grid columns; 4.4 level table + text; 4.2 rule |
| R1-7 | minor | Fixed | Added autumn cancellation rates for 2015 vs 2016 at leads up to 90 days (city 25.9→29.6, resort 18.1→19.8). The drop-one check now runs on both periods. With the leak-free trees the evidence is weaker and mixed, and the text says so honestly: the week helps slightly in Mar–Jul and hurts the level in Aug–Dec. The decision rests on the 4.2 input rule. | 4.4 drop-one and autumn cells + text |
| R1-8 | minor | Fixed | Numbers are rounded, and the raw-score calibration table is displayed with a gap column. The text names the groups that miss and the direction (group 5 low, group 10 high). | 4.4 calibration cell + text |
| R1-9 | minor | Fixed | Added glosses for log-odds, Brier score (with a pointer to 1.3), Platt and isotonic scaling, and blocks. | 4.1, 4.2, 4.4 text |
| R1-10 | minor | Fixed | Only the expected 'Found unknown categories' warning is silenced. The text states that every model fixes its seed (SEED). | 4.3 code; 4.1 text |
