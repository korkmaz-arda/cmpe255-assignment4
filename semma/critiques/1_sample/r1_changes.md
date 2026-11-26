# Changes after round 1 critique: SEMMA · 1. Sample

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Restated the target as more than 1 mm in the 24 h from 9 am today to 9 am tomorrow, and flagged that the 3 pm inputs fall inside that window (partly a nowcast). The use case is changed to an afternoon decision. Added a morning-only model (inputs known by 9 am) as a true forecast, reported in 4.6 and 5.4. | 1.1; roles table; 4.6; 5.4 |
| R1-2 | major | Fixed | Counted the causes: 3,251 next-day rain reading missing, 8 last day of record, 8 next date missing; also by year. The claim is rewritten. | 1.2 code + text |
| R1-3 | minor | Fixed | Named the 2015–16 El Niño as the likely cause of the dry 2015 spring. Committed to a year-by-year check in Assess (2016 vs 2017 AUC reported in 5.4). | 1.3; 5.4 |
| R1-4 | minor | Fixed | Cloud is now ordinal 0–8, with 9 = sky obscured. The 3 cases of 9 are set to missing in Modify. | roles; 2.4; semma_prep |
| R1-5 | minor | Fixed | The file's MD5 is computed and asserted after loading. | 1.1 code |
| R1-6 | minor | Fixed | Date is labelled time ID. RainToday is marked as redundant with Rainfall, kept on purpose as the persistence signal. | roles table; 1.1 |
| R1-7 | minor | Fixed | Showed df.head(3).T. Glossed the measurement levels, MD5 and the Class A pan. | 1.1 |
| R1-8 | minor | Fixed | Quantified persistence on training (76.1% accurate, catches 46.2%, false alarms on 15.2%; always-dry 77.5%). Stated that a missing RainToday counts as dry. | 1.3 code + text |
