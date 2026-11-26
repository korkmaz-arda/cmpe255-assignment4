# Changes after round 2 critique: SEMMA · 3. Modify

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | blocking | Fixed | For logistic regression and the network, the 9 am parent of each difference is dropped (Humidity9am, Pressure9am, Temp9am, MinTemp), so no column is an exact linear combination of others. Trees keep all inputs. | semma_prep (drop); 3.5; 3.6; 4.2; 4.4 |
| R2-2 | major | Fixed | One flag per instrument (11): rain covers RainToday, pressure and cloud are one flag each. The text notes that a never-recording station's flag is constant and acts as a station marker. | semma_prep.FLAG_GROUPS; 3.2 |
| R2-3 | major | Fixed | Added an 'unusual pressure change' input (the size of the departure from the station-month's usual change) for the linear models, and stated the U-shape. | semma_prep; 3.5 |
| R2-4 | major | Fixed | Gave the evidence (post-gap inflation 1.79× and 2.87×, 2.4) and extended the masking to Rainfall/RainToday, with counts printed (2,902 and 1,505). | 2.4; 3 |
| R2-5 | minor | Fixed | Changed the rule to |skew| > 1 for non-negative amounts and applied it consistently (Rainfall and Evaporation qualify; the wind speeds don't). | 3.4 code + text |
| R2-6 | minor | Fixed | Printed a table per direction column: calm (speed 0), missing with speed above 0, and missing with speed missing, each with its rain rate. Calm is defined for gusts too. | 3.3 |
| R2-7 | minor | Fixed | Restored native_inputs() and printed the size of all three versions; the columns are listed by role. | 3.6 |
| R2-8 | minor | Fixed | Labelled the figures as single-input AUC, stated the okta scale, explained the morning model (1.1), and corrected the sharp-fall sentence (U-shape). | 3.1; 3.3; 3.5 |
| R2-9 | minor | Fixed | Noted that the ranges are optimistic (days aren't independent) and printed the count of cloud code 9 (3). | 3.5; 3 |
