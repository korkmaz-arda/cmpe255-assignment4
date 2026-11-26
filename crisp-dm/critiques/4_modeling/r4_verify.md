# Verification: CRISP-DM · 4. Modeling, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:22 UTC · cost $0.19 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> All eight issues are substantively addressed in the new text, and the numbers I checked match the tables. Remaining problems are small: one overclaim in the assessment table (\"best August–December level\"), a possibly wrong section reference (1.2 vs 1.3), and one untested explanation.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | Retitled "The arrival week adds nothing measurable and distorts the autumn level." Text: "no detectable gain from keeping it"; "March–July one moves slightly further from the actual rate (28.9% against 29.2%...)". Decision now cites "a seasonal pattern learned from a single year". "AUC is ahead by" doesn't say who is ahead, but the meaning is clear. |
| R3-2 | yes | resolved | "the chosen setting ranks better in March–July (+0.006, a range that includes zero), and the runner-up ranks better in August–December (−0.008, ahead in 99.5% of resamples). The chosen setting's real advantage is its level in August–December: −0.1 points against −0.8". The Brier tie-break (0.1701 vs 0.1703) is called close. The Brier gap is not bootstrapped, but the text says it is close. |
| R3-3 | yes | resolved | Table: "Tied best on groups (16 of 20), with a lower Brier score than the tied option." Prose: resolved in March–July (−0.0078 to −0.0005) "but not in August–December (−0.0048 to +0.0001)"; Platt on block folds' 0.1698 is mentioned. |
| R3-4 | yes | resolved | "Platt on the last 3 months misses fewer cancellations in March–July: 1.6 points low instead of 3.6, i.e. about 5 instead of 11 per 300 bookings... worse Brier... base model is also fitted on three months less data, which handicaps it." Raw scores are kept "by the rule", with the level tracked in Phase 5 and via the 5.3 pilot adjustment. The equal August–December level is not mentioned. The table's "No scaling fixes the long-lead shortfall" sits awkwardly beside a halved shortfall. |
| R3-5 | yes | resolved | Bullets: "more than a month ahead are under-predicted" (−7.1, −3.5, −14.8); "Short-lead... about right, or a little high: −1.1... +2.3"; "Ranking is weakest for 31–90 days (AUC 0.666 and 0.692)". The figures match the band table. |
| R3-6 | yes | resolved | Added a "fit-set actual %" column (91+: 61.3 and 52.5 vs 43.6 and 48.9; 0–90 March–July: 16.1 and 34.7 vs 19.1 and 38.5). Text separates partial drift for 0–90 days in March–July from non-drift for 91+. The numbers check out. The claim that the model "gives long-lead risk to blocks and agents, not to lead time itself" is asserted without a test. |
| R3-7 | yes | resolved | "That flat curve is the likely reason long-lead bookings are under-predicted (above): their actual rate is 44–49%. Phase 5 checks whether it holds on the test period." The level paragraph also cross-references it. |
| R3-8 | yes | resolved | Block glossed ("identical bookings made together, e.g. a tour group; see 3.3"); "We expected this"; "requirement R2 from 1.2"; band table at 1 decimal in the code; prose Brier 0.1701 and 0.1736. Caveats: the critic suggested 1.3 and the author wrote 1.2, and the 4.2 text puts Brier in 1.3, so the reference may be wrong. The bookings column still prints as 7164.0. |

## New problems introduced by the revision

- The assessment table says the chosen model has "the best August–December level". The grid does not support this. Its gap is −0.0014, while 31/100/50 is +0.0008 and 15/100/50 is −0.0010, so both are closer to zero.
- The cross-reference "requirement R2 from 1.2" may be wrong. The critic suggested 1.3, and 4.2 puts the Brier definition in 1.3.
- The table's "No scaling fixes the long-lead shortfall" is loosely consistent with the text. The text shows Platt on the last 3 months more than halving the March–July shortfall (1.6 vs 3.6 points).
- The explanation that the model gives long-lead risk "to blocks and agents, not to lead time itself" is not tested.
