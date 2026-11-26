# Verification: SEMMA · 3. Modify, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:15 UTC · cost $0.11 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> All 10 issues are resolved in the new text. The changes are the drop='first' reference station, the speed-conditioned direction flags with the calm gust flag dropped, printed evidence for the unusual pressure change, both calm rows, the rewritten dry-days sentence, the full roles table and change log, the column arithmetic, the AUC definition, and the split Rejected line. Minor new issues: the AUC values changed without comment, the penalised-model statement is missing from 3.x, and some change-log cells are vague.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | drop="first" if linear; 'Adelaide is the reference and gets no column (48 columns)'; unseen station treated like Adelaide. Author said penalised/not interpreted, but that statement isn't in the new 3.3 text (only in 4.2, not shown); the identifiability fix itself is done. |
| R3-2 | yes | resolved | 'Direction lost although a speed above 0 was measured (41–52 days per column): a "missing" flag'; 'Direction and speed both missing: no direction flag'; WindGustDir_calm absent from the roles table; counts updated to 95/90/35. |
| R3-3 | yes | resolved | Prints the rain rate by fifth (19.4 to 31.5) and AUC 0.566 vs 0.581 raw. The text says the median is 'learned inside the pipeline on training only', that raw plus distance gives a V-shape with different slopes, and that boosting uses the raw change only. |
| R3-4 | yes | resolved | 'Calm afternoons (838 days) ... 32.6% ... well above it. So the two calm flags stay separate.' |
| R3-5 | yes | resolved | 'The remaining skew comes from the 63% of dry days. The log input plus RainToday cover most of it, and trees split on the zeros directly.' |
| R3-6 | yes | resolved | Printout: 'because the day before has no reading (multi-day totals: 1.79x and 2.87x the usual, 2.4)'. The definition of a missing day is deferred to 2.4 and is not visible here; acceptable. |
| R3-7 | yes | resolved | The roles table prints in full with max_colwidth None and counts. A change-log table is added with step, columns affected, how many, reason. Some 'how many' cells are vague ('values after a day with no reading', 'all gaps'). |
| R3-8 | yes | resolved | '34 numeric inputs + 1 unusual + 11 flags + 49 stations'; '95 − 4 − 1'; '34 numeric inputs ... + the station as one category'. The temp group is defined as 'the four temperatures (minimum, maximum, 9 am, 3 pm)'. |
| R3-9 | yes | resolved | 'the chance that a random rainy-tomorrow day scores higher than a random dry one; 0.5 is a coin flip, 1 is perfect; a falling input counts as well as a rising one'. |
| R3-10 | yes | resolved | 'Replaced everywhere: raw Rainfall, Evaporation, RainToday and the compass directions' and 'Rejected for linear models only: Humidity9am, Pressure9am, Temp9am and MinTemp'. |

## New problems introduced by the revision

- The AUC values shifted without comment (PressureChange 0.576 to 0.581, Humidity3pm 0.794 to 0.795, MinTemp 0.553 to 0.559). The new feature count is 34 where it was 35. These probably follow the wind-flag change, but the text doesn't explain the shift. The 'Unusual pressure change' AUC (0.57) is now above the 'Pressure change' AUC (0.58)? No, it is below. But the prose 'because the banded single-input AUC already captures a U-shape' is muddled: a single AUC can't capture a U-shape.
- The text says the 'unusual' column goes to 'the tree also' and linear models, but the roles table includes PressureChange_unusual in the 'derived' role for the linear version only. The 95-column arithmetic counts it, so this is consistent, but the 'Derive' change-log row says '7 new' (4 differences + 1 unusual + 2 season) while the sin/cos season is 2 columns. This is fine, but the 'Replace' row says '6' without a breakdown.
- The 'Station' change-log row ('49 -> 49 columns (48 for linear) or 1 category') is awkward. The 'penalised, station coefficients not interpreted' statement the author claims is not in 3.x text. The tree's 'one 0/1 column per station' is stated, but nothing about regularisation of the logistic model appears in this section.
- The 'temp' flag claim 'within stations, only the cloud gap clearly carries a signal (2.4)' is a new assertion that relies on a section not shown here. Minor: the 'Rainfall and RainToday share one [flag]' text keeps 'Rainfall is flagged with RainToday', but RainToday_raw is introduced in the code with only an inline comment.
