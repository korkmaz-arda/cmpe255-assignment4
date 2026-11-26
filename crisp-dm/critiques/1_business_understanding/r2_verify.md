# Verification: CRISP-DM · 1. Business Understanding, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-25 09:39 UTC · cost $0.07 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> All seven issues are resolved in the new text. The revision adds a few minor gaps. The main one is that the per-night cost model's occupancy counts miss bookings made before the cutoff, and the text doesn't acknowledge this.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | A4 added ("each booking is one room, and that the hotel is full on every night it overbooks... stylised, worst-case"). A four-step per-hotel, per-night rule is given: "add up the predicted cancellation probabilities... The flat-rate approach instead uses the historical rate × the number of such bookings". Walked guests and empty rooms are costed asymmetrically. |
| R1-2 | yes | resolved | "the split uses the booking date (arrival date − lead time)... training set contains bookings made and arriving before it, so every training label was already known... Bookings made before the cutoff but arriving after it are left out of training". The arrival-window truncation is also stated. |
| R1-3 | yes | resolved | Objective 3 now reads "Find the factors associated with cancellation, to decide which policy changes are worth testing". Objective 2 now says "Prioritise". A new paragraph says "shows association, not cause... has to be tested, e.g. ... an A/B test". Goal 2 now says "These are associations, not causes". |
| R1-4 | yes | resolved | New risk row: "Some columns may hold the booking's final state" (deposit_type, adr), "Non Refund bookings cancel far more often than common sense suggests". Contingency: treat as suspect until checked in 2.4, and test with and without the column. |
| R1-5 | yes | resolved | "At least 0.05 above the better of two simple baselines... 95% bootstrap confidence interval of the difference must exclude zero". Calibration: bins of at least 100 bookings within 5 percentage points. Cost: lower at "every tested cost ratio (1:1 to 4:1)". "Targets are fixed now, before any modelling." |
| R1-6 | yes | resolved | The plan table now has Effort and "Depends on / decision point" columns. These include a Phase 2 gate, a Phase 4 loop-back and a Phase 5 approval rule. |
| R1-7 | yes | resolved | "Platt or isotonic scaling re-maps raw scores so that '30%' really means about 30%..."; "Permutation importance measures how much the model's accuracy drops when one column is shuffled". |

## New problems introduced by the revision

- Per-night cost model: test bookings are only those made after the cutoff, so the 'bookings occupying a night' near the cutoff exclude earlier-made bookings. Nightly expected-cancellation totals are therefore incomplete, and this isn't acknowledged. The truncation note covers only the end of the data.
- Step 2 overbooks by a non-integer expected count, and the text doesn't say how this is rounded. The flat-rate comparison also doesn't say whether it uses a per-hotel rate or the training rate. This is minor.
- The 'every tested ratio including 1:1' requirement sits awkwardly next to the statement that higher ratios are more realistic. This is minor, and it makes the criterion stricter than needed.
- The Phase 3 cutoff choice is deferred, so the validation/test sizes and the gap between them are unspecified. This is minor.
