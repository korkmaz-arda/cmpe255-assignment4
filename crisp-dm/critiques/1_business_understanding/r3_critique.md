# Critique: CRISP-DM · 1. Business Understanding, round 3

Critic: `claude-opus-5-5` · 2026-11-25 09:42 UTC · cost $0.24 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **8**/10 | **9**/10 | **8**/10 | **0** |

> This is a strong Business Understanding phase, and the round-2 fixes are real. The overbooking level now follows the newsvendor rule, and I checked that the q-quantile derivation is correct. Bookings made before the cutoff are now included in the nightly counts. The calibration and resampling rules are better, and the feature check is now defined. A few loose ends remain, all minor: the Phase 5 independence check has no method, the AUC resampling rule is ambiguous, the cost criterion has no allowance for chance, and one sentence claims the model will win 'at every ratio' as if it were certain. The verifier said the 1:1 case was undefined. That is wrong: the median is a valid quantile.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| BU1 | Done | 1.1 gives the background with hotel-level cancellation rates, three objectives, an association-vs-cause caveat with an A/B-test route, and three business success criteria tied to the cost model. |
| BU2 | Done | 1.2 has a resource table, R1–R4, A1–A4, C1–C3, a risk table with contingencies, a terminology table, and costs/benefits with a four-step per-night cost model using the newsvendor rule. |
| BU3 | Done | 1.3 sets two goals (predict, explain) and four pre-registered criteria: AUC vs baselines, Brier score plus calibration, cost at every ratio, and an explainability check. |
| BU4 | Done | 1.4 has a phase table with effort, gates and loop-back decisions, a tools assessment with a citation, and the time-based split design. The cutoff date and set sizes are still not given, even provisionally. |

## Score justifications

- **Methodology coverage (9):** Every required output is present and developed in CRISP-DM terms. The one thin spot is the split: no cutoff date or set sizes are given, even provisionally.
- **Technical soundness (8):** Both major flaws from round 2 are fixed correctly. The q-quantile rule is the true optimum for the stated costs, and pre-cutoff bookings are scored without training leakage. What remains is minor: an undefined independence check, an ambiguous AUC resampling rule, no allowance for chance in the cost criterion, and loose definitions of 'test-period nights' and the flat-rate distribution.
- **Evidence & reasoning (8):** Decisions are argued and the targets are fixed in advance. The GBT claim is now cited and the feature check is defined. One claim, 'can overbook more precisely than a flat rate at every ratio', is stated as fact when it is an expectation. The Phase 5 independence check is promised but has no rule.
- **Goal alignment & insight (9):** Every criterion traces back to overbooking, targeting or policy testing. The newsvendor framing means the model is credited exactly where per-booking risk helps the hotel decide, which is a useful, non-obvious point.
- **Clarity & accessibility (8):** The text is plain and well ordered overall. The new step 2 is the hardest paragraph for a Medium reader: 'exceeded with probability 1 − q' and '75% sure will be cancelled' are loosely worded. 'Sampling margin' is not explained, and the validation/test boundary is covered in one bare sentence.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | soundness | minor | "This makes the predicted uncertainty too small, which is checked in Phase 5." | No check method, pass/fail rule or fix is given. Ignoring group correlation narrows the spread of predicted cancellations, which moves the overbooking quantile and could change the cost results, especially at 3:1 and 4:1. | State the check now: on validation nights, compare the actual number of cancellations with the predicted 25%/75% (or 10%/90%) quantiles and see how often they fall inside. If coverage is clearly too low, widen the nightly distribution, e.g. by inflating the variance using the validation residuals. Apply the same correction to the flat-rate baseline. |
| R3-2 | soundness | minor | "At least 0.05 above the better of two simple baselines ... the lead must hold in 95% of resamples." | It is unclear whether 'the lead' means the full 0.05 margin or just any positive lead. A pre-registered pass/fail rule must be unambiguous. | Write it as two conditions: (a) the point estimate of the AUC difference is at least 0.05, and (b) the difference is above 0 in at least 95% of week-block resamples. Alternatively, require the 5th percentile of the resampled difference to be at least 0.05. |
| R3-3 | soundness | minor | "Lower than the flat-rate approach at every tested cost ratio (1:1 to 4:1)" | The cost criterion has no allowance for chance, unlike the AUC criterion. With roughly a year of nights per hotel, a small cost gap could be noise. | Resample the cost difference by arrival week, as for AUC. Report the share of resamples in which the model is cheaper at each ratio, and require a majority, or 90% at 3:1 and 4:1. |
| R3-4 | soundness | minor | "Those bookings were not used for training, so they are scored by the model as well and included in each night's count." / "The same boundary rule applies between the validation and test sets." | 'Test-period nights' is not defined. It is not said whether the final model is refit on training plus validation data before testing. Bookings made in the validation window that arrive on test nights may have been used for tuning. Nights at the end of the data also lack stays that arrive after August 2017. | Define test nights as arrival nights after the validation/test boundary and before the last full night in the data. State whether the model is refit on all labels known at the second cutoff. State that every booking counted on a test night was not used to fit or tune that model. |
| R3-5 | soundness | minor | "The flat-rate approach treats every booking the same, using each hotel's cancellation rate in the training period." | The flat-rate distribution is only implied. The cost model also ignores that the extra rooms sold through overbooking can themselves cancel. This assumption is equal for both methods, but it is not stated. | Say that for the flat rate the nightly count of cancellations follows a Binomial(n, hotel rate). Add a short note to A4 that the extra overbooked bookings are assumed to turn up. |
| R3-6 | evidence | minor | "a model that tells safe bookings from risky ones can overbook more precisely than a flat rate at every ratio. That is why the success criterion asks for lower cost at all four." | This is stated as a guarantee, but it holds only if the model is well calibrated. The actual reason it should hold is not given. | Rephrase it as an expectation and give the reason. When probabilities are calibrated and vary between bookings, the total number of cancellations has a narrower spread than a binomial with the same mean, so the chosen quantile wastes fewer rooms. Add that this is what the cost test checks. |
| R3-7 | clarity | minor | "the hotel overbooks by a number of rooms it is 75% sure will be cancelled"; "within the group's 95% sampling margin" | The first phrase reads as if specific rooms will be cancelled. It should say 'at least this many'. 'Sampling margin' is not explained. | Write: 'the largest number of rooms such that the hotel is 75% sure at least that many bookings will cancel'. Gloss the margin: '(the range a group's rate would vary by chance alone, about ±2 points for 1,500 bookings)'. |
| R3-8 | coverage | minor | "We pick a cutoff date." | No provisional cutoff dates or set sizes are given, so the plan cannot be checked against the 2015–2017 data range. | Give provisional dates, e.g. training on bookings made up to a stated month in 2016 and validation and test in early and late 2017. Add approximate set sizes, to be confirmed in Phase 3. |

## Top revisions

1. Define the Phase 5 independence check: interval coverage on validation nights, a pass rule, and a variance-inflation fix applied to both methods.
2. Make the AUC resampling rule unambiguous (point estimate at least 0.05 and the lead above 0 in 95% of week-block resamples), and add a resampling check to the cost criterion.
3. Define test-period nights and state whether the model is refit at the second cutoff, so that no counted booking was used to fit or tune the model.
4. Rephrase 'at every ratio' as an expectation, explaining why calibrated, varied probabilities narrow the cancellation distribution.
5. Tighten step 2 to say 'at least that many will cancel', name the flat rate's Binomial, and gloss 'sampling margin'.
