# Critique: CRISP-DM · 1. Business Understanding, round 2

Critic: `claude-opus-5-5` · 2026-11-25 09:40 UTC · cost $0.21 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **8**/10 | **9**/10 | **9**/10 | **0** |

> This is a strong revision. I checked all seven round-1 issues against the new text, and all seven are fixed. The verifier is right that none of the "Fixed" claims is false. The weak point is now the new per-night cost model. Its decision rule always overbooks by the expected count, so the cost ratio never changes what the hotel does. Its nightly totals also leave out the bookings made before the cutoff. Either problem could change the result of the cost criterion, so both need fixing before Phase 5 depends on it. The other points are small refinements.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| BU1 | Done | 1.1 gives the background with base rates per hotel, three objectives that now include a causal caveat, and three business success criteria. |
| BU2 | Done | 1.2 has a resource inventory, requirements R1–R4, assumptions A1–A4 (A4 on capacity is new), constraints C1–C3, a risk table that now includes the final-state/Non Refund risk, a terminology table, and costs and benefits with a per-night cost model. |
| BU3 | Done | 1.3 has two data mining goals (predict, explain) that trace back to the objectives, and a criteria table with thresholds fixed before modelling. |
| BU4 | Done | 1.4 has a plan table with effort, gates and loop-back rules, a tools assessment, and a booking-date split. The exact cutoff is reasonably left to Phase 3. |

## Score justifications

- **Methodology coverage (9):** Every required output is present and developed in CRISP-DM terms. The project plan now has effort, dependencies and decision points. The only thin spot is that the split sizes and the validation/test boundary are deferred.
- **Technical soundness (7):** The split, the leakage controls and the baselines are now sound. The new cost model has two flaws that could flip the cost criterion. Its rule ignores the cost ratio, which is a newsvendor-type decision: the best overbooking level depends on the ratio. Its nightly totals also omit bookings made before the cutoff. The calibration tolerance is too tight for bins of 100 bookings.
- **Evidence & reasoning (8):** Decisions are argued and the targets are fixed in advance. The causal limits are now stated, and A4 is framed honestly as a stylised worst case. A few claims are still only asserted: who judges a 'plausible business explanation', and the claim that GBTs 'usually perform best'.
- **Goal alignment & insight (9):** Everything traces back to overbooking, targeting or policy testing. The criteria tied to baselines and the link between calibration and summed probabilities are specific and useful. The A/B-test framing turns objective 3 into an action the hotel can take.
- **Clarity & accessibility (9):** The language is plain and well ordered, and terms are defined inline or in the terminology table. The four-step cost recipe is easy to follow. 'Bootstrap confidence interval' is the only term a Medium reader may not know.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | soundness | major | "2. The hotel overbooks by that expected number (A4)." / "It is tested at 1:1, 2:1, 3:1 and 4:1." | The overbooking level is always the expected number of cancellations, whatever the cost ratio. When a walk costs more than an empty room, the best level is lower: it is a quantile of the cancellation distribution (the newsvendor critical fractile c_empty/(c_walk+c_empty)). As written, the cost ratio only reweights errors after the fact and never changes a decision. A model whose per-booking risks spread out the predicted number of cancellations, which a flat rate can't do, gets no credit for that. | For each night and each cost ratio, overbook by the q-quantile of the predicted number of cancellations, where q = c_empty/(c_walk+c_empty). For the model, take the quantile of the sum of Bernoulli(p_i). For the flat rate, take the quantile of a Binomial(n, rate). You can get both by simulation or a normal approximation. Keep the expected-count rule only as a simple variant you also report. |
| R2-2 | soundness | major | "For each night, add up the predicted cancellation probabilities of all bookings that would occupy a room that night." with "Bookings made after the cutoff form the validation and test sets." | The test set holds only bookings made after the cutoff. So for nights soon after the cutoff, most of the bookings occupying those nights (the ones made earlier) are missing, and the nightly totals and walk/empty counts are understated. The text doesn't say this. The validation and test boundary also has the same overlap problem. | Bookings made before the cutoff but arriving after it are already excluded from training, so they can be scored without leakage. Include them when computing the nightly totals for test-period nights. If you prefer not to, limit the cost evaluation to arrival nights whose bookings were all made after the cutoff, and state how many nights remain. |
| R2-3 | soundness | minor | "every bin with at least 100 bookings within 5 percentage points of its prediction"; "95% bootstrap confidence interval of the difference" | With 100 bookings and a rate near 37%, the sampling error alone is about ±4.8 points. A perfectly calibrated model could fail a bin just by chance. Group bookings and bookings sharing arrival dates are also correlated, so resampling single bookings will make the bootstrap interval too narrow. | Raise the minimum bin size (e.g. 500), or require each bin's 95% interval to overlap the prediction. Bootstrap by arrival week (block bootstrap) rather than by single booking. |
| R2-4 | soundness | minor | "The flat-rate approach instead uses the historical rate × the number of such bookings." | The text doesn't say whether the 'historical rate' is per hotel and taken from the training period only. It also doesn't say how a non-integer number of rooms is rounded. Both choices affect the cost comparison. | State that the flat rate is each hotel's cancellation rate in the training period, and say how overbooked rooms are rounded (e.g. round down). Apply the same rounding to both methods. |
| R2-5 | soundness | minor | "The training set contains bookings made and arriving before it" | Truncation affects training too. Near the cutoff, only short-lead bookings meet 'made and arrived before', and at the start of the data (arrivals from July 2015) only long-lead bookings are present. So the mix of lead times in training is skewed at both ends, not just in the test set. | Add one sentence noting this. In Phase 3, compare the lead-time distribution across training, validation and test, or start training at the first booking date from which all lead times can be observed. |
| R2-6 | evidence | minor | "Every one of them is known at booking time and has a plausible business explanation" | 'Plausible' is judged only by the author, with no external check, so this criterion can't really fail. 'Usually perform best on tables like this' is also stated without a source. | Define the check. For example, each top feature gets a one-line mechanism, and the leakage audit in 2.4 confirms its timing. A feature whose effect has an implausible direction triggers a leakage re-check. Cite a tabular benchmark (e.g. Grinsztajn et al., 2022) for the GBT claim, or soften it. |
| R2-7 | clarity | minor | "The 95% bootstrap confidence interval of the difference must exclude zero." | 'Bootstrap confidence interval' is the only unexplained technical term in the criteria table. | Add a short plain gloss. For example: '(we resample the test bookings many times; if the model's lead holds in 95% of resamples, it is not luck)'. |

## Top revisions

1. Make the overbooking rule depend on the cost ratio by overbooking by the critical-fractile quantile, not the expected count, so that testing ratios from 1:1 to 4:1 actually changes decisions.
2. Include bookings made before the cutoff but arriving after it when computing test-period nightly totals, since they weren't used in training. Otherwise, limit the cost evaluation to nights fully covered by post-cutoff bookings.
3. Loosen the calibration check to fit the sample size (bigger bins or interval overlap), and bootstrap by arrival week.
4. Define the flat-rate baseline (per hotel, training period) and the rounding rule for overbooked rooms.
5. Note the lead-time truncation at both ends of the training window, and say how Phase 3 will check it.
