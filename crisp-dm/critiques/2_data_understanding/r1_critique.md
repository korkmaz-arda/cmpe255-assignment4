# Critique: CRISP-DM · 2. Data Understanding, round 1

Critic: `claude-opus-5-5` · 2026-11-26 04:16 UTC · cost $0.32 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **7**/10 | **9**/10 | **8**/10 | **0** |

> A strong Data Understanding phase. All four CRISP-DM outputs are present and named, the numbers match the outputs, and the column timing audit finds real insights: parking is recorded at arrival, country looks corrected at check-in, Non Refund bookings look like tour-operator room blocks, and the file is cut off at both ends. The main weaknesses are in reasoning: the text calls lead time "the strongest single signal" but its own tables show bigger gaps elsewhere, agent is listed as a key signal without being explored, and some leakage verdicts (adr, assigned room) rest on weak or contradictory evidence.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DU1 | Done | 2.1 has a report table covering source, file and MD5, size, period, what is not in the data, and loading problems, plus a statement on whether the data is enough for the goals. |
| DU2 | Done | 2.2 has a grouped table of every column with type, % missing, distinct values and examples, plus a written summary. It gives no numeric ranges or summary statistics. |
| DU3 | Done | 2.3 covers lead time, month, deposit, segment, the cut-off and cancellation timing, and ends with a five-point exploration report. |
| DU4 | Done | 2.4 covers missing values, odd values, duplicates and a column timing audit, and ends with a decision table. |

## Score justifications

- **Methodology coverage (9):** All four outputs are present and developed, with cross-references to 1.2, 1.4 and later phases. The description report is a little thin: it has no value ranges for numeric columns.
- **Technical soundness (8):** The numbers are consistent, the code does what the text says, and the duplicate and cut-off checks are well designed. A few slips (rows vs groups, a statement that contradicts its own number, a weak adr leakage test) don't change the conclusions.
- **Evidence & reasoning (7):** Most decisions are argued from outputs, especially parking, country and Non Refund. The central claim that lead time is the strongest signal is not compared against other variables and seems to contradict the tables. Agent is called a key signal without being examined, and some timing verdicts are speculative.
- **Goal alignment & insight (9):** Every finding is tied to the cancellation-at-booking goal, the cost model or the split, with an explicit 'so what'. The insights go well beyond textbook EDA: the cut-off affects the split, cancellation timing makes the cost model an upper bound, and country is both a leak and a fairness risk.
- **Clarity & accessibility (8):** Plain language, logical order, and most tables are followed by a takeaway. A few terms are unexplained (TA/TO, MD5) and the second figure has no takeaway of its own.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | evidence | major | "**Lead time is the strongest single pattern.**" and "1. **Lead time is the main single signal.** This supports the lead-time-only baseline." | Variables are never compared on an equal footing. The phase's own tables show bigger single-variable gaps elsewhere (Non Refund 99.4% vs 28.4% for No Deposit; Groups 61% vs Direct 15%). The baseline choice rests on this unsupported ranking. | Compute one comparable measure for each candidate input (e.g. single-column AUC, or the spread in cancellation rate weighted by group size) and show that lead time leads. Otherwise reword it to 'strongest continuous signal' and say why the baseline uses lead time rather than deposit type. |
| R1-2 | evidence | major | "2. **The channel matters:** market segment, agent and, it seems, group blocks." | agent is never explored in 2.3, and group blocks are only found later, in 2.4. The exploration report states a finding the exploration didn't produce. | Add a short agent analysis (cancellation rate for the top 10-15 agents by volume, and how widely rates vary within lead-time bands), or drop agent from the claim. |
| R1-3 | soundness | minor | "In 94% of copy groups, every copy has the same outcome" vs output "Rows in groups where every copy has the same outcome: 94%" | The code counts rows (weighted by group size), but the text says groups. The two shares can differ a lot because the largest group has 180 rows. | Report both the share of groups and the share of rows, or change the text to '94% of duplicated rows'. |
| R1-4 | soundness | minor | "**Assigned room:** a different room is assigned at check-in, so these bookings have, by definition, arrived." | The table shows 5.4% of these 14,917 bookings were cancelled, so they have not all arrived 'by definition'. The drop decision is right, but the reasoning contradicts the data. | Reword: 'mostly set at check-in; the few cancelled ones were probably reassigned before cancelling. The low 5.4% rate shows the column mainly records arrivals.' |
| R1-5 | evidence | major | "cancelled and kept bookings have almost the same median price (96 vs 93). That shows no sign of leakage. **Known at booking.**" | Similar overall medians can't rule out leakage: the price may be recalculated for stays that happen, or the split by segment and lead time may hide differences. The verdict claims more than the test can show. | Compare adr by cancellation status within hotel x market segment x lead-time band, and cite the dataset documentation on when adr is computed. Downgrade to 'no evidence of leakage found' unless that holds up. |
| R1-6 | coverage | minor | "\| All other booking, guest and channel columns \| Yes \| Booking details \| Keep \|" | previous_cancellations, previous_bookings_not_canceled and is_repeated_guest depend on matching guests, and the data has no guest ID. They are not checked for timing, though they could be computed over the whole file, including later bookings. | Add a row to the audit for the guest-history columns. Cite the dataset paper's definition ('prior to the current booking'), or check that first-year bookings have lower values. |
| R1-7 | coverage | minor | 2.2 data description table (type / missing % / distinct / examples) | Numeric columns have no ranges or summary statistics, so outliers (adr 5,400, children/babies = 10, parking = 8) are invisible here. The 5,400 value is stated in 2.4 but never shown in any output. | Add min, median and max for the numeric columns, and print the extreme adr rows in 2.4. |
| R1-8 | evidence | minor | "5. **Season is a weaker signal than lead time.** With only two years of data, each season is seen only once or twice" | Arrivals run from Jul 2015 to Aug 2017, so July and August are seen three times. The monthly pattern may also partly reflect the lead-time mix, which isn't checked. | Correct the count. Briefly check the month effect within lead-time bands, or note that the two may be confounded. |
| R1-9 | soundness | minor | "1. All copies have the same booking date, so the time-based split always puts them on the same side." | This only holds if the split is by booking date. If 3.1 splits by arrival date, the argument changes. The split basis is assumed but not stated. | State here that the planned split uses booking_date, and make 3.1 confirm it. |
| R1-10 | clarity | minor | "Offline TA/TO", "MD5", and the second figure ('Bookings per month' / 'Days before arrival...') | TA/TO and MD5 are not explained for Medium readers. The two-panel figure has no one-line takeaway of its own; the printed numbers carry it instead. | Explain both terms on first use (travel agent / tour operator; a file fingerprint) and add a one-line caption under each figure. |
| R1-11 | soundness | minor | "**Bookings with no guests:** 180." / "The remaining errors are few and easy to fix (3.2)." | The quality report lists genuine errors but gives no decision for each (drop or impute the no-guest rows, the 4 missing children counts, the two impossible prices), so the quality decisions are incomplete. | Add a decision column for these errors (e.g. drop the 180 no-guest rows, set missing children to 0, drop or cap the two impossible prices) with a one-line reason each. |

## Top revisions

1. Back up 'lead time is the strongest single signal' with a like-for-like comparison (single-column AUC or information value) across candidate inputs, or reword it, because deposit type and segment show larger gaps.
2. Explore agent before listing it as a key signal; the exploration report should only state what 2.3 actually shows.
3. Fix the assigned_room_type reasoning (5.4% cancelled contradicts 'by definition arrived') and test adr by cancellation status within segment and lead time, not with one overall median.
4. Say whether the duplicate-outcome figure counts rows or groups, and state that the duplicate safeguard needs the split to use booking_date.
5. Add numeric ranges to the description report, check the guest-history columns for timing, and give a fix decision for each genuine error.
