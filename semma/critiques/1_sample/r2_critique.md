# Critique: SEMMA · 1. Sample, round 2

Critic: `claude-opus-5-5` · 2026-11-26 06:45 UTC · cost $0.25 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **6**/10 | **7**/10 | **8**/10 | **8**/10 | **0** |

> This is a strong revision. The target is now defined correctly, the causes of missing targets are counted, the MD5 is asserted, the roles are fixed, and the persistence numbers are worked out. The persistence-versus-always-dry finding is a real insight. The main remaining problem is new: the timing check stopped at the 3 pm readings. Per the Bureau of Meteorology's Daily Weather Observations notes, several inputs are recorded after the mid-afternoon decision time: the wind gust and sunshine to midnight, and the maximum temperature over the 24 h from 9 am. The other gaps are small: an uncomputed 1% figure, the Cloud = 9 values never counted, a loose representativeness claim, and a leftover wide table.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| SA1 | Done | 1.1 covers the source, an asserted MD5, a check that the target equals the next day's RainToday, and a roles table with time ID, target, the redundant RainToday and measurement levels with glosses. The roles table doesn't give when each input becomes available (see R2-1), and the Cloud = 9 values are labelled but not counted. |
| SA2 | Done | 1.2 counts the rows without a target by cause and by year, justifies using all rows without re-balancing, and checks station coverage. It doesn't show a spread by station or partition, or test whether the dropped rows are linked to rain. |
| SA3 | Done | 1.3 gives the time split, a table of rows, dates, stations and rain rate, rain rate by season, the boundary argument, the El Niño caveat and the persistence baseline. |

## Score justifications

- **Methodology coverage (9):** All three outputs are present and developed in SAS EM terms, including the redundant pair and the time ID. Two small items are thin: the Cloud = 9 values are labelled but not counted, and the rows without a target are not profiled by station.
- **Technical soundness (6):** The numbers are consistent: persistence accuracy recomputes to 76.1% from the hit and false-alarm rates. The time split and the boundary argument are correct. But inputs that are recorded after the stated decision time (WindGust*, Sunshine, MaxTemp) are not flagged. That is an unchecked leakage risk against the mid-afternoon use case and the planned 9 am model. The MD5 check is also skipped on the URL fallback.
- **Evidence & reasoning (7):** Most claims now rest on output. A few are still asserted: the 1% missing RainToday share, the claim that dropping rows doesn't favour any period (2015 loses about 3.7% of its rows, against about 2.5% elsewhere), the El Niño link, and representativeness judged only from station counts.
- **Goal alignment & insight (8):** The use case, the nowcast-versus-forecast framing and the finding that always-dry beats persistence on accuracy are useful and tied to the goal. However, persistence is still not stated as a point on the ROC curve, and it is quantified only on the training years, not the years models are judged on.
- **Clarity & accessibility (8):** Plain and well ordered, with glosses and bolded takeaways. The original wide df.head() dump is still there next to the new transposed view, and 'SEMMA's ranking measures' is left unexplained.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | soundness | major | "Some inputs are read at 3 pm (humidity, cloud, pressure, temperature, wind). They fall *inside* that window" and the roles table rows for MaxTemp, Sunshine, WindGustDir/WindGustSpeed | The timing check covers only the 3 pm readings. According to the BoM Daily Weather Observations notes, WindGustDir and WindGustSpeed are the strongest gust in the 24 h to midnight, Sunshine is hours of sunshine in the 24 h to midnight, and MaxTemp covers the 24 h from 9 am. All three are finalised after a mid-afternoon decision, and the gust and MaxTemp windows overlap the night of the target window. An evening storm gust is strongly linked to rain that night. These inputs can leak information against the stated use case and would inflate the advantage over persistence. They would also contaminate a 'morning model' unless they are explicitly excluded. | Add an 'observation window / known by' column to the roles table, checked against the BoM notes. Mark WindGust*, Sunshine and MaxTemp as known only after the decision time. Either reject them for the afternoon model or state the decision time honestly as midnight. List exactly which variables make up the 9 am-only set used in 4.6 and 5.4. |
| R2-2 | evidence | minor | "They are spread over all years, slightly more in 2015 (654), so dropping them doesn't favour any period." | As a share of rows, 2015 (the validation year) loses about 3.7%, against about 1–2.7% in other years. The rows are not broken down by station or partition. The code also doesn't test whether a missing next-day reading is linked to rain. For example, a missing BoM rain day is often followed by a reading that totals several days, which also distorts RainToday. | Show the rate of missing targets by partition and by station. Compare the rain rate on the day after a missing reading with the overall rate. Reword the claim to match what you find, and flag the multi-day totals for Explore. |
| R2-3 | coverage | minor | "ordinal (0-8)", "Sky covered by cloud, in eighths (oktas); 9 = sky obscured" | This was only partly fixed from R1-4. The section never counts the 9 values or says how Modify will treat them. The '3 cases, set to missing' appears only in the author's changes table. | Print (df[['Cloud9am','Cloud3pm']]==9).sum() and add one sentence saying that Modify sets them to missing. |
| R2-4 | evidence | minor | "A missing `RainToday` (1%) counts as "no rain" for persistence." | No code produces the 1% figure, and it is not clear whether it refers to all rows or the training rows. | Compute train['RainToday'].isna().mean() inside the persistence cell and print it. |
| R2-5 | alignment | minor | "The bar to beat is **"rain tomorrow if it rained today"** (persistence)." | The later finding that always-dry beats persistence on accuracy leaves readers unsure what 'beating persistence' means. Persistence is a single point on the ROC curve, quantified only on training, while models will be judged on validation and test. | State that persistence is the ROC point (false-alarm rate 15.2%, hit rate 46.2%), equivalent to an AUC of about 0.655, and that a model beats it if its curve passes above that point. Report the same three numbers for validation and test. |
| R2-6 | soundness | minor | if DATA_PATH.exists():     md5 = hashlib.md5(DATA_PATH.read_bytes()).hexdigest() | When the URL fallback is used, the fingerprint check is skipped silently, so a changed remote file would go unnoticed. | Hash the bytes that were actually read, whatever the source, for example by fetching them with requests or urllib and then calling pd.read_csv(io.BytesIO(b)). Assert the hash in both cases. |
| R2-7 | evidence | minor | "All 49 stations appear in every partition." and "in line with the strong 2015–16 El Niño" | Representativeness is judged by distinct station counts only. Three stations join in 2013 and are thin in training, so the station mix may differ between partitions. The El Niño link is given without a source. | Show each partition's share of rows by station, or flag stations whose share in a partition differs from training by more than a set amount. Cite a BoM climate statement for spring 2015. |
| R2-8 | clarity | minor | ```python df.head() ``` | The 23-column wrapped dump is still there. Only a transposed copy was added later, so readers see the same rows twice. | Delete the first df.head() cell and keep df.head(3).T. |
| R2-9 | clarity | minor | "why SEMMA's ranking measures are used" | Medium readers won't know what 'ranking measures' are. | Name them (ROC/AUC, Gini, KS, lift) with a short gloss, for example: 'how well the model ranks rainy days above dry ones'. |

## Top revisions

1. Add a 'known by' observation-window column to the roles table, following the BoM notes. Handle the wind gust and sunshine (to midnight) and MaxTemp (from 9 am) as post-decision inputs, and list the exact 9 am-only input set.
2. Present persistence as an ROC point (false-alarm 15.2%, hit 46.2%, AUC about 0.655) and report it on validation and test as well as training.
3. Profile the rows without a target by partition and station, and check whether a missing next-day reading is linked to rain or to multi-day totals. Reword 'doesn't favour any period'.
4. Count the Cloud = 9 values in the notebook, state the Modify treatment, and compute the 1% missing-RainToday share.
5. Hash the data on both load paths, and remove the duplicate wide df.head() dump.
