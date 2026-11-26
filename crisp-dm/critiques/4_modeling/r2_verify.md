# Verification: CRISP-DM · 4. Modeling, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 04:56 UTC · cost $0.05 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Nine of ten issues are resolved in substance. R1-9 is only partly fixed: 'block' and AUC are still thinly glossed. The revision adds a tie-break rule, a calibration test, a bootstrap, a model description and level reporting. New weaknesses: the tree grid's lower edge (150) wins, the Platt-by-block choice rests on a one-group margin and a 9.7-point worst gap, and calibrated level is not re-checked for Mar–Jul."

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | 4.2 states the rule: highest mean AUC, within 0.002 the lower Brier wins. `choose()` implements it. The chosen setting has mean AUC 0.7495, and the next best has 0.7466 (gap 0.0029, so no tie). The text now says 'No other setting is within 0.002 of it'. The old wrong 'best Brier' claim is gone. |
| R1-2 | yes | resolved | The cell tests Platt and isotonic scaling on random folds, on block folds (GroupKFold on batch_id) and on a time-ordered last-3-months fit. Block folds give 9/10 groups for both methods, and the last 3 months gives 9/10 (Platt) and 8/10 (isotonic). Random folds give 1 and 2 of 10. The text says 'The test confirms it.' Platt on block folds is chosen by a stated rule. The one-group edge over raw scores (9 vs 8) is thin. |
| R1-3 | yes | resolved | Tree count (150/300/600) is now a grid parameter. The model description prints 'Boosting: 150 trees'. The assessment table says 'Set by the folds, not by internal early stopping'. The make_boosting code is not shown, so 'early stopping off' cannot be seen here. |
| R1-4 | yes | resolved | A week-block bootstrap table gives 95% ranges for the chosen model against logistic regression, lead time only and the runner-up, in both periods. Examples: 0.059 (0.041 to 0.082) and 0.018 (0.009 to 0.028). The runner-up ranges include 0. The text has a 'Which gaps are real?' list that says which gaps are real. |
| R1-5 | yes | resolved | The new 'Model description' prints trees, leaves and leaf size, and shows permutation importances (lead_time 0.094, agent_id 0.088). It also shows logistic odds ratios (Non Refund 19.4; agents 0.12 to 7.4). Missing: the direction of the lead-time effect, which the critic's example asked for. Minor gap. |
| R1-6 | yes | resolved | The grid has 'pred - actual' columns. The level table shows -3.6 and -1.0 points, which the text turns into about 11 fewer cancellations on 300 bookings. 4.2 justifies the AUC-then-Brier ranking. Caveat: calibration is evaluated only on Aug-Dec, so the final calibrated model's Mar-Jul level is not reported, even though 'Calibration, next, addresses the level'. |
| R1-7 | yes | resolved | The autumn table (city 25.9 to 29.6, resort 18.1 to 19.8, leads up to 90 days) was added. The drop-one check now covers both periods, and the text admits the mixed result: 'In March–July the picture is reversed'. The claim 'January–June arrivals come only from 2016' about the final model is asserted with no output. |
| R1-8 | yes | resolved | Numbers are rounded. The raw-scores calibration table is displayed with a gap column. The text names the misses: 'Group 5 is 5.4 points low and group 10 is 5.3 points high'. |
| R1-9 | yes | partially_resolved | Glosses were added for log-odds ('log of p / (1 − p)'), Brier (with a pointer to 1.3), Platt and isotonic. 'Block' is still not defined in prose: 'copies of the same block' is unchanged, and 'blocks of identical bookings' appears only in a code docstring. AUC is described only as 'AUC measures ranking'. The phrases 'folds by block' and 'resampling noise' are not explained for lay readers. |
| R1-10 | yes | resolved | The code now has `warnings.filterwarnings("ignore", message="Found unknown categories")`. 4.1 says 'All models fix their random seed (`SEED`)'. The permutation importances and the bootstrap also use SEED. |

## New problems introduced by the revision

- The tree grid starts at 150, and 150 wins in both rounds. The optimum is at the grid edge, so fewer trees may do better. The text claims 'Fewer trees do better here' without testing below 150.
- Platt-by-block is chosen over raw scores on a 9 vs 8 groups-within-tolerance edge. Its largest gap is worse (9.7 vs 5.4 points) and its mean predicted level hardly moves (24.6% vs 24.2%). The calibration choice is made and scored on the same Aug-Dec validation data. The Mar-Jul level gap of -3.6 points is never re-checked after calibration, yet the text says 'Calibration, next, addresses the level'.
- The input rule needs a gain 'larger than the resampling noise', but the noise is never measured for the arrival-week comparison. The 0.003 gain is called 'within the noise' by reference to model-vs-model bootstrap ranges that are about 0.01 wide.
- The week-dropping evidence is mixed: it helps the Aug-Dec level and hurts the Mar-Jul level (0.250 to 0.227 against 0.263). The final decision rests on the 2015-vs-2016 autumn comparison, which has two year-points and one lead filter.
- The prose says 'Real in both' and 'Real' for the AUC gaps, but the bootstrap resamples validation weeks only. It ignores variation from refitting the models. The 'chosen ahead' share is 58.2% for the runner-up, which the text handles fine.
- A hard-coded `assert CAL_CHOICE == "Platt, 5 folds by block"` in the notebook makes the rule-based choice brittle. The `make_final` function is defined but never used in this phase.
- The 'rooms per 300 bookings' label and the '3 * ...' formula are unexplained. The text speaks of 'a night with 300 bookings' and 'expecting about 11 fewer cancellations'.
