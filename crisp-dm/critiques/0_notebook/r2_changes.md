# Changes after round 2 critique: CRISP-DM · whole notebook

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | 6.1 step 6 now targets the riskiest 30% of individual bookings, and a new step 7 runs the block-terms test, randomised by agent, owned by the sales manager, with its own log. | 6.1 |
| R2-2 | major | Fixed | The 6.2 business-alarm table now includes the per-night flat rate and the alarm uses it: logistic regression is dearer in four hotel-months and the alarm fires once (City, end of August), which the text reports. The 5.3 go and revert rules name the per-night rate. model_meta.json saves its widening factor, and the app's 'Plan a night' page shows both flat-rate levels. | 6.2 code + text; 5.3; 6.1 code; app/app.py |
| R2-3 | major | Fixed | Added italic 'Diagnostics (safe to skip)' takeaways under the sensitivity/decomposition/counterfactual outputs and under the validation-night cost table. | 5.1 |
| R2-4 | minor | Fixed | 5.2 'Results moved during review' now ends with the per-night figures (19–25% and 31–36%). | 5.2 |
| R2-5 | minor | Fixed | 1.3's cost criterion now notes that a second, fairer per-night baseline was added in 5.1 after review, and that the criterion is reported against both. | 1.3 |
| R2-6 | minor | Fixed | The success rule is now significance alone (two-sided, 5%), with 80% power for a 3.4-point drop; 5.1, 5.3 and 6.2 use 3.4. | 5.1, 5.3, 6.2 |
| R2-7 | minor | Fixed | Removed the leftover 'Reminder test size' heading. | 5.1 |
| R2-8 | minor | Partially fixed | 6.1 now prints the app's preparation code (features.prepare), and 5.1 says plainly that Colab runs fetch the helper files from the main branch, so later changes there could change results. Pinning REPO_RAW to a commit is declined: the helper files and the notebook are committed together, so the pin could only point to a commit made after this one; it is left for the first tagged release. | 5.1; 6.1 code |
