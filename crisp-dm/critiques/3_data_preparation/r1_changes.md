# Changes after round 1 critique: CRISP-DM · 3. Data Preparation

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | blocking | Fixed | Defined the scoring time explicitly. The data records only the booking day, so a block is known by the end of that day, and the model scores at the end of the booking day. The deployment uses a daily batch (6.1, step 4), and the app asks for the block size. Measured the dependence: dropping batch_size costs 0.0016 test AUC (5.1 ablation). | 3.3 definition; 6.1 step 4; 5.1 ablation; scorecard row 'usable at booking time' |
| R1-2 | major | Fixed | Linked to the 2.4 evidence: 31,994 exact copies; 95% of copy groups have one outcome. Stated the consequences: copies stay on one side of the time split; calibration folds keep blocks together (4.4); the boosting model's internal early stopping is off because its random hold-out would split blocks (3.5 code comment, 4.4). | 3.3 block-size text; 3.5 pipeline code; 3.5 description |
| R1-3 | minor | Fixed | The 3.1 cell prints the counts excluded by the departure rule (322 training, 259 validation), and the text cites them. | 3.1 code + text |
| R1-4 | major | Fixed | Added cleaning-report rows for the Non Refund pattern and for the price's uncertain timing, with decisions and links to 2.4 and 5.1. | 3.2 cleaning report |
| R1-5 | minor | Fixed | Stated that no synthetic or resampled records are created; the booking-night rows in 3.4 are the only generated records. | 3.3 intro |
| R1-6 | major | Fixed | Added a data dictionary of all 18 inputs (type, range or levels, missing %) and separate counts: 91,358 in the three sets, 27,852 only scored in the cost model. | 3.5 code + description |
| R1-7 | minor | Fixed | Explained the 93-booking gap (day-use test bookings occupy no night; now printed) and said where the validation nights are used (the 5.1 independence check). | 3.4 code + text |
