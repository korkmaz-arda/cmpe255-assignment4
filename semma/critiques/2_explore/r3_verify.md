# Verification: SEMMA · 2. Explore, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 07:00 UTC · cost $0.12 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Five of eight issues are resolved (R2-2, R2-3, R2-4, R2-5, R2-7). R2-1, R2-6 and R2-8 are only partly resolved. R2-1 has no printed count of masked values and no argument for masking over dividing by gap length. R2-6 asserts RainToday = Rainfall > 1 mm without a check. R2-8 leaves skew and regularised unglossed, has no takeaway under the wind table in 2.1, and keeps the unused import. The shuffled AUC of 0.48 is also described as about 0.50.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | partially_resolved | Added post-gap vs other comparison: "1,906 readings average 1.79 times their station's mean, against 0.97"; median 7.6 vs 4.4, and per-station normalisation. But not by gap length. The count of values the rule masks in training (previously 2,902) is not printed in 2.4 (deferred to 3). The text drops the 2,902 figure. It never says why masking beats dividing by gap length or flagging. The code's prev_gap also includes a missing previous value, not only a missing date. |
| R2-2 | yes | resolved | Now reads "Evaporation is skewed too (3.1), partly because of multi-day totals (2.4)". 3.1 matches the table. |
| R2-3 | yes | resolved | New code compares within recording stations: Sunshine 22.8 vs 18.0, Cloud3pm 23.2 vs 15.9. Text is reworded: "At stations that do record a variable, a gap can carry a signal... So the 'filled' flags in Modify are worth having." This fixes the earlier wrong conclusion. |
| R2-4 | yes | resolved | Rainfall post-gap check added: "1,120 post-gap readings average 2.87 times the station's mean" (median 0.6 vs 0.0). "Modify therefore sets Evaporation, Rainfall and RainToday to missing after a missing day." |
| R2-5 | yes | resolved | Code and output compare at the same flag rate: "Flagging the same 22.2% of days: persistence is right 46.8%... catches 46.2%; the most humid afternoons are right 54.3% and catch 56.4%". The text adds a caveat about 9 am availability. |
| R2-6 | yes | partially_resolved | "RainToday is exactly Rainfall > 1 mm (1.1) and is kept as the persistence signal", and Rainfall carries more (0.68 vs 0.65). Reasons are given, but 'exactly' is asserted with no check and still cites 1.1. The 'exactly' claim also conflicts with the new rule, which masks RainToday after a gap. |
| R2-7 | yes | resolved | A shuffled Humidity3pm row was added (0.480). Text: "Near the floor: morning temperature (0.52) and month alone (0.52)"; "Month is kept only for its interaction with station". |
| R2-8 | yes | partially_resolved | Structural is glossed: "(*structural* = the station never measures it)". The author's table says the wind-table takeaway is in 3.3, so there is none under the wind table in 2.1. The "Variable screening" prose has no gloss for skew or regularised, and 2.1 still says "Its skew is 10.0" with no definition. The "Regularised regression" sentence in 2.3 is unchanged. brier_score_loss is still imported and unused. |

## New problems introduced by the revision

- The shuffled reference scores 0.480, not "about 0.50", and it sits below 0.5. The text calls this about 0.50 and never explains the gap, which suggests the out-of-fold encoding is biased downward. Temp9am and month at 0.52 are therefore only 0.04 above the reference.
- The rule's claimed effect (2,902 masked values) has been removed. The training count affected is not printed here. The 1,906 and 1,120 counts are for rows with a known value only.
- The phrase "the pan, or the gauge" and the unified multi-day-total explanation rest on a ratio of means. The Rainfall median goes from 0.0 to 0.6, which may also reflect the first rainy day after a gap, but this is not discussed.
- The text says Modify masks RainToday, yet the screening table still scores the unmasked RainToday. The persistence 46.8% and 22.2% figures use the unmasked column, so 2.5 and the Modify rule are inconsistent.
- The 2.1 histogram title still says "Rainfall and Evaporation are heavily skewed" while the text now says Evaporation's skew is partly artefact. This is minor.
