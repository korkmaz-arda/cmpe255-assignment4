# Verification: SEMMA · 3. Modify, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 07:00 UTC · cost $0.10 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most items are fixed. R2-1, R2-4 and R2-8 are only partly resolved. R2-1 leaves residual flag/station collinearity. R2-4's evidence lives in an unseen section 2.4, and the masking is not in a change log. R2-8 has no AUC gloss and no 'obscured' note. The revision also leaves unexplained column counts (96/92 vs the old 97) and an unexplained 'temp' flag group.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | partially_resolved | New: "the 9 am parent of each difference is therefore dropped (Humidity9am, Pressure9am, Temp9am, MinTemp)"; linear-safe 92 columns; the old odds-ratio 'confirms' claim is removed. Gaps: TempRange = MaxTemp − MinTemp and TempChange = Temp3pm − Temp9am. Dropping MinTemp and Temp9am removes the parents, so this works. But the 'filled' flags can still be collinear with the station columns (never-record flags), and the text admits this. Also 4.2/4.4 are not shown, so the change can't be verified there. The text says dropping happens for 'logistic and network', which is fine. |
| R2-2 | yes | resolved | "One 'filled' flag per instrument (11)... Rainfall and RainToday share one, the two pressures one, and the two cloud readings one"; flagged_ lists 11 groups; the note says a never-recording station's flag 'acts like a station marker'. Overlap rates for merged pairs are not printed, but the grouped fill shares are shown. |
| R2-3 | yes | resolved | Added 'Unusual pressure change \| Distance from the station-month's usual change'; the U-shape is stated; 'unusual pressure change input gives the linear models the size of the departure'. PressureChange_unusual appears in the column list. The text does not say that trees use the raw value, which is minor. |
| R2-4 | yes | partially_resolved | Masking now covers Rainfall: {'Evaporation': 2902, 'Rainfall': 1505}, and the roles list includes it. But the claimed evidence ('post-gap inflation 1.79× and 2.87×, 2.4') is not shown in section 3, and the BoM practice is not cited here. The step is not in a change-log row; it appears only under 'Masked' in the roles bullets. Support rests on an unseen section 2.4. |
| R2-5 | yes | resolved | Rule: "log(1 + x) for amounts that can't be negative ... when \|skew\| > 1"; the table shows Evaporation as log(1 + x) and the wind speeds as no. The text matches the code. |
| R2-6 | yes | resolved | The calm_table cross-tab is printed per direction column with days and rain %. Calm for gusts is defined as 'a recorded speed of 0'. Note that the WindGustDir calm row shows '-', so the definition is not exercised. |
| R2-7 | yes | resolved | native_inputs() is restored; the printed shapes are 96, 92 and 36; the columns are printed by role, with flag and wind names (truncated with '...'). |
| R2-8 | yes | partially_resolved | AUC is labelled ('single-input AUC of 0.77–0.80'), the okta scale is given as 0–8 with code 9 set to missing, and the U-shape sentence is fixed. But AUC is still not glossed, and the morning model is described only as 'tests how much can be done without them' / 'inputs known by 9 am'. 'Code 9 = sky obscured' is not stated. |
| R2-9 | yes | resolved | Code comment '# optimistic: days aren't independent' plus the text 'The ± ranges assume independent days... so they are optimistic.' The cloud code 9 count is printed (3). |

## New problems introduced by the revision

- Column count inconsistency: the old table had 97 columns (35+13+49). The new tree version has 96 and the linear version 92, but the text does not reconcile them. 35 inputs + 1 unusual + 11 flags + 49 stations + month = 97 or so. The author does not explain why 96, or how 92 follows from dropping 4.
- 'Imputed' for the tree is stated as 96 columns, but the code passes month as an input too. The 'inputs' count was 35, and the unusual pressure input makes 36. This is not explained.
- The 3.2 flag-share table now reports 'any missing in group' rates (pressure 11.6, cloud 45.3, temp 3.0). It adds a 'temp' flag group that appears nowhere in the old list, with no explanation of which columns it covers.
- Section 3.1 text still says 'We use option 3, and 4.6 tests option 1'. After the changes, the claim that the flag carries a signal 'which 2.4 showed' depends on section 2.4 and cannot be checked here.
- Section 3.5 states the 'usual 2–4 hPa fall ... is the driest case (18.9%)', but the 18.9% bin is (-4,-2]. The pressure bins also cover different ranges, so the claim 'A larger fall (21.4%) is rainier' mixes in the (-30,-4] bin. This is acceptable but loose.
- The 'Avoiding exact duplicates' paragraph also leaves 'filled' flags perfectly collinear with station columns for never-record stations. It is acknowledged in 3.2 but not handled for the linear models.
