# Changes after round 1 critique: SEMMA · 3. Modify

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | One flag per source variable, only where at least 1% is missing: 13 flags instead of 27. The wind directions get calm/missing flags instead. | semma_prep; 3.2; 3.6 |
| R1-2 | major | Fixed | Calm (speed 0) and unrecorded directions are coded as sin = cos = 0 plus a calm or missing flag. The sine and cosine are no longer imputed separately. | semma_prep.add_features; 3.3 |
| R1-3 | major | Fixed | Derived differences are now computed from the filled parent readings inside the imputer (checked in code). | semma_prep.StationMedianImputer; 3.2 |
| R1-4 | major | Fixed | Rephrased: an informative missing-data flag is legitimate (it describes today's collection), while leakage would mean future information. | 3.1 |
| R1-5 | major | Fixed | Added counts and 95% ranges to the pressure-change table. The front-passage reading is labelled an untested hypothesis, and the unexplained sharp-fall pattern is noted. | 3.5 code + text |
| R1-6 | major | Fixed | Showed skew for all numeric inputs with a |skew| > 2 rule. Explained the remaining rainfall skew (zero days, covered by RainToday). | 3.4 code + text |
| R1-7 | minor | Fixed | The change log is now a roles table listing every column (target, time ID, inputs, replaced raw columns, derived, rejected). | 3.6 |
| R1-8 | minor | Fixed | Acknowledged that afternoon humidity dominates and that humidity change is weaker alone, kept for its added value in combination (shown by the logistic odds ratio of ×1.5). | 3.5; 4.2 |
| R1-9 | minor | Fixed | Corrected the counts (30 stations record Sunshine, 37 Cloud; now printed) and the okta scale, and pointed to the 2.5 ranking. | 3.1; 2.4 table |
| R1-10 | minor | Fixed | Added a closing line on which afternoon features should add to persistence, tested by the morning model in 4.6. | 3.5 |
| R1-11 | minor | Fixed | Glossed skew, standardisation and single-input AUC. The fill shares are a table. | 3.2; 3.4; 2.5 |
