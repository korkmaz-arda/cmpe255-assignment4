# Verification: CRISP-DM · 1. Business Understanding, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-25 09:43 UTC · cost $0.08 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Six of the eight are resolved. R3-1 is partial because the widening method isn't specified. R3-4 is partial: the end-of-data nights and the wording about which bookings were not used for fitting are still unclear. There are a few minor new gaps around the validation-night definition and the unjustified 80%/70% thresholds.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | partially_resolved | Check defined: "actual number of cancellations should fall inside the predicted 10%–90% range on about 80% of nights. If it does so on fewer than 70%, the nightly distributions are widened, for both methods alike, until the check passes." Method, threshold and same-fix-for-both are present. Missing: how to widen (e.g. variance inflation). Also the text no longer says Phase 5. Check is on validation nights, which is fine. |
| R3-2 | yes | resolved | "Two conditions... (a) the model's AUC is at least 0.05 higher; (b)... the model must be ahead in at least 95% of resamples." |
| R3-3 | yes | resolved | "At the realistic ratios (3:1 and 4:1), it must also be cheaper in at least 90% of week-block resamples, so the saving is not luck." Matches the critic's option of 90% at 3:1 and 4:1. Resamples at 1:1 and 2:1 are not required, but the critic allowed this. |
| R3-4 | yes | partially_resolved | Refit on training + validation is stated. Test nights are defined as "1 Jan to 31 Aug 2017". Split table is given. Gaps: the last nights of Aug 2017 still lack stays arriving after the data ends (the critic asked for "before the last full night"). Also a contradiction: "None of these was used to fit or tune the final model" for the ~14,100 pre-1 Jan bookings, yet the final model is refit on "all bookings whose outcome was known on 1 Jan 2017". Those bookings arriving on test nights were not known, so they are excluded. The wording is confusing but probably consistent. |
| R3-5 | yes | resolved | "Its count of cancelled rooms then follows a binomial distribution." A4: "We also assume the extra bookings sold through overbooking all turn up." The binomial parameters (n, hotel rate) are only implied, but that is minor. |
| R3-6 | yes | resolved | "we expect the model to beat the flat rate at every ratio, but only if its probabilities are well calibrated... when probabilities differ between bookings and are accurate, the number of cancellations each night is less uncertain than a flat rate implies... The cost test checks whether this holds in practice." |
| R3-7 | yes | resolved | "the largest number of rooms for which it is 75% sure that at least that many bookings will cancel. At 1:1, q = 0.5 and the level is simply the median." Margin: "how much a group's rate can vary by chance alone (about ±2.5 points for a group of 1,500 bookings)". The critic suggested ±2, but ±2.5 is closer to the right value. |
| R3-8 | yes | resolved | The provisional split table has dates and sizes (53,700 / 11,800 / 26,600), marked "provisional dates, to be confirmed in Phase 3". The lead-time skew is quantified (60 vs 40 days). |

## New problems introduced by the revision

- The new text says the 1.4 split table has a validation set of bookings "made 1 Aug – 31 Dec 2016 and arriving before 1 Jan 2017". The validation nights are then not defined, though 1.2 uses them for the coverage check. The nights should be given in a similar way to the test nights.
- The 1.2 coverage check uses validation nights, whose occupying bookings include pre-August-2016 bookings. It is not said whether those are scored by the model. The model used there would be one trained only on the training set, which is not stated either.
- The numbers "about 80%" expected and "70%" fail threshold are asserted without a reason. The 10–90% interval should contain about 80% only if the model is calibrated, so this is a weak test.
- The new text claims the 60-day vs 40-day lead-time skew is quantified from the data, but this appears before Phase 3 and no source is given. Computed figures (53,700 etc.) are stated without reference to the notebook cell.
