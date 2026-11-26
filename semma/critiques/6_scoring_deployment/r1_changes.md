# Changes after round 1 critique: SEMMA · 6. Scoring and Deployment

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R1-1 | major | Fixed | Rewritten: Darwin's last row (25 June) has no recorded outcome; the other stations' outcomes are known. | 6.2 |
| R1-2 | major | Fixed | The scoring script is printed in the notebook, and its docstring and 6.2 give the input rules (columns, missing values, previous day, unseen station). | 6.2; score_rain.py |
| R1-3 | major | Partially fixed | model_meta.json now stores a SHA-256 of semma_prep.py and the Python, scikit-learn, numpy, pandas and joblib versions. Pinning REPO_RAW to a commit is not possible before the commit exists; the hash lets a scorer detect a changed prep file. | 6.1 |
| R1-4 | major | Fixed | States which fit is deployed (2008–2015), why the test period was kept out, why the cutoff carries over (test calibration), and that a refit including 2016–17 is the first step of retraining. | 6.1; meta |
| R1-5 | minor | Fixed | Cited the calibration results (validation 19.6% vs 21.2%; test 22.5% vs 22.9%). No class weighting is used. | 6.1 meta; 5.3; 5.4 |
| R1-6 | major | Fixed | Added a persistence-warning column to the example, guidance on choosing a cutoff, and a monitoring and retraining note. | 6.2 |
| R1-7 | minor | Fixed | The parity check merges on date and station. The reload check uses the full test set. | 6.1; 6.2 code |
| R1-8 | minor | Fixed | Added the Perth date and glossed pipeline and cutoff. | 6.1; 6.2 |
