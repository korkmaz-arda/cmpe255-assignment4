# Changes after round 2 critique: SEMMA · 1. Sample

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Added a 'known by' column from the BoM notes: MaxTemp, Sunshine and the gusts cover the 24 h to midnight, and the 3 pm readings fall inside the window. Consequence: the deployed model is now the MORNING model (inputs known by 9 am, a true forecast), and the full model is kept as a reference. | roles table; 1.1; 4.6; 5.4; 6 |
| R2-2 | minor | Fixed | Shows the share without a target by year (1.1–3.7%, highest in 2015) and by station (0–24%, Melbourne), and rewords the claim. | 1.2 |
| R2-3 | minor | Fixed | Prints the count of cloud code 9 (3) and states that Modify sets it to missing. | 1.1 |
| R2-4 | minor | Fixed | Prints RainToday missing (1.0% of training days). | 1.3 |
| R2-5 | minor | Fixed | States that persistence is one ROC point (catches 46.2%, false alarms on 15.2%; AUC 0.655) and what beating it means. | 1.3 |
| R2-6 | minor | Fixed | The MD5 is now computed on the bytes actually read, local or downloaded, and asserted in both cases. | 1.1 code |
| R2-7 | minor | Fixed | Added station-share differences between partitions (at most 2.0 and 1.4 points) and cited the BoM Annual Climate Statement 2015 for the El Niño. | 1.3 |
| R2-8 | minor | Fixed | Deleted the wide df.head() cell; only the transposed view remains. | 1.1 |
| R2-9 | minor | Fixed | Named and glossed the ranking measures. | 1.3 |
