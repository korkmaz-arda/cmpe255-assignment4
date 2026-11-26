# Critique: CRISP-DM · 3. Data Preparation, round 2

Critic: `claude-opus-5-5` · 2026-11-26 04:57 UTC · cost $0.14 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **6**/10 | **7**/10 | **8**/10 | **0** |

> This revision fixes most of round 1. Excluded counts, the Non Refund and price rows, generated records, the data dictionary and the 93-booking gap are all handled properly. Defining scoring as end of the booking day makes the computed batch_size available at scoring time, because booking_date is part of the key. Two gaps remain: the manual-entry path in deployment doesn't match the training definition, and the end-of-day choice changes the brief's 'moment of booking' without discussing it. The silent removal of previous_cancellations is the main new evidence gap.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DP1 | Weak | 3.1 has a column table with grouped reasons, the departure rule with printed counts (322 / 259) and the lead-skew decision. But previous_cancellations, previously an input, now sits under 'timing unclear or leak risk' with no reason, while previous_bookings_not_canceled stays in. |
| DP2 | Done | 3.2 has clean() plus a cleaning report table with rows, action and reason, now including Non Refund (14,587) and price timing, linked to 2.4 and 5.1. |
| DP3 | Done | 3.3 defines nights, departure, batch_size, batch_id and agent_id, profiles cancel rate by block band, and explicitly states that no synthetic or resampled records are created. |
| DP4 | Done | 3.4 states there is a single source, builds the booking-night table with checks (243 nights, 145,054 rows, set membership, the 93 day-use bookings) and says where val_nights is used. |
| DP5 | Done | 3.5 gives the input lists, set summary, an 18-row data dictionary, separate fitting and scored-only counts, and the two preprocessing pipelines. |

## Score justifications

- **Methodology coverage (9):** Every task and output is present under CRISP-DM names, including generated records and a real dataset description. The only thin spot is that the DP1 rationale doesn't cover one changed exclusion.
- **Technical soundness (7):** The split, the departure rule, the night table, block-safe early stopping and the pipelines are correct, and the counts reconcile (each set's drop from 3.1 to 3.5 sums to the 180 no-guest rows). Under end-of-day scoring the computed batch_size is legitimate. Two problems remain: the manual-entry path in deployment doesn't reproduce the 16-field definition, and the key includes adr, whose timing is uncertain.
- **Evidence & reasoning (6):** Most decisions are argued. However, previous_cancellations is dropped with no reason while its twin is kept. The 31,994 duplicate figure and the 0.0016 AUC ablation are claimed in the change log but don't appear in the section. Outliers in the dictionary (55 adults, 10 babies) get no decision.
- **Goal alignment & insight (7):** The night table, the lead-skew decision and the block signal are tied to overbooking and the cost model. But the move to end-of-day scoring departs from the brief's 'at the moment a booking is made' without asking whether deposit and reminder actions still work a day later.
- **Clarity & accessibility (8):** Plain, well ordered, and each output has a takeaway. Small issues: the 4.3 vs 4.4 fold references aren't distinguished, the reconciliation of 3.1 and 3.5 counts is left to the reader, and missing % is shown at a precision that hides the two unknown prices.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | evidence | major | "Excluded: timing unclear or leak risk \| special requests, waiting list, company, country, previous cancellations (each measured in 5.1)" | previous_cancellations was a model input in round 1 and was dropped without explanation; the change log doesn't mention it either. It is a strong known predictor. If its timing is in doubt, previous_bookings_not_canceled is built the same way and should face the same doubt, yet it is kept. | Add one or two sentences, citing the 2.4 finding, that explain why previous_cancellations is a leak risk. Then either exclude previous_bookings_not_canceled for the same reason or explain why it differs. Record the change as a loop-back from 2.4. |
| R2-2 | soundness | major | "a daily batch, with a revenue manager entering the block size for a single booking" | In training, batch_size counts bookings that match on 16 fields (including price, meal and room type). A manager's idea of 'block size' (for example a group of 20 rooms of mixed types) will often differ, so the manual path creates a train-serve mismatch on one of the strongest inputs. | Make the daily batch compute batch_size with the same construct() code from the day's booking export, and make that the only route. If manual entry must stay, define exactly what the manager counts so it matches BATCH_KEY, or fall back to batch_size = 1 and report the score difference that causes. |
| R2-3 | alignment | major | "The model therefore scores bookings at the end of the day they are made, not the instant they are entered." | The brief asks for a likelihood 'at the moment a booking is made' to drive deposit policies. Scoring at the end of the day may come after the point where a deposit can be required, and same-day arrivals (lead time 0) will have arrived before they are scored. This trade-off isn't discussed. | State which actions still work with day-end scores (overbooking and reminders do; deposits only if they can be requested after confirmation). Report the share of bookings with lead_time 0 or 1 that a day-end score can't help, and note the change of scoring moment against the 1.x business objectives. |
| R2-4 | soundness | minor | BATCH_KEY = [..., "customer_type", "adr"] and cleaning report "Price may be revised later \| — \| Kept" | If adr can be revised after booking, using it in the block key lets later edits split or merge blocks. That adds post-booking information to batch_size, not just to adr. | Either remove adr from BATCH_KEY and show the band table is essentially unchanged, or state that the 5.1 test without price also rebuilds batch_size without adr. |
| R2-5 | evidence | minor | "Blocks also tend to cancel all at once: 95% of copy groups have a single outcome (2.4)." | The change log cites 31,994 exact copies, but this section never gives the number, and the 95% figure is only cited, not shown. Readers can't tell how much of the 21+ band is exact duplication. | Print the number of rows in groups with batch_size > 1 and the share of groups with a single outcome, using the batch_id just built. |
| R2-6 | evidence | minor | "adults  0 to 55 (median 2)" ... "babies  0 to 10 (median 0)" | The dictionary shows implausible maxima (10 babies, 55 adults in one booking) and 0-adult bookings, but no cleaning decision is recorded. | Add a cleaning-report row: check the extreme rows and state keep, cap or remove with a reason. Large adult counts may be group bookings; 10 babies is likely an entry error. |
| R2-7 | clarity | minor | "the random folds in 4.4 are drawn by block" vs code comment "The number of trees is chosen with the time-based folds instead (4.3)" | Two fold schemes in two subsections are mentioned without saying which is for what, so it reads as a contradiction. | Say it in one sentence: '4.3 tunes the models with time-based folds; 4.4 calibrates with random folds grouped by batch_id.' |
| R2-8 | clarity | minor | "The table above is before the 180 no-guest rows are removed in 3.2." / "missing %  0.0" for adr | Readers have to work out for themselves that 53,409→53,348, 11,545→11,508, 26,565→26,502 and 27,871→27,852 add up to 180. adr shows 0.0% missing, which looks like it contradicts 'two prices set to unknown'. | Add a one-line reconciliation (61 + 37 + 63 + 19 = 180). Show a missing count instead of, or next to, the percentage in the dictionary. |

## Top revisions

1. Explain why previous_cancellations is excluded, and apply the same test to previous_bookings_not_canceled (R2-1).
2. Make the deployed batch_size come only from construct() on the daily export, or define the manual entry to match BATCH_KEY exactly (R2-2).
3. Discuss what end-of-day scoring means for deposit decisions and same-day bookings against the brief (R2-3).
4. Show the duplicate and single-outcome counts here, and check adr's role in the block key (R2-5, R2-4).
5. Record a decision on extreme values in the dictionary, and clean up the 4.3/4.4 and count-reconciliation wording (R2-6, R2-7, R2-8).
