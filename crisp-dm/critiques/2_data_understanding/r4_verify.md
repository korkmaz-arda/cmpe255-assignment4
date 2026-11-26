# Verification: CRISP-DM · 2. Data Understanding, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:21 UTC · cost $0.17 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Seven of eight issues are resolved: R3-1, 2, 3, 5, 6, 7 and 8. R3-4 is only partly resolved, because the revised AUC sentence is garbled, the code comment still says numbers are banded for season, and the quality table still names the boosting and logistic models without a gloss. R3-7 omits the 'results with and without' note. A few minor wording and precision problems were introduced.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | Added `single = ~df.duplicated(booking_cols, keep=False)` and a 'single bookings only' column (Offline TA/TO 0.4 vs 40.1; Groups 1.1 vs 47.0). Text: 'Not on their own... among single bookings with no copies at all it is still 40% against 0.4% and 47% against 1%.' The wording was softened as the critic suggested. |
| R3-2 | yes | resolved | 'Two patterns stand out in these tables' now follows the deposit and segment tables. 'Comparing inputs on one scale' follows the AUC table ('The table above'). The agent paragraph follows the agent table. |
| R3-3 | yes | resolved | The TA/TO gloss sits in the paragraph right after the segment table, where Offline TA/TO first appears. |
| R3-4 | yes | partially_resolved | Text now says 'week and agent are treated as categories' and 'the models planned in 1.4'. But the sentence 'Numbers are cut into ten bands, and week and agent are treated as categories, so curved patterns such as season count' is now garbled. The code comment still says 'numbers in 10 equal-sized bands, so curved patterns such as season count too', which is wrong for week. The quality-table line 'The boosting model handles a missing price; logistic regression fills in the median' still names the models with no gloss. |
| R3-5 | yes | resolved | The code prints the 3 rows (2 adults/10 children type D adr 133; 2 adults/10 babies type D; 1 adult/9 babies type A). The table says they are 'one or two adults in a standard room (types A or D) at an ordinary price, which can't hold 9–12 people. 0 is the usual value.' Setting 0 is justified, though the justification is brief. |
| R3-6 | yes | resolved | 'removing them changes no figure in this phase at the precision reported.' |
| R3-7 | yes | resolved | Code computes the release share. The So-what says: '55% of all cancellations are Non Refund or part of a block whose copies all cancelled (61% at the city hotel, 38% at the resort)... 5.2 records it as a limit.' The critic also asked for a note that 5.1/5.2 can report results with and without them. That is only partly covered: it says 5.2 records it as a limit, not that results are reported with and without releases. |
| R3-8 | yes | resolved | Added a Corporate-segment check (81% of cancelled vs 85% of kept have a company). Text: 'the overall gap mostly reflects the segment mix. No direct timing test is possible, so it stays timing unknown; 5.1 measures what it would add.' |

## New problems introduced by the revision

- The 'copy group' share of block releases uses `duplicated(booking_cols)` among cancelled rows only, so the 'whole block cancelled' claim isn't strictly verified. A block with mixed outcomes could still count if two copies cancelled, so the 55% is an upper-ish estimate. The text says 'a block whose copies all cancelled'.
- Garbled sentence in the AUC paragraph: 'week and agent are treated as categories, so curved patterns such as season count' now reads as if categories are the reason. Also, the 'Season' example is now implied by week-as-category, but the code comment still says numbers are banded.
- The 'single bookings' control relies on the no-ID duplicate definition; 'no copies at all' is slightly overstated, since copies are defined by identical booking columns only.
- Previous mention of 'Country turns out to be a likely leak' is placed before the evidence, which is acceptable as a forward reference, but the Corporate 81% vs 85% check weakens nothing and is fine. The 'Recorded later' company check does not test for leak, only mix, and the text admits this.
