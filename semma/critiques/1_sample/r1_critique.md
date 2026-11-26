# Critique: SEMMA · 1. Sample, round 1

Critic: `claude-opus-5-5` · 2026-11-26 06:26 UTC · cost $0.17 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **7**/10 | **8**/10 | **8**/10 | **0** |

> This is a strong Sample phase. It confirms what the target means with code, assigns roles the way the Enterprise Miner Input Data node would, argues for using all rows without rebalancing, and uses a time-based partition whose representativeness is checked by station, rain rate and season. The main problem is the target's time window. Rain is measured in the 24 hours to 9 am, so RainTomorrow covers 9 am today to 9 am tomorrow, and the 3 pm inputs fall inside that window. The 'evening before' use case and the label 'next day' both misdescribe this. Smaller weaknesses: the explanation for rows without a target is not backed by the evidence given, and a few terms and checks need tightening.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| SA1 | Done | 1.1 describes the source (BoM via rattle, MD5 cited), checks with code what the target means, and gives a roles table with ID, target and input roles. It states explicitly that nothing is rejected and that RISK_MM is absent. |
| SA2 | Done | 1.2 drops rows without a target, explains why there is no down- or over-sampling at a 22.4% rain rate, and checks station coverage by year. The reason given for the missing targets is asserted rather than verified (see R1-2). |
| SA3 | Done | 1.3 splits by time (train to 2014, validation 2015, test 2016 to Jun 2017), argues against a random split, discusses the boundary between partitions, and checks each partition for stations, rain rate and season. |

## Score justifications

- **Methodology coverage (9):** All three required outputs are present and developed in the methodology's terms. The only thinness is that rows without a target are explained but not profiled.
- **Technical soundness (7):** Row counts and shares add up, and the time split and boundary reasoning are correct. However, the target window overlaps the 3 pm inputs, and both the use case and the role description get this wrong. Cloud 0-9 is described as eighths, although 9 means sky obscured.
- **Evidence & reasoning (7):** Most claims are backed by code output. The cause of the missing targets is asserted, and the statistic offered for it doesn't support it. Validation rests on a single, unusually dry year, and that limit is noted only in passing.
- **Goal alignment & insight (8):** The user scenario, the cost of a missed rain against a false alarm, and the persistence baseline tie the work to the goal. The point about the forecast horizon, which matters most to the user, is missed, and so is the climate context for the dry 2015 spring.
- **Clarity & accessibility (8):** Well ordered and plain, and each step has a bolded takeaway. A few terms (interval, nominal, ordinal, MD5, Class-A pan) are not explained, and the very wide df.head dump is hard to read.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | soundness | major | "Rainfall, RainToday ... Rain in the 24 h to 9 am" together with "RainTomorrow ... Rain over 1 mm on the next day" and "decides the evening before" | RainTomorrow on day d is RainToday on day d+1, which is rain from 9 am on day d to 9 am on day d+1. The 3 pm inputs (Humidity3pm, Cloud3pm, Pressure3pm) are measured six hours into that window, and by evening part of the target period is already over. The task is really 'rain in the 24 h from 9 am today', not 'rain tomorrow', and the 'evening before' use case overstates how far ahead the model forecasts. This isn't leakage from the future, but it will flatter the 3 pm inputs and the advantage over persistence. | Restate the target as 'more than 1 mm in the 24 h from 9 am today to 9 am tomorrow'. Correct the use case, for example to 'an afternoon decision about tonight and early tomorrow'. Flag that the 3 pm inputs overlap the target window. Optionally, plan a 9 am-only input set as a sensitivity check in Model or Assess. |
| R1-2 | evidence | major | "they are the last day of a station's series or days before a gap: 57% of them also lack today's rainfall" | The cause is asserted, not checked. RainTomorrow is missing whenever the next day's RainToday is missing, which can happen without any gap in dates. The fact that 57% lack today's rainfall says nothing about tomorrow. The notebook also doesn't check whether the dropped rows cluster by station or period. | Count how many rows without a target are the last day of a series, how many come before a missing date, and how many come before a day with missing Rainfall. Show their spread by station and partition. Reword the claim to match what you find. |
| R1-3 | evidence | minor | "Spring 2015 was drier than usual (17.5% against 21–24%)" | The validation partition is one atypical year, which coincides with the strong 2015–16 El Niño. Tuning on it may not carry over to other years, and this limit is only noted, not discussed. | Name the likely cause (El Niño) and say that validation results depend on a single year. Commit to a rolling-origin or year-by-year check in Assess. |
| R1-4 | soundness | minor | "Cloud9am, Cloud3pm \| ordinal (0-9) \| Sky covered by cloud, in eighths (oktas)" | Oktas run from 0 to 8, and 9 means sky obscured, which is not a cloud amount. Treating it as ordinal puts 9 above full cover. | Count the 9 values and say how Modify will treat them, for example as a missing or separate category. |
| R1-5 | soundness | minor | source = DATA_PATH if DATA_PATH.exists() else f"{REPO_RAW}/semma/data/weatherAUS.csv" | The MD5 is cited but not checked in code, so a changed file or a URL fallback would go unnoticed. | Compute the file's MD5 after loading and assert that it matches the documented value. |
| R1-6 | coverage | minor | "ID: Date. It is never a model input itself" | In SAS EM, Date would take the Time ID role, and RainToday is a deterministic function of Rainfall, so it is a known redundant pair. Neither point is recorded in the roles. | Label Date as Time ID and note in the roles table that RainToday duplicates Rainfall. Screening in 2.5 can then reject one of them deliberately. |
| R1-7 | clarity | minor | df.head() output and roles table column "level" | The 23-column dump wraps and is hard to read. The terms interval, nominal, ordinal, MD5 and Class-A pan are not explained for Medium readers. | Transpose df.head() or show df.head(3).T. Add a one-line gloss of the measurement levels and a short note on MD5 and Class-A pan. |
| R1-8 | alignment | minor | "The bar to beat is the rule of thumb 'rain tomorrow if it rained today'" | The baseline is named but never quantified, so readers can't see how hard it is to beat. RainToday is also missing on some rows, which affects how persistence is scored. | Report persistence accuracy and its hit and false-alarm rates on the training rows. State how persistence will handle a missing RainToday. |

## Top revisions

1. Restate the target as rain in the 24 h from 9 am today. Correct the 'evening before' use case and flag that the 3 pm inputs overlap the target window.
2. Verify why the 3,267 rows lack a target (end of series, a date gap, or missing Rainfall the next day) and check that they are not concentrated in particular stations or periods.
3. Note that validation is a single, El Niño-affected year and plan a year-by-year robustness check.
4. Handle Cloud = 9 (sky obscured), mark Date as Time ID and RainToday as redundant, and assert the MD5 in code.
5. Quantify the persistence baseline now and explain jargon (measurement levels, MD5) for non-specialist readers.
