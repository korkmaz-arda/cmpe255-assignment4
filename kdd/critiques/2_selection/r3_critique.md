# Critique: KDD · 2. Selection, round 3

Critic: `claude-opus-5-5` · 2026-11-26 09:27 UTC · cost $0.19 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **7**/10 | **7**/10 | **8**/10 | **0** |

> This is a solid, well-evidenced Selection section, and the round 2 fixes are real. The MD5 now checks whichever copy is loaded, Cramér's V is bias-corrected, the time-signature drop is argued with evidence, and every bias has a consequence line. The main weakness is the zero-heavy rule for G4. It cites post-deduplication figures from 3.3 that sit unexplained next to a pre-deduplication table (66% and 68% in the table, 'largest is Iranian, 65%' in the text). It also drops zero-popularity songs without saying that this narrows the 'unusually unpopular' half of G4. Smaller gaps: the 'lowest median' genres are an arbitrary pick among ties, the range table has no takeaway, and the popularity definition has no source.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| SE1 | Done | 2.1 gives the target dataset with provenance (Kaggle and the Spotify Web API, an MD5 check, the 114 vs 125 genre discrepancy). 2.2 gives the unit of analysis per goal, with a rule for 'same song' and for ranking songs that carry several genres. It lists the attributes used and the attributes left out with reasons. Six collector biases each have a consequence line. |

## Score justifications

- **Methodology coverage (9):** Every SE1 output is present and developed. The model-estimate bias now has its consequence. The only thin spot is that the observed-range table in 2.1 is handed off to 1.1 without its own reading.
- **Technical soundness (8):** Loading, hashing, the bias-corrected Cramér's V, the overlap counts and the time-signature figures are correct and match the outputs. Minor slips: the 'lowest median' genres are picked arbitrarily from tied zeros, and the text doesn't say whether duplicate rows within a genre are dropped for the G1/G2 profiles.
- **Evidence & reasoning (7):** Most decisions now rest on shown outputs. However, the zero-heavy bullet's figures (median 3%, 2 genres above half, Iranian 65%, at least 304 per genre, 37% duplicate zeros) all come from 3.3. They aren't reconciled with the 2.2 table, which shows jazz at 68% and Iranian at 66%. The popularity definition has no source. The text says 0 means 'almost no recent plays', but its own 37% duplicate-zero finding shows many zeros are catalogue copies of a played song.
- **Goal alignment & insight (7):** Each bias is tied to a goal and has a clear 'so what'. But G4 asks about unusually popular and unusually unpopular tracks, and excluding every song that scores 0 removes most of the plainly unpopular tracks. The section doesn't say this changes the meaning of 'unpopular' to 'least played among played songs'.
- **Clarity & accessibility (8):** The goal recap now comes first, the bullets are clear, popularity is defined, and the code is readable. The 2.1 range table has no takeaway. The extremes table lists romance and iranian twice, which is confusing.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | evidence | major | "After keeping each song's best version (3.3), the median genre has 3% zeros, and only 2 genres have more than half (the largest is Iranian, 65%)" vs table rows "iranian 0.66 ... jazz 0.68" | The figures behind the G4 rule are neither computed nor shown in 2.2. They also seem to contradict the table directly above: three genres exceed 60% zeros there, and the text says only two exceed half. The reader can't tell that the table is before deduplication and the text after. The '37% of zero rows' and 'at least 304 per genre' figures are also asserted from 3.3. | Add a short post-deduplication zero-share summary to 2.2 (median, number of genres above 50%, minimum count of played songs per genre) next to the existing table. Otherwise, label the table 'before deduplication' and add one sentence explaining why jazz drops from 68% to below 50% after deduplication. |
| R3-2 | alignment | major | "Consequence: G4 ranks only songs with popularity above 0, so every genre's top quarter is defined among played songs" | The brief asks what marks unusually popular and unusually unpopular tracks. Dropping zeros keeps the 'popular' half meaningful, but 'unpopular' becomes 'bottom quarter of played songs', and the most unpopular tracks are removed. This change of scope isn't stated. | State the narrowed definition explicitly. Better still, handle zeros as their own outcome, for example a separate 'never played' versus 'played' comparison. If they are excluded instead, say that G4's unpopular findings exclude never-played songs. |
| R3-3 | soundness | minor | "by_median.head(3).assign(group=\"lowest median\")" and "The median is 0 for soul, Iranian and romance" | Several genres are tied at a median of 0, so head(3) picks an arbitrary three, and the text implies these are the only ones. Romance and iranian then appear again under 'most zeros'. | Report how many genres have a median of 0 and order the ties by zero share. Alternatively, drop the 'lowest median' group and keep 'most zeros' and 'highest median'. |
| R3-4 | evidence | minor | "Popularity is Spotify's 0–100 score, mostly total plays weighted towards recent ones; 0 means almost no recent plays." | The definition has no source. The meaning given for 0 conflicts with the section's own finding that 37% of zero rows are copies of a song that has a played version. | Cite the Spotify Web API track-object documentation. Reword to say that 0 means no recent plays or a duplicate catalogue copy whose plays are credited to another version. |
| R3-5 | clarity | minor | "The table gives the observed range of each numeric column, which 1.1 sets against the documented ones." | The range table has no takeaway in this section. Values such as tempo 0, duration_ms 0 and loudness above 0 dB go unflagged here. | Add one line: 'Tempo 0, duration 0 and time signature 0–1 are invalid and are handled in 3.2; everything else is within the documented ranges.' |
| R3-6 | soundness | minor | "For G1 and G2 it is a genre's set of tracks: the 1,000 rows listed under it." vs "tg = df.drop_duplicates([\"track_id\", \"track_genre\"])" | The code shows that some track IDs repeat within the same genre, yet the G1/G2 unit counts all 1,000 rows. This gives those duplicated tracks extra weight in the genre profiles. | State that G1/G2 use one row per track and genre, the same tg used for Cramér's V, and give the resulting count of rows per genre. |
| R3-7 | evidence | minor | "Time signature: 89% of rows are 4/4, so the column barely varies." | Low variance overall isn't the same as low association with genre. The remaining 11% (e.g. 3/4 in folk or classical) could still mark genres. Key was judged by its association with genre, but time signature isn't. | Add a bias-corrected Cramér's V for time signature versus genre (invalid values set to missing) to the summary table, for consistency with key and mode. |

## Top revisions

1. Show the post-deduplication zero-share figures in 2.2, or label the existing table as before deduplication and reconcile jazz 68% and Iranian 66% with 'only 2 genres above half, Iranian 65%'.
2. State that excluding zero-popularity songs narrows 'unusually unpopular' in G4, or model 'never played' versus 'played' as its own outcome.
3. Report how many genres are tied at a median of 0 instead of an arbitrary three, and remove the duplicate rows from the extremes table.
4. Cite Spotify's popularity definition and say that 0 can also mean a duplicate catalogue copy.
5. Add a one-line takeaway to the 2.1 range table flagging tempo 0 and duration 0, and say whether G1/G2 deduplicate rows within a genre.
