# Critique: CRISP-DM · 1. Business Understanding, round 1

Critic: `claude-opus-5-5` · 2026-11-25 09:37 UTC · cost $0.16 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **6**/10 | **7**/10 | **8**/10 | **9**/10 | **0** |

> A strong, well-organised Business Understanding phase. Every required output is present and named in CRISP-DM terms, and booking-time leakage, duplicates, drift and fairness are flagged early. The main gaps are technical and logical. The cost-based success criterion treats overbooking as a per-booking mistake, but walked guests depend on capacity per night, which the data doesn't record. The time-based split doesn't say whether it uses arrival date or booking date, or how it avoids outcomes that were still unknown at the cutoff. Objectives 2 and 3 suggest that a predictive model can show which interventions or policies cause fewer cancellations, which it can't.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| BU1 | Done | 1.1 gives background with hotel context and base rates, three numbered business objectives, and three business success criteria (lower cost, usable at booking time, explainable). |
| BU2 | Done | 1.2 has an inventory table, requirements R1–R4, assumptions A1–A3, constraints C1–C3, a risk/contingency table, a terminology table, and a costs-and-benefits section. The cost model is described only in words, with no formula or ratio range. |
| BU3 | Done | 1.3 sets two data mining goals (predict, explain) traced to the objectives, plus a success-criteria table with measures and targets relative to baselines. |
| BU4 | Weak | 1.4 has a phase table with steps and outputs, plus a tools and techniques assessment. It has no durations, dependencies or decision points, which CRISP-DM expects in a project plan. |

## Score justifications

- **Methodology coverage (8):** Every required output is present. The project plan is thin: it has no timing, dependencies or review points beyond 'critic reviews each phase'.
- **Technical soundness (6):** The leakage, calibration and baseline choices are sound. But the cost criterion can't be computed as stated, because walked guests depend on capacity per night, which the data lacks. The time split is also underspecified: arrival date versus booking date, and outcomes not yet known at the cutoff. Either could change how Phase 5 judges the model.
- **Evidence & reasoning (7):** Most decisions are argued: baselines, time split, keeping or dropping country. Objectives 2 and 3 overclaim, though. Associational importance is presented as grounds for reviewing deposit policy, with no causal caveat. 'Clearly above' baselines isn't defined.
- **Goal alignment & insight (8):** Everything traces to overbooking, targeting and policy. Requiring probabilities to be calibrated because overbooking adds them up is a good, specific link. The well-known Non Refund anomaly, which looks like a data artifact, isn't anticipated as a risk.
- **Clarity & accessibility (9):** Plain, concise and well ordered, with jargon defined in a terminology table and inline. Platt/isotonic scaling and permutation importance are left unexplained.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | "Overbooking guided by the risk scores leads to a lower combined cost of empty rooms and walked guests than the flat-rate approach." | Walks happen only when total arrivals on a night exceed room capacity. The data has no capacity or inventory figures, so you can't simulate walks. If you score each booking as a false positive or false negative, you are measuring a classification cost, not the cost of overbooking. | State the decision rule explicitly. One option: per arrival night, set the overbooking level from the sum of predicted probabilities versus the flat rate, using an assumed capacity. Another option: re-frame the cost criterion as the error in expected cancellations per night (predicted minus actual), with costs applied asymmetrically to underestimates and overestimates. Add capacity as assumption A4. |
| R1-2 | soundness | major | "We train on earlier arrivals and test on the latest ones." | Splitting on arrival date doesn't match the use case, which is scoring at booking time. Test-period bookings can be made long before the training cutoff (lead times exceed 600 days). Training rows whose arrival falls after the cutoff would also have outcomes that weren't known yet. | Say which date defines the split. A good choice is booking date (arrival date minus lead time), with a gap so that every training label was known by the cutoff. Otherwise, justify arrival date and state the overlap it creates. |
| R1-3 | evidence | major | "Understand what drives cancellations, so that policies such as deposit rules can be reviewed with evidence." / "Target retention actions ... at the bookings most likely to cancel" | The model will measure associations under current policies. High predicted risk doesn't mean a reminder or deposit would change the outcome, and importance scores aren't causal effects. Deposit type in particular is confounded by segment and channel. | Add an assumption or limitation saying that drivers are associational, and that the effect of interventions needs an A/B test or uplift modelling. Reword objective 3 to 'identify factors associated with cancellation, to prioritise which policies to test'. |
| R1-4 | alignment | minor | Risks and contingencies table | It misses a known quirk of this dataset: 'Non Refund' bookings cancel at very high rates, which runs against business intuition. This may come from how records were exported or updated, and it would dominate the 'explain' goal. | Add a risk: 'Fields may reflect the booking's final state rather than its state at booking time (e.g. deposit_type, adr)', with the contingency of checking whether each column was recorded at booking time in 2.4. |
| R1-5 | evidence | minor | "Clearly above two simple baselines"; "checks whether the model saves money across a range of ratios" | 'Clearly above' and 'a range of ratios' aren't defined, so the criteria can be read whichever way suits the result after the fact. | Fix these in advance: e.g. AUC at least 0.05 above the lead-time baseline, with a bootstrap confidence interval that excludes zero; cost ratios of walk to empty night from 1:1 to 4:1. |
| R1-6 | coverage | minor | 1.4 project plan table | There are no estimated durations, dependencies or go/no-go points, all of which CRISP-DM lists for the project plan output. | Add a column for rough effort or time and a column for dependencies or decision points. For example: 'Phase 3 cannot start until the 2.4 leakage audit lists the allowed columns'. |
| R1-7 | clarity | minor | "Probability calibration (Platt or isotonic scaling)"; "Permutation importance" | Platt/isotonic scaling and permutation importance are named without a plain explanation, unlike every other term. | Add one line each. For example: 'a correction that re-maps raw scores so 30% means 30%'; 'how much accuracy drops when one column is shuffled'. |

## Top revisions

1. Specify how risk scores become an overbooking decision, and how cost is computed without capacity data. Add capacity as an explicit assumption.
2. Define the time split by booking date, with a cutoff that excludes outcomes not yet known at training time, or justify using arrival date.
3. Add a caveat that the drivers found are associational. Re-frame objectives 2 and 3 as prioritising policies to test.
4. Fix measurable thresholds in advance for 'clearly above baseline' and the range of cost ratios.
5. Add durations, dependencies and decision points to the project plan, plus a risk that some fields may reflect the booking's final state (e.g. deposit_type).
