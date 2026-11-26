# Critique: CRISP-DM · 2. Data Understanding, round 3

Critic: `claude-opus-5-5` · 2026-11-26 05:31 UTC · cost $0.32 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **9**/10 | **8**/10 | **9**/10 | **8**/10 | **0** |

> This is a strong revision. Ten of the twelve round-2 issues are fixed with real tests: single-day block releases, out-of-fold AUCs, the No Deposit country test, the previous-cancellation block test, the adr definition, party-size handling and the deposit-policy 'so what'. The numbers match the outputs. What remains is small. One verdict overclaims (the 'No' to the Non Refund explanation of the Portugal gap). The order and cross-references in 2.3 are confusing, and TA/TO is still explained after first use. Two ambiguous fixes for odd rows are applied without evidence.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| DU1 | Done | 2.1: source, file size and MD5, size, period, what is not in the data, loading problems, target composition (cancelled plus no-show), and an adequacy statement for the goals. |
| DU2 | Done | 2.2: table of every column with type, missing %, distinct count, range and examples, grouped by meaning, plus a report covering 'recorded later', ID-as-label and the volume being adequate. The extreme values flagged here are now handled in 2.4. |
| DU3 | Done | 2.3: lead time and season by hotel, deposit and segment rates, out-of-fold single-input AUCs, agent within lead-time bands with Non Refund share, data cut-off at both ends, cancellation timing, and a five-point exploration report that points to 3.1, 3.3, 4.4 and 5.1. |
| DU4 | Done | 2.4: counts of missing and odd values with decisions, duplicate analysis with safeguards, timing evidence table, focused checks (country, Non Refund, adr, history), a column timing audit and a gate statement. |

## Score justifications

- **Methodology coverage (9):** All four outputs are present and fully developed in CRISP-DM terms. The promise made in 2.2 about extreme party sizes is now kept. There is no remaining gap to speak of, and no loop-back was needed.
- **Technical soundness (9):** The leak-free AUC design (GroupKFold by identical bookings, deciles for numbers, week as a category) is correct. Every quoted number matches the outputs. The remaining slips are trivial: setting 10 children to 0 rather than to missing, and 'changes no figure' for the 180 removed rows, which is stated as absolute.
- **Evidence & reasoning (8):** Most decisions are now backed by a test or a citation. The Portugal 'No.' goes further than its test, which removes Non Refund rows but not the other operator blocks in Offline TA/TO and Groups. A few small fixes ('entry errors', 'company may be filled in at invoicing') are asserted.
- **Goal alignment & insight (9):** Findings trace to the split, the cost model, R1 and the three uses in the brief. The deposit_type-as-channel point and the block-release point are useful, non-obvious insights. The one missing step is quantifying how many cancellations are probably block releases, which matters for overbooking.
- **Clarity & accessibility (8):** Plain, with takeaway captions and explained AUC and MD5. In 2.3, the interpretation of the deposit and segment tables sits after the AUC and agent tables and refers to 'the first table above' for what is the third. TA/TO is glossed after first use. The text says all numbers are banded when week and agent are not. 'Boosting' and 'logistic regression' are unexplained.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | evidence | minor | "Could the Non Refund blocks explain this, since they are almost all Portuguese? No. Among No Deposit bookings only, the gap stays large" | The No Deposit test removes Non Refund rows but not other Portuguese operator or group blocks that cancel together. The large gaps are in Offline TA/TO and Groups, the block channels, while Online TA shows only 34% vs 45%. Blocks could still drive the gap, so 'No' overclaims. | Repeat the comparison on bookings that are not in a copy group (single bookings only). If the gap survives, keep the claim. If not, write 'not only' instead of 'No'. The exclusion decision stands either way. |
| R3-2 | clarity | minor | "**Two patterns stand out in the tables.**" ... "The first table above scores each input on its own" | The deposit and segment interpretation comes after the AUC and agent tables, and the AUC table is the third table above, not the first. Readers have to scroll back to match text to tables. | Place the 'Two patterns' paragraph (with the TA/TO gloss) directly after the deposit and segment tables. Put the AUC explanation right after the AUC table and the agent paragraph after the agent table. |
| R3-3 | clarity | minor | "(TA/TO = travel agents and tour operators; ...)" placed after the agent table; "Offline TA/TO" first appears in the market_segment table | R2-10 is still only partly fixed: the term is explained after it has been shown and used. | Move the gloss to directly under the market_segment table (this is resolved if R3-2 is done). |
| R3-4 | clarity | minor | "Numbers are cut into ten bands so that curved patterns such as season count" vs code `col not in ("agent", "arrival_date_week_number")`; quality table "The boosting model handles a missing price; logistic regression fills in the median." | Week (the season example) is not banded; it is treated as a 53-level category, and agent is treated as a category. The table also names model types that Medium readers haven't met yet. | Write 'Numbers are cut into ten bands; week and agent are treated as categories, so curved patterns such as season count.' Add a brief gloss or forward reference for the two models (e.g. 'the two models planned in 4.1'). |
| R3-5 | evidence | minor | "10 children or 9–10 babies \| 3 \| Set to 0: entry errors." | No evidence (e.g. the rows' adults, room type or price) is shown that these are entry errors. Setting them to 0 also asserts a value rather than marking it unknown. | Print the 3 rows. Then either justify 0 (e.g. 2 adults in a standard room) or set the value to missing and impute, consistent with the price rule. |
| R3-6 | soundness | minor | "They are 0.15% of rows and cancel less than average (14%), so removing them changes no figure in this phase." | Removing the rows would shift the duplicate counts (13% are copies) and rates slightly. The claim is true at the reported rounding but is stated as absolute. | Write 'changes no figure in this phase at the precision reported'. |
| R3-7 | alignment | minor | "A block released months ahead is a different event from a guest cancelling" | The point is made, but its size isn't. For overbooking, readers need to know what share of the 44,224 cancellations are probably block releases (Non Refund alone is about 14,500, roughly a third). | Add one line: the share of cancellations that are Non Refund or in cancelled copy groups, by hotel. Say that 5.1/5.2 can report results with and without them. |
| R3-8 | evidence | minor | "**Company:** this may be filled in at invoicing. **Timing unknown.**" | This is an unsupported guess. The 17.5% vs 38.2% gap is shown, but there is no check of the kind used for the other columns. | Either add a quick check (e.g. company share among cancelled vs checked-out rows within the Corporate segment) or say plainly that no test was possible and that 5.1 will measure it. |

## Top revisions

1. Re-test the Portugal gap on single (non-copy) bookings and soften 'No.' if the gap shrinks (R3-1).
2. Reorder 2.3 so each interpretation sits under its table, with the TA/TO gloss under the segment table, and fix the 'first table above' reference (R3-2, R3-3).
3. Quantify the share of cancellations that are probable block releases, by hotel, to make the overbooking 'so what' concrete (R3-7).
4. Correct the banding description to note that week and agent are treated as categories, and gloss the model names (R3-4).
5. Print and justify the 3 child/baby rows, or set them to missing rather than 0 (R3-5).
