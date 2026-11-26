# Critique: SEMMA · 2. Explore, round 1

Critic: `claude-opus-5-5` · 2026-11-26 06:26 UTC · cost $0.22 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **6**/10 | **6**/10 | **7**/10 | **8**/10 | **0** |

> This is a solid, well-organised Explore phase. It uses only the training partition, its station-by-season finding (Darwin vs Perth) is a real insight, and its analysis of structural missingness is good. It has three main weaknesses. The screening AUCs are measured in-sample and quietly count missingness as a signal. Some extreme values are declared "real weather" without being checked. The printed Cloud3pm summary is misleading and the text glosses over it. The phase also never compares any input with the persistence baseline it is meant to beat.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| EX1 | Done | 2.1: describe() table with 1%/99% percentiles, skew and missing %; 4×4 histograms; wind-direction frequencies; a bulleted summary. |
| EX2 | Done | 2.2: rain rate by decile band for 6 inputs, RainToday, station range (driest and wettest 5), month, and a Darwin vs Perth month table. |
| EX3 | Done | 2.3: correlation heatmap, pairs with \|r\|≥0.7, hierarchical variable clustering at average \|r\|≈0.7, and a decision on redundant inputs. |
| EX4 | Done | 2.4: station×variable missingness heatmap, count of stations that never record each variable, structural share of missing values, extreme-value check. Missingness is not related to the target or to time, and WindDir9am's 7.4% missing is not explained. |
| EX5 | Weak | 2.5: single-input AUC ranking, but the 'shortlist' is every input. The screening measure is in-sample and includes a missing band. Derived/date inputs and the RainToday–Rainfall overlap are not screened. |

## Score justifications

- **Methodology coverage (8):** All five required outputs are present. The screening shortlist is thin: it keeps everything and does not screen derived or seasonal inputs.
- **Technical soundness (6):** The partition discipline is right. But the screening AUC is an in-sample target encoding with a 'nan' band, and the Cloud3pm top band is misreported. Multi-day accumulated Evaporation/Rainfall totals were not checked, which could change how the data is prepared.
- **Evidence & reasoning (6):** Most claims are tied to outputs. But 'outliers are real weather', 'none is pure noise', 'persistence is weak' and 'trees choose one per cluster' are asserted or argued weakly.
- **Goal alignment & insight (7):** The station×season finding and the structural-missingness finding feed directly into later phases. The obvious goal-linked point is missed: Humidity3pm alone (AUC 0.80) already beats the persistence signal (0.66).
- **Clarity & accessibility (8):** Plain language, a logical order and takeaways after each block. A few terms (skew, qcut bands, band AUC) and the figures could be explained more.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | def single_auc ... x.map(y.groupby(x).mean()) ... "Even the weakest score is clearly above 0.5, so none is pure noise." | Each input is replaced by its training-set band rain rate, and the AUC is scored on the same rows. This is in-sample target encoding, so it is biased upward, most of all for Location (49 levels) and the 16-level wind directions. Also, astype(str) turns NaN into a 'nan' band. Sunshine, Evaporation and Cloud are missing by whole stations, so their AUCs partly measure station identity, not the variable. With about 99k rows, an in-sample AUC of 0.54 above 0.5 does not show that an input carries signal. | Compute the encodings out-of-fold (e.g. 5-fold within training) or score on validation years. Report AUC on non-missing rows separately from the gain due to missingness. Use a permutation baseline, such as the AUC of a shuffled input, before claiming 'not noise'. |
| R1-2 | soundness | major | "Cloud3pm: lowest band 3.8% -> highest band 0.0%" / "Sunshine and cloud work the other way." | Cloud is discrete (0–9), so qcut with duplicates='drop' leaves a top band (8,9] that holds only the rare value 9 (sky obscured). The printed 'highest band 0.0%' is that tiny group, not the cloudy days, and the text ignores it. The text then groups cloud with sunshine as working 'the other way', but more cloud means more rain, the same direction as humidity. | Tabulate the rain rate per okta (0–9) with counts. State that rain rises with cloud cover. Flag the value 9 as a special code with n days, and carry it into Modify (e.g. set it to missing or to its own flag). |
| R1-3 | evidence | major | "Evaporation of 82 mm at Woomera is a desert heatwave." / "Outliers are real weather, not errors." | 82 mm of pan evaporation in one day is far above plausible daily values, and 30 days exceed 50 mm. BoM gauges are sometimes read after several days, so the totals may be multi-day accumulations, and the same is true of very large Rainfall values. Coffs Harbour (Nov 2009 floods) and Townsville (Cyclone Yasi, 3 Feb 2011) can be checked against records, but the evaporation claim is only asserted. | Check whether the extreme days follow missing days at the same station (a sign of accumulation), and cite the BoM events for rain and gusts. If the values are accumulations, set them to missing or flag them in Modify rather than only log-transforming them. |
| R1-4 | alignment | major | "Persistence is real but weak. Rain follows 46.8% of rainy days and 15.1% of dry ones." | Persistence is the baseline the project must beat, yet the phase never links the screening results to it. RainToday's AUC is 0.663, while Humidity3pm alone reaches 0.796 and Sunshine/Cloud3pm about 0.71, so several single inputs already outperform persistence. Calling a threefold lift 'weak' also undersells the baseline. | Add one line in 2.2 or 2.5: 'The persistence rule ranks days at AUC 0.66; afternoon humidity alone reaches 0.80, so beating persistence is realistic, and the question is by how much in the top deciles.' Reword 'weak' as 'strong but far from decisive (47% precision)'. |
| R1-5 | evidence | minor | WindDir9am: missing 7.4%, stations that never record it 0; WindSpeed9am missing 1.1% | About 6 percentage points of WindDir9am values are missing while the speed is present, which is most likely calm days (speed 0, so no direction). That missingness is informative, but it is not discussed, and nothing relates missingness to the rain rate. | Cross-tab missing WindDir9am against WindSpeed9am==0, and treat missing direction as a 'Calm' level in Modify. Add the rain rate for missing vs present values of the main high-missing inputs. |
| R1-6 | evidence | minor | "Logistic regression handles the overlap through regularisation, and trees by choosing one input from each cluster." | Trees do not choose one input per cluster; they can split on several correlated inputs or switch between them. Regularisation also does not make collinear coefficients interpretable. | Say that the correlated inputs are kept because the models tolerate redundancy, that coefficients within a cluster will not be read individually, and that the cluster representatives (e.g. Temp3pm, Pressure3pm) are the fallback if the logistic model is unstable. |
| R1-7 | coverage | minor | "Shortlist decision: keep every input." | The screening does not cover the inputs the phase itself calls important (station×season, month), and it ignores that RainToday is just Rainfall>1 mm, which makes the two redundant. Keeping everything is a decision, but it is not really a shortlist. | Add the month and RainToday/Rainfall overlap to the screening table. Name the inputs you would drop first if the models need pruning (e.g. Temp9am, MinTemp, one of the pressures). |
| R1-8 | clarity | minor | "Each input is scored on its own with the same measure: the AUC of its rain rate by band" | Medium readers will not know what AUC means intuitively or what 'band' means. Also, the figures have no one-line takeaway of their own; the text after each block covers several figures at once. | Add a sentence such as: 'AUC is the chance that a randomly chosen rainy-tomorrow day gets a higher score than a randomly chosen dry one.' Define 'band' as a tenth of the days sorted by the input. Add a short caption under each figure. |

## Top revisions

1. Redo the single-input screening out-of-fold (or on validation years), separate the signal from missingness from the signal in observed values, and add a shuffled-input baseline.
2. Tabulate Cloud by okta with counts, fix the 'other way' statement, and handle Cloud=9 explicitly.
3. Check the extreme Evaporation and Rainfall values for multi-day accumulation after missing days before calling them real weather.
4. Compare the single-input AUCs with RainToday's 0.663 to frame how far beyond persistence the models can go.
5. Explain WindDir missingness as calm days and relate missingness to the rain rate.
