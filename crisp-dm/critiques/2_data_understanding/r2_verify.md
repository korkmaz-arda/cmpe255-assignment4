# Verification: CRISP-DM · 2. Data Understanding, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 04:55 UTC · cost $0.15 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Ten of the 11 issues are resolved with evidence in the new text. R1-10 is partial: TA/TO is glossed only late, and the figure captions only describe the panels. The main new risks are minor: a speculative explanation of previous_cancellations, in-sample AUC inflation for agent and country that isn't quantified, and cross-references to 3.1, 3.2 and 4.4 that can't be checked here.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | Single-input AUC table added: agent 0.716, country 0.701, lead_time 0.689, deposit 0.663. Claim reworded to 'strongest numeric input'; baseline justified as simple, known for every booking, with no per-category table. In-sample bias for agent/country is admitted. |
| R1-2 | yes | resolved | Agent table for the 12 largest agents, overall and by lead band, added. Text: 'ranges from 7% (agent 28) to 73% (agent 1). Within the 31–90-day band, it still runs from 4% to 54%.' Both figures match the table. Report item 2 cites it. 'Group blocks' dropped from the claim. |
| R1-3 | yes | resolved | Output: 'Copy groups where every copy has the same outcome: 95% of groups, 94% of their rows'. Text now says '95% of copy groups (holding 94% of their rows)'. |
| R1-4 | yes | resolved | 'mostly set at check-in. The few cancelled ones (5.4%) were probably reassigned before cancelling. The low rate shows the column mainly records arrivals.' The audit table now says 'Mostly set at check-in'. |
| R1-5 | yes | resolved | New cell compares adr within hotel × segment × lead band (42 cells with ≥500 bookings): median +5.5, middle half +0.1 to +14.5. Verdict downgraded to 'no clear evidence of leakage'. adr's audit status changed to 'Probably'. The dataset documentation on when adr is computed is not cited, but the downgrade covers the issue. |
| R1-6 | yes | resolved | Guest-history cell by arrival year added. The dataset paper's definition is cited. previous_cancellations is excluded because of an anomaly (99% vs 17%). New audit rows cover previous_cancellations, previous_bookings_not_canceled and is_repeated_guest. |
| R1-7 | yes | resolved | 2.2 table now has min/median/max columns (adr −6.38 / 94.575 / 5400). The 2.4 price cell prints both impossible-price rows. |
| R1-8 | yes | resolved | '26 months of arrivals, so most months appear twice and July and August three times. The monthly pattern may also partly reflect the mix of lead times'. Report item 5 now says 'two or three times'. The lead-time mix is noted as a possible confound, not tested, which the fix allowed. |
| R1-9 | yes | resolved | 'The split in 3.1 is by **booking date**, and all copies share one.' 3.1 is outside this section, so the confirmation there can't be checked. |
| R1-10 | yes | partially_resolved | MD5 is glossed ('a fingerprint of the file's contents'). TA/TO is glossed only late, in the Country paragraph, but 'Offline TA/TO' appears earlier in tables and text. The captions are one-line descriptions ('Left: ... Right: ...') placed below the figures, not takeaways. The author's table says 'above' the notes. |
| R1-11 | yes | resolved | The decision table covers the impossible prices (set to unknown), the 180 no-guest rows (remove), the 4 missing children (set to 0), and the other odd values. Each has a reason. |

## New problems introduced by the revision

- Audit table says 'Both are single rows, shown in a later cell', which is clumsy. Impossible prices are 'set to unknown' in 3.2 but adr is 'Keep', so the imputation isn't specified here.
- The AUC code sets x to fillna(-1) for numeric columns, then maps by group mean only for object columns or agent. previous_cancellations and is_repeated_guest are used raw, which is fine. But the AUC for agent uses fillna(-1) on a numeric column and then maps its group means, so NaN agents form their own group. That is acceptable but not stated.
- The text claims country is a 'likely leak (2.4)' in the AUC paragraph, before the evidence is shown. Mild forward reference.
- The guest-history explanation ('counter picks up other cancelled copies in a block') is speculation presented as 'looks like'. It is hedged, but untested. The 2015 previous_cancellations rate of 20% of bookings is not reconciled with the 2015 'repeat_guest' share of 2.9%.
- The claim that 'Agent and country ... scored here on the same data, so their numbers are a little flattering' is not quantified. With 333 agents the in-sample AUC could be inflated by more than a little, so lead time's rank behind them is uncertain.
- The section's duplicate safeguard 3 adds 'model checks that use random folds keep each block in one fold (4.4)', a new cross-reference that can't be verified here.
- 'Recoded Undefined meal to SC' and 'Remove 180 no-guest rows' are decisions applied in 3.2, but the removal could affect the duplicate and cost-model counts. This isn't discussed.
