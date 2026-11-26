# Critique: KDD · 3. Preprocessing, round 2

Critic: `claude-opus-5-5` · 2026-11-26 06:52 UTC · cost $0.17 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **6**/10 | **7**/10 | **8**/10 | **8**/10 | **0** |

> This revision is a real improvement. Songs are now deduplicated at song level with an explicit rule, multi-genre families no longer depend on row order, and the outlier and loudness claims are backed by printed output. Three problems remain:
- The 3.1 code uses `genres_per_id` without defining it, so the section won't rerun on its own.
- The within-genre 'popular' definition ranks each multi-genre song in an arbitrary genre, and no code applies or prints the top-quarter cut.
- The changes table says the popularity>0 step was added to the row-count log, but the log has no such row.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| PR1 | Done | 3.1 covers exact duplicates (450), multi-genre rows (40,108) and same-song IDs (4,747 songs, 21,610 rows). 3.2 has a table of missing and invalid values, each with a decision and a reason. 3.3 covers popularity zeros and the song-level table (81,192). A row-count log runs through all three. It is thinner in two places: the popularity>0 filter (76,459) is missing from the log, and the number of distinct multi-genre track IDs is not shown. |

## Score justifications

- **Methodology coverage (8):** Every PR1 element is present and developed. Two parts are thinner than they should be: the popularity>0 subset is not in the row-count log, and the multi-genre count is given in rows, not distinct track IDs.
- **Technical soundness (6):** The song-level dedup and the 'mixed' family rule are correct and fix round 1. But `genres_per_id` is undefined in this section, so it won't rerun. pop_rank ranks each multi-genre song only within the track_genre of an arbitrarily chosen row. The top-quarter cut is never applied. Popularity ties are broken by a non-stable sort.
- **Evidence & reasoning (7):** Most claims now have printed output. A few still rest on assertion: 'a handful of repeats' (21,610 rows is about 19% of the data), 'mostly in beatless genres', the '20-60 hump', and 'a 0 may mean an old or niche song'.
- **Goal alignment & insight (8):** Each decision is tied to G3/G4 and the genre profiles. Defining popularity within each genre, and treating 'idle copies' as different from truly unplayed songs, are useful, non-obvious points. The 'unusually unpopular' side of G4 is still not defined.
- **Clarity & accessibility (8):** Well ordered, with 'Expected output' lines, a decision table and short bullets. Minor points: 'idle copies' is informal, the figure's takeaway sits only in its title, and the song-level code line that builds 'family' is dense.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | soundness | major | print(f"Rows whose track ID appears under 2+ genres: {d['track_id'].isin(genres_per_id[genres_per_id > 1].index).sum():,}") | `genres_per_id` is never defined in this section. The cell depends on hidden state from elsewhere and fails if the section is run on its own. | Add `genres_per_id = d.groupby('track_id')['track_genre'].nunique()` before the print. Also print `(genres_per_id > 1).sum()` to give the number of distinct track IDs (the part of R1-3 still missing). |
| R2-2 | soundness | major | live["pop_rank"] = live.groupby("track_genre")["popularity"].rank(pct=True) | Each of the 13,407 multi-genre songs is ranked only in the `track_genre` of whichever row survived `drop_duplicates`. Because the same track ID sits under several genres, that genre is arbitrary, and this brings back the row-order problem from R1-2 for G4. | Use an explicit rule. Options: rank the song in every genre it belongs to and take the mean or max percentile; or rank it in the genre whose median profile is closest; or rank within family. Report how many songs the rule affects. |
| R2-3 | soundness | major | "Popular" is defined within the song's own genre: in the top quarter of popularity among the songs of that genre | No code applies the cut. Only pop_rank is computed. The number of 'popular' songs is unknown, and 'unusually unpopular' (also part of G4) is not defined at all. | Add `live['popular'] = live.pop_rank >= 0.75` and `live['unpopular'] = live.pop_rank <= 0.25`, then print their counts. If this belongs in phase 4, say so explicitly. |
| R2-4 | coverage | major | log.append(("song-level table: one row per song (most popular version)", len(tracks))) | The changes table says the popularity>0 step was added to the log, but the log ends at 81,192. The 76,459 subset used for the popularity analysis is missing from the row-count record. | Add `log.append(('popularity analysis: songs with popularity > 0', len(live)))` and show the final log after it. |
| R2-5 | soundness | minor | tracks = clean.sort_values("popularity", ascending=False).drop_duplicates("song") | The default sort is not stable. When versions tie on popularity, which one is kept (and so its audio features and genre) can change between runs. | Use `sort_values(['popularity','track_id'], ascending=[False, True], kind='stable')`. |
| R2-6 | evidence | minor | Profiles use **medians**, which a handful of repeats can't move much. | 21,610 rows (about 19%) is not 'a handful'. The number of repeats within each genre is not shown. | Print the number of same-song repeats within genres (rows minus unique songs per genre) and its maximum share in any one genre. |
| R2-7 | evidence | minor | \| Time signature 0 or 1 \| 1,130 \| Column excluded from all analyses \| Invalid values, mostly in beatless genres \| | 'Mostly in beatless genres' is not supported by any output. Dropping the whole column because about 1% of its values are invalid is not weighed against setting those values to missing. | Print the top genres among time_signature ≤1 rows, and give one sentence on why the column is dropped rather than set to NaN. |
| R2-8 | evidence | minor | Popularity is a recent-play snapshot, so a 0 may mean an old or niche song rather than a rejected one | 'Old or niche' is a hypothesis that is never checked. Excluding these 4,733 songs also removes the clearest candidates for 'unusually unpopular'. | Present it as an untested assumption and state the cost for G4: the bottom-ranked group excludes songs nobody plays. |
| R2-9 | evidence | minor | ax.set(title="Popularity: a spike at 0, then a broad hump around 20-60" | The '20-60' range is asserted without numbers, and the figure does not appear in the extracted output. | Print the quartiles of non-zero popularity and add a one-line takeaway under the figure. |
| R2-10 | clarity | minor | **Many zeros are idle copies.** | 'Idle copies' is new informal jargon, although the bullet goes on to explain it. | Use 'unplayed duplicate copies' or simply keep the explanation that follows. |

## Top revisions

1. Define `genres_per_id` in 3.1 and print the number of distinct multi-genre track IDs.
2. Replace the arbitrary `track_genre` in pop_rank with an explicit rule for multi-genre songs, and report how many songs it affects.
3. Apply and print the top-quarter and bottom-quarter popularity cuts, or state explicitly that they are made in phase 4.
4. Add the popularity>0 subset (76,459) to the row-count log so it matches the changes table.
5. Make the version choice deterministic (stable sort with a track_id tie-break), and quantify within-genre repeats to support the 'medians' argument.
