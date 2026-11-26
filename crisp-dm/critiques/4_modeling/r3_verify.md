# Verification: CRISP-DM · 4. Modeling, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 05:31 UTC · cost $0.19 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are fixed with real evidence (R2-1, 2, 3, 4, 6, 7, 8). R2-5 and R2-9 are partial: the week result is overstated with a sign confusion, and 'block' still has no gloss in this section. The revision adds a few overstatements: 'best Brier', 'helps in both periods', and the Aug–Dec bootstrap results that are not discussed.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | Grid is now trees in [25, 50, 100, 150, 300]. The text says "The best settings sit inside the grid. With 25 trees every setting is worse (at most 0.742)". grid_2 agrees: the best 25-tree row is 0.7418. The learning rate is still fixed at 0.05, but the optimum is now bracketed. |
| R2-2 | yes | resolved | fold() gets a known_by argument. Mar–Jul now has 18,110 check bookings, median lead 49 days and 32.2% over 90 days. A lead-band table (0-30, 31-90, 91+) gives AUC and predicted vs actual for both periods. The text states the Aug–Dec limit ("stays short-lead (4% over 90 days)") and concludes "the model under-predicts long-lead bookings". |
| R2-3 | yes | resolved | The calibration cell runs every option on both periods and reports mean pred − actual and largest gap per period. The text says "None fixes the long-lead shortfall. The March–July level stays at least 1.6 points low under every option". Phase 5 tracks it. The column is in cancellations per 300 bookings. The 9.7-point group is no longer relevant because Platt by block was not chosen. |
| R2-4 | yes | resolved | The 4.2 rules now include a "Calibration" bullet: groups in total, then Brier, then largest gap. Applied over both periods. A Brier week-block bootstrap against the runner-up is added (Mar–Jul −0.0078 to −0.0005; Aug–Dec −0.0048 to +0.0001). The bootstrap's Aug–Dec range includes zero and the text mentions only Mar–Jul. The runner-up compared is Platt last-3-months, not Platt by block, which has the lowest Brier overall. |
| R2-5 | yes | partially_resolved | Added the with/without-week bootstrap (+0.004 (−0.002 to 0.010); −0.000 (−0.005 to 0.003)) and the month × year table (Jan–Jun from 2016 only). But the headline "Dropping the arrival week helps in both periods" overstates the result. The Aug–Dec AUC is unchanged and the Mar–Jul gain has a range that includes zero. Mar–Jul mean predicted actually moves 0.292 → 0.289, slightly worse. The text says 'the model with the week is no better, by +0.004', but the table's gap is chosen (no week) minus with-week. The sign reads backwards. |
| R2-6 | yes | resolved | Code comment and prose: "This covers the luck of which weeks were checked, not the variation from refitting on other data." |
| R2-7 | yes | resolved | A lead_curve output is added. The text says "Predicted risk rises from 12% for same-day bookings to 31% at 30 days, then stays flat up to 180 days (33% at a year). So lead time matters mostly in the first month." |
| R2-8 | yes | resolved | make_final reads CAL_OPTIONS[option or CAL_CHOICE]. The assert is gone and a NotImplementedError guards the time-ordered case. The description cell prints "early stopping: False". |
| R2-9 | yes | partially_resolved | AUC is glossed in 4.2. The 'cat__' prefixes are stripped. The column is now 'cancellations missed per 300 bookings'. Tables show Brier to 4 decimals. Block is still not glossed in this section: "copies of the same block land in different folds" appears with no definition, and the author only points to 3.3. Prose Brier values are 3 decimals (0.170, 0.174). |

## New problems introduced by the revision

- Assessment table says raw scores have "the best Brier score". Platt by block is lower (0.1698 vs 0.1701). Raw is best only among the options tied on groups within.
- The headline "Dropping the arrival week helps in both periods" contradicts the later "no gain beyond the noise" and the Mar–Jul level, which gets slightly worse (0.292 → 0.289).
- The sign of the week bootstrap is confusingly described: the text says 'the model with the week is no better, by +0.004', but the gap is chosen minus with-week.
- Aug–Dec bootstrap chosen minus runner-up is −0.008 (−0.018 to −0.001), meaning the runner-up is significantly better there. The text says only that the settings 'trade places' and cannot be told apart.
- The calibration decision rests on a 16-vs-16 tie with Platt (last 3 months). The Brier advantage is not significant in Aug–Dec, and the text reports only the Mar–Jul bootstrap.
- The chosen model has a known 3.6-point shortfall, and the fix is deferred to Phase 5.
