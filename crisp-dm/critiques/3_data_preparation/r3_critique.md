# Critique: CRISP-DM · 3. Data Preparation, round 3

Critic: `claude-opus-5-5` · 2026-11-26 05:32 UTC · cost $0.24 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **7**/10 | **7**/10 | **8**/10 | **0** |

> This is a strong Data Preparation phase. All eight round-2 issues are really fixed, and the set counts reconcile: 53,336 + 11,508 + 26,502 + 27,852 = 119,198, with 192 rows removed (180 + 12). The biggest problem left is that deposit policies, one of the brief's three uses, are dropped in a single sentence whose logic doesn't hold. The other gaps are small: the claim about the 12 group placeholders is not shown, the 2.4 history check is cited without numbers, the 8.1% figure is computed on the wrong population, and the row filters sit outside the reusable clean() code.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DP1 | Done | 3.1 column table sorts every column into inputs or one of three exclusion reasons. The previous_cancellations drop is now explained as a loop-back from 2.4. Row rules (the departure rule, 322/259 left out) and the lead-skew decision are argued. |
| DP2 | Done | 3.2 clean() plus a 10-row cleaning report with row counts, actions and reasons. It now covers the outliers and the group placeholders. Only the 0-adult bookings with children have no recorded decision. |
| DP3 | Done | 3.3 builds nights, departure, batch_size, batch_id and batch_size_no_adr, and shows the cancel rate by band. It states that no synthetic records are created and that the generated records are the booking-night rows. |
| DP4 | Done | 3.4 says there is a single source table and builds the booking-night table (145,054 rows), with checks of which sets occupy test nights. |
| DP5 | Done | 3.5 has the set summary, a data dictionary with missing counts, the two preparation pipelines, and a written dataset description. |

## Score justifications

- **Methodology coverage (9):** Every task and output is present under its CRISP-DM name, and loop-backs to 2.4 and 1.1 are recorded. The only thin spot is the cleaning report, which leaves out the 0-adult bookings.
- **Technical soundness (8):** The split, the departure rule, the block key, the train-serve consistency of batch_size and the pipelines are all correct, and every count reconciles. Minor slips: the 8.1% uses all bookings rather than the population being scored, the row filters are not part of the reusable clean(), and the code never says how a new booking with more than 10 adults or no guests is handled.
- **Evidence & reasoning (7):** Most decisions are now argued and the outputs back them. Three points are still only asserted: the placeholders being 'priced 0, all cancelled', the 2.4 history check that separates the two previous-booking counts, and what to do about 0-adult bookings.
- **Goal alignment & insight (7):** The block signal, the night table and the move to day-end scoring are tied to overbooking and reminders, and the change to 1.1 is acknowledged. However, deposit policies, one of the brief's three named uses, are put out of scope with a reason that doesn't follow.
- **Clarity & accessibility (8):** The writing is plain and well ordered, every output has a takeaway, and the fold schemes and count reconciliation are now spelled out. Two phrases are confusing: the label on the 8.1% line and 'a loop back from this phase'.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | alignment | major | "A deposit can only be requested after confirmation, so it is out of scope (5.3)." | The reasoning doesn't hold. If a deposit can only be requested after confirmation, a day-end score could still drive it, so being after confirmation is not a reason to drop it. Deposit policies are one of the three uses named in the brief, and dropping them changes the project scope, yet this is recorded as a wording 'refinement' of 1.1. | Say what actually blocks deposits. For example: the deposit type is fixed at confirmation and is itself a model input, or hotel policy doesn't allow a deposit to be requested later. If day-end deposit requests are possible, keep deposits in scope. Either way, record it as a change to the 1.x business objectives, not a refinement of wording. |
| R3-2 | evidence | minor | group_placeholders = df["adults"] > 10  # 12 rows: whole groups entered as one booking, price 0, all cancelled | The reason for removing these 12 rows rests on a claim (price 0, all cancelled) that is not printed. Removing rows that all cancelled also nudges the target rate down, and readers can't check this. | Print adr and is_canceled for the 12 rows, or a one-line summary such as 'adr == 0: 12/12, cancelled: 12/12'. |
| R3-3 | evidence | minor | "the 2.4 history check ... found that it mostly counts the other copies of a block. Previous completed stays passes the same check (its share rises over time)" | This check decides that one strong predictor is dropped and its twin is kept, but neither result is quantified here. | Quote the 2.4 numbers in one line: the share of previous_cancellations > 0 that sit inside a block, and the share of previous_bookings_not_canceled > 0 by year. |
| R3-4 | soundness | minor | print(f"Bookings with lead time 0 or 1 day ...: {(data['lead_time'] <= 1).mean():.1%}") | The 8.1% covers all 119,198 bookings, including the 27,852 never used for fitting. It is not the share of the bookings the deployed model will score, so the claim 'it does not help the 8.1%' uses the wrong denominator. | Compute the share on the test set, or on the most recent months, and say which population it describes. |
| R3-5 | soundness | minor | data = clean(df[~no_guests & ~group_placeholders]) | The intro promises that functions prepare new bookings 'in exactly the same way', but the two row filters sit outside clean(). The code doesn't say what the deployed batch does with a new booking that has no guests or more than 10 adults. | Move both filters into a function used by both training and the 6.1 batch, and state the serving rule (for example, flag such bookings and don't score them). |
| R3-6 | evidence | minor | dictionary: "adults  0 to 10 (median 2)" | Bookings with 0 adults but with children or babies remain, and no cleaning decision is recorded. The verifier flagged the same gap. | Add a cleaning-report row with the count and a keep/remove decision, with the reason. |
| R3-7 | soundness | minor | "Validation bookings must finish by 31 December, so long-lead ones can't qualify." | The decision paragraph only deals with the test skew. Validation is heavily short-lead (median 21 days, 25% cancelled). Anything tuned or calibrated on it will inherit that skew, and the section doesn't say which data 4.4 calibrates on. | Add one sentence naming the data used for calibration and threshold choice, and say whether the per-band reporting also applies to it. |
| R3-8 | clarity | minor | "the 2.4 history check (a loop back from this phase)" and "(arrive before or on the day after a day-end score)" | The direction of the loop-back is unclear, and the label on the 8.1% line is hard to parse. | Write 'found while preparing data here, so we went back to 2.4 and added a history check', and use the label 'arrive the same day or the next day'. |

## Top revisions

1. Fix the deposit-policy reasoning: say what actually stops day-end scores from driving deposits, and record the change as a scope change against 1.x.
2. Print the evidence for the 12 group placeholders (price 0, all cancelled) and quote the 2.4 history-check numbers behind the previous_cancellations decision.
3. Move the no-guest and more-than-10-adults filters into a shared function and state the serving rule for such bookings.
4. Compute the same-day/next-day share on the population that will be scored (the test set) and fix its label.
5. Add a cleaning decision for 0-adult bookings, and say which data 4.4 calibrates on, given the validation set's short-lead skew.
