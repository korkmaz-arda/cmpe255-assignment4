# Changes after round 1 critique: SEMMA · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Logistic regression, the tree and the network (settings from 4.2–4.4) are now fitted on the 9 am inputs and added to the 5.1 comparison, with bootstrap gaps in 4.6. Boosting beats logistic (+0.027) and the tree (+0.054) and ties the network (+0.000, −0.003 to +0.003); boosting is kept on the tie (no seed, handles gaps). | 4.6 code + text; 5.1 |
| R1-2 | major | Fixed | Added yesterday's readings (3 pm humidity, cloud, pressure and temperature, sunshine, gust, maximum temperature, and 24-hour changes in 9 am pressure and humidity) via semma_prep.add_lags, and tested them on validation: +0.002 AUC (−0.002 to +0.005), so the deployed model is unchanged. | semma_prep.py; 3, 4.6 code + text |
| R1-3 | major | Fixed | The summary and 5.4 now present the planned KS-cutoff results (81% caught, 31% false alarms, 42% of days warned) next to the default, and call the default-cutoff figures indicative. Confirmation on newer Bureau data is left as the limitation already listed in 5.5. | Summary; 5.4 |
| R1-4 | minor | Fixed | The summary now says 'catches more rain with a lower false-alarm rate', gives both warning volumes, and notes that the default rule was settled after a look at the test period. | Summary |
| R1-5 | minor | Fixed | 1.2 now prints the share of target days whose rain reading may be a two-day total (1.0%), and 5.5 cites it. | 1.2 code; 5.5 |
| R1-6 | minor | Fixed | Year-to-year changes are given as 0.009 and 0.001, as printed; the docstring example is --cutoff 0.32. | 5.4; score_rain.py |
| R1-7 | minor | Fixed | Now 'twice the largest change is 0.018, and the threshold has a floor of 0.02'. | 6.2 |
| R1-8 | major | Partially fixed | The target definition is now stated in full only in 1.1 (the summary points to it, and 4.1 no longer repeats it). Moving the full-model tuning tables to an appendix was declined: the morning model reuses their settings and helper functions, so they must run first. | Summary; 4.1 |
| R1-9 | minor | Fixed | Added to 5.5 as a deployment risk, and 6.2 says warnings on rows with previous_day_in_file = 0 are lower confidence. | 5.5; 6.2 |
