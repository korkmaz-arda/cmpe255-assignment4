# Critique: SEMMA · Whole notebook, round 3

Critic: `claude-opus-5-5` · 2026-11-26 10:40 UTC · cost $0.75 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **8**/10 | **8**/10 | **7**/10 | **0** |

> Most of the round-2 fixes are real. The summary and 6.2 now state both cutoffs honestly. The 5.4 "any cost ratio" claim is gone. The morning logistic regression and network now use the linear-safe inputs, and the morning network is checked over more seeds. The lag test now has its own settings grid, a screen and a check, and it is carried into 3.5 and 5.5. Three problems remain. The lag gain is partly an effect of comparing models with different numbers of leaves. The alignment check and the reading guide both claim more than the code shows. Length (R2-9) was not addressed. Overall this is a strong, leakage-safe, well-evidenced notebook, held back mainly by its length.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| NB1 | Done | All SEMMA steps plus scoring are present and developed, with expected outputs named in each section. No stubs. |
| NB2 | Done | The lag loop-back now runs from 3.5 to 4.6 to 5.5. The multi-day-total finding in 2.4 drives the Modify masking and the scoring script's input rules. The cutoff drift found in 5.4 feeds the re-checks in 6.2. |
| NB3 | Done | 'Result in brief' leads with the cutoff-free AUC result, then gives the KS-cutoff and default-cutoff figures with the 'indicative' caveat. It is accurate, though dense. |
| NB4 | Weak | Remaining inconsistencies: 4.1 says 4.6 'reuses those settings', but the morning boosting has its own grid. 4.6 says 'each lag' is checked, but only Humidity3pm_yday is. 4.6 says the six morning settings are 'all within 0.002 of each other', but 0.8414 to 0.8437 is a 0.0023 spread. The change-log row 'Drop for linear models … 4' doesn't reflect the new parents-only rule. |
| NB5 | Done | 5.5 lists specific limitations: input timing, one atypical validation year, a cutoff rule chosen with test knowledge, station biases, two-day targets, rows without yesterday, and correlated days. Each conclusion is tied back to the persistence goal. |

## Score justifications

- **Methodology coverage (9):** Every phase and output is present, and the lag loop-back is now recorded in 3.5, 4.6 and 5.5. The only thin spots: add_lags is still not shown, and the change log was not updated for the new drop rule.
- **Technical soundness (8):** The design is leakage-safe, the numbers match the outputs, the morning models now share the same preparation, and the seed check is done. There is one slip: the lag gain compares a 31-leaf lagged model with the 15-leaf morning model, which roughly doubles the stated gain. It doesn't change the decision not to deploy the lags.
- **Evidence & reasoning (8):** The cutoff claims are now honest and caveated. The remaining overclaims are minor: 'each lag' is said to be checked when one is, and 'within 0.002 of each other' is slightly off.
- **Goal alignment & insight (8):** Everything is framed around a 9 am forecast that beats persistence. Low-confidence rows are now flagged in the output. Useful non-obvious findings include the cloud-gap signal within stations, the two calm-wind effects pointing opposite ways, and the stations whose bias persists. The control on low-confidence rows is advisory only.
- **Clarity & accessibility (7):** Definitions and takeaways are good throughout. But the length problem from R1-8 and R2-9 stands and the notebook grew. The new reading guide misdescribes 4.6. Notes about earlier drafts add noise for Medium readers.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | clarity | major | 4.1 'Reading guide. 4.2–4.5 tune the full (reference) model… readers following the deployed model can skip to 4.6'; whole of 4.2–4.6 | This repeats R2-9: a pointer was added but nothing was shortened, and 4.6 itself grew (lag grid, alignment check, seed refits). 4.6 is now a single code cell of about 80 lines with 15 outputs. The declining reason, that each table is the Model-node output, doesn't stop the outputs moving to the end while the code order stays the same. | Split 4.6 into short subsections: 4.6a full-model choice, 4.6b deployed model, 4.6c model types on the 9 am inputs, 4.6d yesterday's readings. Each gets one code cell and a three-bullet takeaway. Move the per-family grids from 4.2–4.5 into a collapsed 'Reference model details' block, or after 6.2, and keep one summary table in 4.6a. |
| R3-2 | soundness | minor | 4.6: 'they raise the validation AUC by +0.004 (−0.000 to +0.008)' and 5.5 'added about 0.004 AUC' | The gain compares the lagged model at 31 leaves (0.8455) with the morning model at 15 leaves (0.8417). The morning model at 31 leaves already scores 0.8437, so like for like the lags add about 0.002, and roughly half of the stated gain comes from the leaves setting. | Also report the gap at the same setting, 31 leaves for both (about +0.002). In 5.5, write 'about 0.002–0.004 AUC depending on the setting'. The conclusion (not deployed) gets stronger. |
| R3-3 | evidence | minor | 4.6: 'A check confirms each lag is the same station's reading from the day before.' | The code checks only Humidity3pm_yday, and add_lags is still not shown. So the alignment of the other eight lags, including the two 24-hour changes, is asserted rather than checked. | Loop the check over every column in sp.LAG_COLS, with the 24-hour changes checked against today's value minus yesterday's, and print one True/False per lag. Or print the add_lags source with inspect.getsource. |
| R3-4 | clarity | minor | 4.1 Reading guide: '4.6, which reuses those settings for the 9 am inputs' | This is wrong for the deployed model. The morning boosting is tuned on its own six-setting grid (15 leaves chosen), not reused from the full model (31 leaves, rate 0.1). Only the comparison models reuse 4.2–4.4 settings. | Write: '4.6 tunes the deployed model on its own grid and refits the other model types with their 4.2–4.4 settings for comparison.' |
| R3-5 | evidence | minor | 4.6: 'They score 0.841–0.844, all within 0.002 of each other, so the rule keeps the simplest' | 0.8414 to 0.8437 is a 0.0023 spread. The rule compares each setting to the best, not settings to each other. The chosen 15-leaf model (0.8417) is exactly 0.0020 below the best, right at the boundary, which is worth saying. | Write: 'the simplest, 15 leaves (0.8417), is just within 0.002 of the best (0.8437), so the rule keeps it'. |
| R3-6 | coverage | minor | 3.6 change log: '("Drop for linear models (3.5)", "Humidity9am, Pressure9am, Temp9am, MinTemp", "4", …)' | imputed_inputs now drops a parent only when its difference is among the inputs. For the morning inputs this means few or no columns are dropped, but the change log and 3.5 still say four are always dropped. | Add a line saying that on the 9 am inputs only the reference station is removed (or list what is dropped), and print the column count of the morning linear-safe table. |
| R3-7 | alignment | minor | score_rain.py: '"rain_warning": (p >= cut).astype(int)'; odd example 'NewStation 0.374825 1 0 low' | Low-confidence rows still get rain_warning = 1, and the bias on those rows is upward. A user reading only rain_warning gets inflated warnings, so the control stays advisory. | Add a --withhold-low option that blanks rain_warning when warning_confidence is low, or make that the default and document it. |
| R3-8 | clarity | minor | 4.6 'The settings differ from earlier drafts of this notebook…'; 6.1 'What changed from earlier drafts.' | Notes about draft history mean nothing to a Medium reader and add length. | Move them to a short changelog at the end, or delete them. Keep the 5.1 disclosure about the cutoff rule, because that one affects how the test figures should be read. |

## Top revisions

1. Address length for real: split 4.6 into four short subsections with three-bullet takeaways, and collapse the full-model tuning grids (4.2–4.5) into a reference block with one summary table.
2. Report the lag gain like for like (31 leaves for both, about +0.002) and update 5.5.
3. Check every lag's alignment, or show add_lags, instead of claiming 'each lag' from one column.
4. Correct the reading guide: the deployed model has its own grid and is not reused from 4.2–4.5. Also fix 'within 0.002 of each other'.
5. Add an option to withhold warnings on low-confidence rows, and update the change log for the parents-only drop rule.
