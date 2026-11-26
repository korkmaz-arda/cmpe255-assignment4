# Critique: CRISP-DM · 3. Data Preparation, round 1

Critic: `claude-opus-5-5` · 2026-11-26 04:15 UTC · cost $0.18 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **5**/10 | **6**/10 | **8**/10 | **8**/10 | **1** |

> This is a strong, well-organised Data Preparation phase. It covers all five CRISP-DM tasks, uses a careful time-based split that checks a stay has ended before its cutoff, writes the cleaning report as a table, and verifies the booking-night table so the cost model has no leakage. The main weakness is the new `batch_size` input. It is counted across the whole dataset, including bookings entered after the one being scored, and the deployed app could not compute it the same way. Its 72% cancellation rate may also come from duplicate rows or blocks that cancel together, not from real booking-time behaviour. Smaller gaps: some counts are asserted without output, two known anomalies in this dataset are not discussed, and the dataset description is thin.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DP1 | Done | 3.1 gives a column table with an inclusion/exclusion reason for each group, row rules, a time-based split with a stricter departure rule, and a justified choice between the two lead-skew remedies. |
| DP2 | Done | 3.2 has the clean() function, printed counts and a data cleaning report table (problem, rows, action, why). Price exactly 0 is explicitly kept. |
| DP3 | Weak | Derived attributes (nights, departure, batch_size, batch_id, agent_id) are built and batch_size is profiled. 'Generated records' is never addressed under 3.3: the booking-night table in 3.4 is effectively generated records but isn't named as such, and there is no statement that no synthetic or resampled rows are created. |
| DP4 | Done | 3.4 says there is a single source with no joins, then builds and validates the booking-night table, including a check that no train or validation booking occupies a test night. |
| DP5 | Weak | Reformatting is done through two scikit-learn pipelines, and a set summary is given. The dataset description is one paragraph: there is no data dictionary of the 19 inputs with type, range or missing values after preparation, and it says 119,210 bookings even though about 27.8k are not used for fitting. |

## Score justifications

- **Methodology coverage (8):** All five tasks are present under CRISP-DM names, with expected outputs. 'Generated records' is not named and the dataset description is thin.
- **Technical soundness (5):** The split and night-table design are correct and verified. However, batch_size is computed over the full dataset, including bookings entered later the same day, and can't be reproduced the same way when one new booking is scored. That is a leakage or train-serve mismatch that could inflate results.
- **Evidence & reasoning (6):** Most actions are justified. But the claim that batch_size is 'known when the booking is made' is asserted without a check, the counts of about 320 and 260 removed bookings have no output, and the possibility that duplicates explain the batch signal isn't examined.
- **Goal alignment & insight (8):** Choices trace back to the overbooking and deposit goals. The booking-night table and the lead-skew decision are useful and non-obvious. The batch signal is tied to tour-operator cancellations.
- **Clarity & accessibility (8):** Plain language, a clear order and takeaways after each output. There are a few small inconsistencies, such as different row counts and an unused val_nights, and the 'not used for fitting' group could be explained more clearly.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | blocking | d["batch_size"] = d.groupby(BATCH_KEY, dropna=False)["hotel"].transform("size") ... "This is known when the booking is made, because the whole block is entered together." | batch_size counts every matching booking in the full dataset, including ones entered after the booking being scored. The deployed app scores one booking at a time, so it would usually see batch_size = 1. This contradicts the intro claim that the app 'prepares new bookings in exactly the same way'. The feature may leak information and may not exist in deployment. | Define batch_size using only information available at scoring time, for example the number of matching bookings already entered, or a block size field from the reservation system. Document how the app gets it. Then re-profile cancel rate by band and compare it with the current version. |
| R1-2 | evidence | major | 21+   15522   0.720 | The dataset contains many exact duplicate rows. The strong batch signal may come from duplicates or from blocks that cancel all at once, not from booking-time behaviour. This is not examined, and correlated outcomes inside a block will overstate effective sample size and inflate any row-level validation. | Report how many rows are exact duplicates. Show how often blocks cancel all-or-nothing. State that batch_id will be used for grouped validation or sample weighting in Phase 4. |
| R1-3 | evidence | minor | "The rule removes about 320 bookings from training and 260 from validation." | These counts are not shown in any output. | Print the number of bookings excluded by the departure condition for each set. |
| R1-4 | evidence | major | Data cleaning report table (no row for deposit_type) | A well-known anomaly in this dataset goes unmentioned: 'Non Refund' bookings cancel about 99% of the time, which suggests a recording artefact. The same applies to the effect of keeping adr, whose timing isn't confirmed in this phase. Both are model inputs that could drive results. | Add a cleaning-report row for the Non Refund cancellation rate and state a decision: keep, flag or investigate. Link back to the 2.4 timing audit for adr. |
| R1-5 | coverage | minor | ### 3.3 Construct data ... "Three new columns are needed." | The 'generated records' output is not addressed. | State explicitly that no synthetic or resampled records are created, and that the booking-night table in 3.4 is the only generated-record set. |
| R1-6 | coverage | major | "Dataset description. The modelling table has 119,210 bookings, 19 inputs (11 numbers, 8 categories)..." | The description is thin. It has no data dictionary, and the headline count of 119,210 includes about 27.8k bookings that are never used for fitting. | Add a table listing each input with its type, range or number of levels, and missing values after cleaning. Give the counts for fitting and for scoring only separately. |
| R1-7 | clarity | minor | "Sets of the bookings on test nights: {'test': 26409, ...}" vs test set 26,502; val_nights = night_table(...) | The 93-booking gap, which is presumably day-use bookings with 0 nights, isn't explained. val_nights is built but never shown or used. | Add one sentence explaining the gap. Either use val_nights, for example for threshold tuning, or remove it. |

## Top revisions

1. Change batch_size so it uses only bookings already entered at scoring time, and document how the app computes it.
2. Check whether duplicates or all-or-nothing block cancellation explain the batch signal, and plan grouped validation by batch_id.
3. Address the Non Refund deposit anomaly in the cleaning report.
4. Expand the dataset description into a data dictionary and separate the fitting and scoring-only counts.
5. Print the counts excluded by the departure rule, and name 'generated records' explicitly.
