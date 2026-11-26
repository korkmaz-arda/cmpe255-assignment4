# Changes after round 2 critique: SEMMA · 4. Model

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | The sentence now ends at 'carry real signal where recorded', and says the test doesn't show the flags add anything. | 4.6 |
| R2-2 | major | Fixed | Reported the like-for-like comparison: morning model vs persistence +0.190 (0.177–0.202), next to the full model's +0.248. The morning model is now the deployed model. | 4.6; 5.4 |
| R2-3 | minor | Fixed | Labelled the split of the full-vs-morning gap as untested. | 4.6 |
| R2-4 | minor | Fixed | The headline AUC is printed from results (0.9021), and the text uses four decimals. | 4.6 |
| R2-5 | minor | Fixed | Stated that boosting is deterministic here, re-ran only the network over seeds (mean 0.8975), and noted its first run was a lucky draw. | 4.5; 4.6 |
| R2-6 | minor | Fixed | Applied a rule (shallowest depth within 0.0005 AUC) and printed the fitted tree's actual depth and leaf count (15, 350). | 4.3 |
| R2-7 | minor | Fixed | The rules table shows all 8 leaves. | 4.3 |
| R2-8 | minor | Fixed | Defined nowcasting, glossed the filled flags, and restated the target window. | 4.6; 3.2 |
| R2-9 | minor | Fixed | Added: at 0.5 the full model misclassifies 13.2% vs 22.8% (persistence) and 21.2% (always dry). | 4.6 |
| R2-10 | minor | Fixed | Noted that 'best' holds at learning rate 0.05 and that top settings are within noise; the grid now favours 127 leaves. | 4.5 |
