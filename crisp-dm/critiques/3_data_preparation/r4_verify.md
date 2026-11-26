# Verification: CRISP-DM · 3. Data Preparation, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:21 UTC · cost $0.10 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Seven of the eight issues are resolved in the text, with evidence printed or quoted. R3-7 is only partly resolved. It relies on an undefined 4.2 widening of validation that conflicts with the single validation set described in 3.1/3.5. The deposit scope change is now recorded, but it rests on an unverified policy assumption.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | New 'A change of scope, recorded here' paragraph: 'A deposit is part of the rate the guest chose when booking, and deposit_type is itself recorded at that moment... We can't check the hotels' actual policy, so deposit policy is moved out of scope... objective 2 is served by reminders only.' Gives a real reason, admits it is unverified, and records it as a scope change. The 5.3 confirmation can't be checked in this section. |
| R3-2 | yes | resolved | Code prints 'Group placeholders: price 0 in 12/12, cancelled in 12/12', output shown, and the report row cites it. |
| R3-3 | yes | resolved | '88% of the 2015 bookings with a previous cancellation are block copies, and 99% of them cancelled... rises from 1.4% in 2015 to 3.5% in 2017'. Both numbers quoted, though not computed in this section (they come from 2.4). |
| R3-4 | yes | resolved | Code now uses data.loc[data['set']=='test','lead_time'] <= 1; output 'Test bookings (2017) that arrive the same day or the next day: 10.4%'; text says '10.4% of 2017 (test) bookings'. |
| R3-5 | yes | resolved | scorable() holds both filters, used as clean(df[scorable(df)]). Text: 'such a booking is flagged for manual review instead of being scored.' The 6.1 step and app/features.py are not visible here. Also, the printed counts still use separate no_guests and group_placeholders lines, which duplicate the rule. |
| R3-6 | yes | resolved | Report row 'No adults, but children \| 223 \| Kept \| Plausible... 38% cancelled, close to average'. The code prints the count. The reason is thin: '38% cancelled, close to average' compares with the 37% overall rate, which is not stated here. |
| R3-7 | yes | partially_resolved | Added: 'The validation data that tunes and calibrates the models (4.2–4.4) has the same short-lead skew, so 4.2 widens the earlier validation period to include long-lead bookings, and the per-band reporting applies there too.' It names the data and the reporting. But it relies on an unseen 4.2 change. It doesn't say which data sets the threshold. It also contradicts the 3.5 summary, where validation is a single set with 25.2% cancelled and a 21-day median, and where the training/validation counts are unchanged. |
| R3-8 | yes | resolved | 'Preparing the data here raised a doubt, so we went back to 2.4 and added a history check.' The label is now 'arrive the same day or the next day'. |

## New problems introduced by the revision

- 3.1 says 4.2 'widens the earlier validation period to include long-lead bookings'. That conflicts with the rest of 3.1/3.5, where validation is one set (Aug–Dec 2016, 11,508 rows, stay-must-finish rule). The widened period isn't defined in this section, and it would change the long-lead rows now called 'not used for fitting'.
- The scorable() fix leaves the filter logic duplicated. The no_guests and group_placeholders lines are recomputed outside it for reporting, so the two copies can drift.
- The 3.3 scope paragraph rests on an admitted guess ('We can't check the hotels' actual policy'). The project drops one of the three brief uses on an assumption, and the scope change is not flagged for sign-off by the business owner.
- The deposit reasoning is only partly coherent. deposit_type being a model input is not a reason to stop requesting deposits. The case that remains is that the hotel can't change terms after confirmation, which is the unverified policy claim.
