# Changes after round 3 critique: SEMMA · 4. Model

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | minor | Fixed | Persistence's misclassification is printed from scores(); the prose uses the printed 22.8% (persistence now uses the published RainToday, R3-3 of Explore). | 4.6 code; 4.1, 4.6 text |
| R3-2 | major | Fixed | Adopted one rule for every family: the simplest setting within 0.002 AUC of the family's best. The boosting grid now runs 15–255 leaves, 300/600 trees and rates 0.05/0.1; the morning grid 15–63 leaves with the same options. Full model: 31 leaves, 300 trees, rate 0.1. Morning model: 15 leaves, 300 trees. | 4.2–4.6 code + text |
| R3-3 | major | Fixed | The reduced logistic model now uses imputed_inputs(linear=True, numeric=reduced). Gap rerun: +0.010 (0.007 to 0.012). | 4.6 code + text |
| R3-4 | minor | Fixed | Under the 0.002 rule the tied settings are named as tied (tree depths 8 to unlimited, boosting 31 to 255 leaves) and the simplest is picked. 'Up to' removed. | 4.3, 4.5 text |
| R3-5 | major | Fixed | The deployed model now has its Brier score (0.119), misclassification at 0.5 (16.6%) and its AUC gap to climatology with a block-bootstrap range (+0.180, 0.154 to 0.205), all printed. | 4.6 code + text |
| R3-6 | minor | Fixed | CHAMPION renamed FULL; rows read 'full model minus ...'; 'champion' is no longer used. Labels are 'deployed (morning) model' and 'full model (reference)'. | 4.6, 5 code + text |
| R3-7 | minor | Fixed | 4.1 now opens with the two kinds of model, says the 3 pm readings fall inside the 9 am–9 am target, and glosses 'linear-safe'. | 4.1 text |
| R3-8 | minor | Fixed | The odds-ratio note now mentions Pressure3pm (0.70) and the rain 'filled' flag (1.15), says what the flag reflects (recording, not weather), and that only a flag's direction is read. (The missing-gust-direction flag no longer exists in its old form, Modify R3-2.) | 4.2 text |
| R3-9 | minor | Fixed | Boosting reruns dropped; the network's 3-seed mean (0.898) is compared with boosting's single deterministic AUC (0.9008). | 4.6 code + text |
| R3-10 | minor | Fixed | Added: many settings were compared on 2015, so the winners' validation scores are slightly optimistic; the test period gives the unbiased figure. | 4.6 text |
