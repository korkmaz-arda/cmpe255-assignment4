# Verification: SEMMA · 4. Model, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:15 UTC · cost $0.13 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Eight of ten issues are resolved. R3-2 is only partly resolved: the grids are wider and a stated rule is adopted, but the full grid's best (255 leaves) is still at the edge. The text then claims the grid 'brackets the best', which is false, and the morning grid still bottoms out at 15 leaves. The revision also adds small problems: a circular noise justification, a loose 'same AUC' claim for logistic C, a 'cheapest' claim that fit times don't support, and process narration at the end.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | Code: pers_mis = scores(y_val, persistence)[...]; print uses {100*pers_mis:.1f}% -> 22.8%. Table and prose both say 22.8% and 0.228 consistently (persistence redefined from raw RainToday). |
| R3-2 | yes | partially_resolved | The grid now spans 15–255 leaves, 300/600 trees and rates 0.05/0.1, with the rule 'simplest within 0.002'. But 255 leaves is still the top AUC (0.9013) and the grid edge, and rate 0.1 was tried only at 31 leaves/300 trees. The morning grid has 15 leaves as its smallest and the pick, so it is still at the lower edge (no 7/8 leaves), and rate 0.1 is tried only once there. The text's claim 'the grid brackets the best' is false for 255 leaves, where the best sits at the edge. The rule, though, makes the edge less important. |
| R3-3 | yes | resolved | lr_red = Pipeline([("prep", imputed_inputs(numeric=reduced, linear=True)), ...]); text says 'both on the same input versions as the full models'. The gap was rerun (+0.0096). The input list is still hand-built (reduced + Location + month), but the preparation now matches. |
| R3-4 | yes | resolved | Tree: 'Depths 8 to unlimited are therefore tied, and the rule keeps the shallowest, depth 8'. Boosting: 'Everything from 31 leaves at rate 0.1 up to 255 leaves lies within 0.002 of the best... the top of the grid is flat.' 'Up to' was dropped as a peak claim. |
| R3-5 | yes | resolved | The deployed model section now prints 'Brier 0.119, misclassification at 0.5 16.6%' from scores(), and 'deployed (morning) model minus climatology: AUC +0.180 (95% range +0.154 to +0.205)' with a block bootstrap. |
| R3-6 | yes | resolved | CHAMPION -> FULL; table rows 'full model minus ...'; headings 'The full model (reference)' and 'The deployed (morning) model'. No 'champion' left in the text. |
| R3-7 | yes | resolved | 'The target is rain from 9 am today to 9 am tomorrow, so the 3 pm and end-of-day readings fall inside it (1.1).' and 'linear-safe inputs: imputed, scaled, with the skewed amounts log-transformed, missing values flagged...'. |
| R3-8 | yes | resolved | Odds-ratio bullets: 'Pressure3pm is the third-strongest input' (0.70). rain_filled flag 1.15 'reflects how the data was recorded... not the weather'; 'only the direction is read'. The gust-direction flag has gone from the table. Minor quibble: Pressure3pm is listed third in the table, but the text calls it third-strongest, which is acceptable. |
| R3-9 | yes | resolved | net_seeds computed for the network only; the print compares it with 'boosting (the same on every run): {results[top_boost]['AUC']}'. |
| R3-10 | yes | resolved | 'Many settings were compared on 2015, so the winners' validation scores are slightly optimistic. The untouched test period (5.4) gives the unbiased figure.' |

## New problems introduced by the revision

- The text says 'The grid brackets the best', but the best AUC (255 leaves, 0.9013) is at the grid's upper edge. The claim contradicts the grid and the code comment.
- The 4.2 prose says 'the week-resampled ranges in 4.6 are at least ±0.003 wide', but the network gap range is -0.000 to 0.006, which is ±0.003 around 0.003. That is borderline support. The rule is justified by an argument, not a computed test, and the text justifies the 0.002 threshold circularly.
- The logistic regression tie-break picks C=0.01. Its AUC (0.8746) is 0.0014 below the best, and 'All three settings give the same validation AUC (0.875–0.876)' is slightly off, since C=0.01 is 0.8746. The odds ratios also now come from a heavily penalised model.
- The text 'The full model... 31 leaves, 300 trees, learning rate 0.1' sits next to 'it is the best family (AUC 0.897–0.901)'. Boosting 255 leaves is 0.9013. This is minor, but 'the best' is in tension with the 'cheapest tied' rule.
- Fit-time numbers are noisy and non-monotonic (31 leaves at 300 trees takes 20.5 s, yet 255 leaves takes 13.9 s). The text uses fit time (28 s against 5 s) with no comment, and the 'cheapest tied setting' claim for boosting is not backed by the printed times (31/300/0.1 takes 27.8 s, the slowest).
- The closing sentence, 'The settings differ from earlier drafts of this notebook... the notebook was rerun end to end', is process narration that does not belong in the deliverable.
- The 4.4 text says 'All four settings land at AUC 0.895–0.898', and top_net is chosen as the smallest network within TOL. The (16,) network at 0.8953 is 0.0028 below the best, so it is correctly excluded, but the 'smallest' print is in unordered NETS dict order. This is fine only by luck of listing order.
