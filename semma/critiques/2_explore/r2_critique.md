# Critique: SEMMA · 2. Explore, round 2

Critic: `claude-opus-5-5` · 2026-11-26 06:45 UTC · cost $0.29 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **6**/10 | **8**/10 | **8**/10 | **0** |

> This revision is a real improvement. The screening AUCs are now out-of-fold by year, the okta table fixes the cloud error, the accumulation check finds that the Evaporation extremes are multi-day totals, and the screening is now tied to the persistence baseline. What remains is mostly evidence. A data-preparation rule covering 2,902 values rests only on the 30 most extreme days. Several numbers and cross-references have no output behind them (skew 1.1, the 2,902 count, '(1.1)'). The claim that missingness carries no signal rests on pooled rates only. The phase sets up Modify well.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| EX1 | Done | 2.1: summary table with 1%/99% percentiles, skew and missing %; histograms of all 16 numeric inputs; wind-direction frequency table; bullet summary. |
| EX2 | Done | 2.2: rain rate by tenth for four inputs, a per-okta cloud table with counts, RainToday, station range (driest and wettest 5), month, and a Darwin vs Perth month table. |
| EX3 | Done | 2.3: correlation heatmap, pairs with \|r\| ≥ 0.7, hierarchical variable clusters, and a keep/fallback decision. |
| EX4 | Done | 2.4: station × variable missingness heatmap, structural share, calm vs not-recorded wind directions, present vs missing rain rates, accumulation check for the extremes, Cloud = 9 and range checks. |
| EX5 | Done | 2.5: out-of-fold single-input AUC table with and without missing rows, month and station × month added, a keep-all decision with a named drop-first list. |

## Score justifications

- **Methodology coverage (9):** All five outputs are present and developed. The screening now includes the seasonal inputs and a drop-first list. The shortlist is still 'keep everything', but that decision is argued.
- **Technical soundness (8):** Partition discipline holds, the encodings are out-of-fold by year, and the cloud and evaporation handling is now correct. Small issues remain: Rainfall extremes after a gap are treated differently from Evaporation, and a binary rule's AUC is compared with continuous inputs. Neither changes the conclusions.
- **Evidence & reasoning (6):** The R1 claims are now backed by output. But new assertions have nothing behind them: Evaporation skew 1.1, the 2,902-value rule, the '(1.1)' redundancy, 'missingness carries no rain signal' from pooled rates, and 'clearly above 0.5' for Temp9am (0.523 vs month 0.520).
- **Goal alignment & insight (8):** Persistence is now explicitly benchmarked. The station × month finding and the structural missingness both feed later phases. The persistence comparison could be made at the rule's own operating point, which is what lift by decile will measure.
- **Clarity & accessibility (8):** The text is plain, every block has a takeaway, and AUC and band are now defined. 'Skew', 'regularised regression' and 'structural' are still undefined. The wind table has no takeaway line.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | evidence | major | "Modify sets every Evaporation value that follows a missing day to missing (2,902 values)." | The evidence covers only the 30 days above 50 mm. The rule removes every value after a gap, about 2,900 values or roughly 5% of the recorded Evaporation, without showing that ordinary post-gap readings are inflated. The 2,902 count is not produced by any code shown (3% of 61,878 training values is about 1,860, so it presumably covers all years). Alternatives such as dividing by the gap length, or flagging the value instead of removing it, are not considered. | Compare post-gap and normal Evaporation (median and ratio by gap length, ideally per station) to show that the inflation is general. Print the count the rule affects in training, and say which rows the 2,902 refers to. State briefly why setting values to missing beats dividing by the gap length. |
| R2-2 | evidence | minor | "Evaporation is less skewed than it first looks (1.1), once multi-day totals are removed in 3." | No output shows skew 1.1. The table shows 3.1, and the text cites a result from a later phase. | Compute the skew after masking the post-gap values here and print it, or drop the number. |
| R2-3 | evidence | minor | "Missingness carries no rain signal... so filling in values won't smuggle in information." | The comparison pools all stations. Missingness is mostly structural by station, and station itself predicts rain (7% to 37%), so similar pooled rates can hide within-station differences. The non-structural part (37% of the missing Cloud3pm values, 14–19% for Sunshine and Evaporation) is never checked. The 'smuggle' sentence also confuses two things: imputation cannot leak the target, while a missing-indicator could act as a proxy for station. | Compare present vs missing rain rates within the stations that record each variable. Reword to: 'missing values at recording stations show no rain signal, so no missing-indicator is needed'. |
| R2-4 | soundness | minor | "Rainfall > 150: 30 days, 13% of them right after a missing day (all days: 1%)" / "Rainfall extremes are mostly genuine... They are kept" | Post-gap days are 13 times over-represented among the Rainfall extremes. The 4 such days are probably accumulations, by the same logic that removed Evaporation. Post-gap Rainfall also sets RainToday, which is the baseline. Treating the two variables differently is not argued. | Apply the same post-gap check to all Rainfall values (and therefore RainToday). At least flag or mask the post-gap extremes, or explain why Rainfall is different. |
| R2-5 | alignment | minor | "Persistence is beaten on its own. RainToday scores 0.65, so afternoon humidity alone (0.79) already ranks days far better." | RainToday is a yes/no rule with a single operating point, so its AUC is not directly comparable with a continuous ranking. The project will be judged on lift and captured response by decile. The 47% precision figure from 2.2 is not reused here. | Compare at the rule's own flag rate. Take the top ~22% of days by Humidity3pm, report their rain rate and captured response, and set these against persistence's 46.8% precision and its capture. This previews the Assess metrics. |
| R2-6 | evidence | minor | "RainToday and Rainfall are redundant (1.1), and both are kept on purpose." | The redundancy is not shown in this phase, and 1.1 is not visible. 'On purpose' gives no reason. The table actually shows that Rainfall (0.683) carries more than RainToday (0.651). | State that RainToday = Rainfall > 1 mm (a one-line check), and give the reason for keeping both. For example, RainToday encodes the baseline rule, and Rainfall adds the amount (0.68 vs 0.65). |
| R2-7 | evidence | minor | "All but month alone score clearly above 0.5" | Temp9am scores 0.523, almost the same as month (0.520), so it is not 'clearly' above 0.5 when month is not. There is still no null reference for what a useless input scores under this out-of-fold scheme. | Add a shuffled-input AUC as a reference row. Reword to say that Temp9am and month are near the floor, and that month is kept only for its interaction with station. |
| R2-8 | clarity | minor | "Its skew is 10.0" / "Regularised regression shares weight" / "this is mostly *structural*" | 'Skew', 'regularised regression' and 'structural' are not explained for Medium readers. The wind-direction table has no takeaway line under it. brier_score_loss is imported but never used. | Add short plain glosses: skew = how lopsided the distribution is; regularised = penalised so that correlated inputs share weight; structural = the station never measures it. Add a one-line takeaway under the wind table and remove the unused import. |

## Top revisions

1. Show that post-gap Evaporation values are generally inflated (not just the 30 extremes) before masking 2,902 values, and derive that count in code.
2. Apply the same post-gap accumulation check to Rainfall, and so to RainToday, or justify treating it differently.
3. Compare persistence with Humidity3pm at the same flag rate (precision and capture), not only by AUC.
4. Back or remove the unsupported numbers and pointers: skew 1.1, '(1.1)' redundancy, 'clearly above 0.5' for Temp9am.
5. Check missingness against rain within recording stations before claiming it carries no signal.
