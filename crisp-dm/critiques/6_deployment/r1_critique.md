# Critique: CRISP-DM · 6. Deployment, round 1

Critic: `claude-opus-5-5` · 2026-11-26 04:15 UTC · cost $0.14 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **5**/10 | **6**/10 | **6**/10 | **7**/10 | **1** |

> This is a compact, well-structured Deployment phase. It exports the model, checks that the app prepares data the same way the notebook does, and includes a monitoring table with a dry run, which is good practice. However, the dry-run commentary contradicts the alarm rule it is meant to test. The drift and AUC alarms would be triggered by the dataset's cut-off rather than by real change. The pilot's go/no-go decision has no measurable thresholds. Deposit policies and targeted reminders, two of the three uses in the brief, have dropped out of the deployment plan.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DE1 | Done | 6.1 has a five-step plan (export, parity check, Streamlit app, 3-month pilot, go/no-go), the export code and a passing parity check. The app screenshot is still a placeholder, and no owners or rollback are named. |
| DE2 | Done | 6.2 has a table of measure, alarm and action, a retraining rule, and a dry run on the test period. Some alarm thresholds are flawed (see issues), and no one is named to run the monthly report. |
| DE3 | Weak | The final report is present and concise. The final presentation is only a pointer to an external Medium article and video, with no outline or key slides in the notebook. |
| DE4 | Done | 6.4 lists what worked, what was harder than expected, what to do differently, and the critique process. The points are terse but specific. |

## Score justifications

- **Methodology coverage (8):** All four tasks have their outputs. The final presentation is only a link, and the app screenshot is a placeholder.
- **Technical soundness (5):** The parity check and export are solid. But the dry run contradicts the calibration alarm. The drift and AUC alarms are computed on booking-month groups, so the data's cut-off makes them fire. The pilot's go/no-go has no thresholds and cannot see outcomes within 3 months.
- **Evidence & reasoning (6):** Thresholds (5 points, 10 points, 70%, 6 months, 3 months) are set without justification. The claim that the alarm 'would fire' is not supported by the table. The report's limitations are honest.
- **Goal alignment & insight (6):** Overbooking is well tied to the decision, but deposit policies and targeted reminders from the brief have no deployment route. The point about the cut-off artefact is a genuine, non-obvious insight.
- **Clarity & accessibility (7):** Short sentences, clear tables, and a takeaway after the dry run. Some unexplained shorthand ('widened ×4', 'stays cross cutoffs', 'lead-time skew', AUC) and a placeholder screenshot.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | blocking | "by between 0.3 and 4.5 points... so the calibration alarm would fire in the first months, as it should" vs alarm "Gap above 5 points for 2 months in a row" | No monthly gap in the table exceeds 5 points (the largest is 4.5, in June). So by the stated rule the alarm would never fire, and the gap is largest in June and July, not the first months. The alarm is defined per hotel, but the dry run pools both hotels. | Run the dry run per hotel, as the alarm requires (the resort gap may exceed 5). Then either rewrite the conclusion to match the table or lower the threshold to one justified by the 5.1 calibration criterion. Also state whether the dry-run scores include the 5.3 per-hotel adjustment. |
| R1-2 | soundness | major | Input drift alarm "Any share moving by more than 10 points"; dry-run column "share with lead > 90 days" 44.2 → 0.0 | Monitoring grouped by booking month makes the drift alarm fire because of the data's cut-off (as the text itself explains). The same effect pushes AUC down in late months (0.714 in August, at the 0.71 alarm), because short-lead groups have little lead-time variation. As designed, both alarms would raise false alarms routinely. | Define the monitoring groups by arrival month, or compare each booking month only once its full lead-time window has arrived. Restate the drift and AUC alarms on that basis. |
| R1-3 | soundness | major | "5. Go / no-go \| After the pilot: the calibration fix is validated on new data, and walks and empty rooms are compared with the pre-pilot period" | There are no pass/fail thresholds. In 3 months, long-lead bookings will not have arrived. A before/after comparison is confounded by season. The 'Walks increase' alarm has no baseline or tolerance either. | Set numeric go/no-go criteria, e.g. a calibration gap of at most X points per hotel and a cost per night versus flat rate at least as good as Y. Compare against the same season a year earlier, or against the revenue manager's own decisions logged in parallel. Set the pilot length so enough outcomes are known. |
| R1-4 | alignment | major | "The score should support overbooking levels, deposit policies and targeted reminders" (brief) vs 6.1 app pages "Score a booking" / "Plan a night" | The deployment covers only overbooking. Deposit policies and targeted reminders have no workflow, threshold or owner, and the report's 'Decision' bullet is silent on them. | Either add a short deployment route for reminders (e.g. a daily list of the top-risk arrivals with a contact rule) and for deposits, or state explicitly in 6.1 and in the final report that they are out of scope for the pilot, and why. |
| R1-5 | evidence | major | Monitoring thresholds: "5 points", "10 points", "Below 70%", "every 6 months", "Pilot (3 months)" | Each threshold and cadence is asserted with no rationale. Only the AUC floor is derived from an earlier result. | Add one line per threshold linking it to evidence, e.g. the normal month-to-month variation in the dry run, the 80% nominal coverage of the 10–90% range, the 5.1 calibration tolerance, or the observed drift rate. |
| R1-6 | coverage | minor | "**Final presentation:** the Medium article and YouTube walkthrough linked in the project README." and "`[Screenshot of the app: to be added]`" | The final presentation is not shown in the notebook, and the app screenshot is missing, so a grader cannot judge either. | Add a short presentation outline (5–6 key messages or slides) and the app screenshot with a one-line caption. |
| R1-7 | soundness | minor | "features.widen(d0, 4)... for r in RATIOS" while meta stores "variance_factor": chosen_factor | The parity check hard-codes the factor 4 and tests a single night. It does not confirm that the app uses the saved chosen_factor. | Use chosen_factor in the check, read the factor from model_meta.json, and loop over several nights. |
| R1-8 | coverage | minor | 6.1 and 6.2 tables | There are no roles: no one is named to run the monthly report, retrain, or pause suggestions. There is also no rollback to the flat-rate rule. | Add an owner column and a rollback step (revert to the flat rate) to the plans. |
| R1-9 | clarity | minor | "the range is widened ×4", "stays cross cutoffs", "lead-time skew", "Lock the test set away from the start" | This shorthand is opaque to Medium readers. The test-set lesson also implies the test set was looked at early, without saying what that cost. | Explain each term in a short clause, and state briefly what happened with the test set and how it may affect the reported results. |

## Top revisions

1. Fix the calibration dry run: compute it per hotel, make the conclusion match the 5-point rule (or justify a new threshold), and say whether the scores are adjusted.
2. Base the monitoring groups on arrival month, or on fully matured booking months, so the cut-off artefact does not trigger the drift and AUC alarms.
3. Give the pilot numeric go/no-go criteria, a same-season comparison, and a length that lets outcomes arrive.
4. Add deployment routes for reminders and deposit policy, or explicitly scope them out.
5. Justify each threshold, name owners and a rollback, and add the presentation outline and app screenshot.
