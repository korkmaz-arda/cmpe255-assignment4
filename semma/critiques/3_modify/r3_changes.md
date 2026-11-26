# Changes after round 3 critique: SEMMA · 3. Modify

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | Linear models now use OneHotEncoder(drop='first'): Adelaide is the reference (48 station columns). The text says the model is penalised and station coefficients are not interpreted, and that an unseen station is treated like the reference by those models. | 3.6 code; 3.3, 4.2 text |
| R3-2 | major | Fixed | The direction 'missing' flag is now set only when the direction is missing but a speed above 0 was recorded (41–52 days); WindGustDir_calm is dropped. Column counts updated (95 / 90 / 35). | semma_prep.py; 3.3, 3.6 |
| R3-3 | major | Fixed | Printed rain rate by fifth of the unusual pressure change (19% to 32%) and its single-input AUC (0.57 vs 0.58 raw). The text says the median is learned in the pipeline on training only, that raw + distance gives a V-shape, and that boosting uses the raw value. | 3.5 code + text |
| R3-4 | minor | Fixed | Both rows are reported: calm mornings drier (18.0%), calm afternoons rainier (32.6%), so the flags stay separate. | 3.3 text |
| R3-5 | minor | Fixed | Rewritten: the remaining skew comes from the 63% of dry days; the log input plus RainToday cover most of it, and trees split on the zeros directly. | 3.4 text |
| R3-6 | minor | Fixed | The printout now says 'the day before has no reading (multi-day totals: 1.79x and 2.87x the usual, 2.4)'; 'missing day' is defined in 2.4. | 3 intro code; 2.4 text |
| R3-7 | minor | Fixed | The roles table prints in full (max_colwidth None, with counts), and a change-log table lists step, columns, count and reason. | 3.6 code |
| R3-8 | minor | Fixed | The column arithmetic is shown for each version (34 + 1 + 11 + 49 = 95; 95 − 4 − 1 = 90; 34 + 1 = 35), and the 'temp' flag group is defined (the four temperatures). | 3.6 text; 3.2 text |
| R3-9 | minor | Fixed | Added the one-line AUC definition, including that a falling input counts as well as a rising one. | 3.5 text |
| R3-10 | minor | Fixed | Rejected is now split: linear models only (the four 9 am parents); replaced everywhere (raw Rainfall, Evaporation, RainToday, compass text). | 3.6 text |
