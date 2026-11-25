# Project 3: KDD, Patterns in Spotify Tracks

**Methodology:** KDD (Knowledge Discovery in Databases), following Fayyad, Piatetsky-Shapiro and Smyth (1996)
**Dataset:** [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset), collected from the Spotify Web API. 114,000 rows covering 114 genres with 1,000 tracks each. Each track has a popularity score and Spotify's audio features: danceability, energy, acousticness, valence, tempo and so on. See [`data/`](data/).
**Knowledge goals:**
1. What audio characteristics define each genre, and which genres turn out to be the same "sound" under different names?
2. How does a genre map built from the data compare with the usual human grouping of music?
3. Which combinations of audio characteristics go together (association rules), and which ones mark unusually popular or unpopular tracks?

**Notebook:** [`kdd_spotify_tracks.ipynb`](kdd_spotify_tracks.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/kdd/kdd_spotify_tracks.ipynb)

## Phase checklist

The KDD process is iterative, and any step can loop back to an earlier one. The five core stages, Selection → Preprocessing → Transformation → Data Mining → Interpretation/Evaluation, sit inside Fayyad's nine steps.

| # | Fayyad step | KDD stage | Planned work | Status |
|---|---|---|---|---|
| 1 | Understand the application domain, prior knowledge and goals | (Prerequisite) | What the audio features measure and their limits (Spotify's own algorithms); how genres are usually grouped; what would count as new knowledge | ⬜ |
| 2 | Create a target dataset | **Selection** | Decide what one record is (a track, or a track-genre pair); choose attributes; document the collector's selection bias (exactly 1,000 tracks per genre, no collection date) | 🟡 data loads, write-up pending |
| 3 | Data cleaning and preprocessing | **Preprocessing** | Duplicate and multi-genre tracks; missing names; invalid values (`tempo` = 0, `duration_ms` = 0, `time_signature` 0/1); popularity-0 tracks | ⬜ |
| 4 | Data reduction and projection | **Transformation** | Scale the audio features; build per-genre profiles; reduce to 2-D (PCA, t-SNE/UMAP) for visual discovery; bin features for rule mining | ⬜ |
| 5 | Match the goals to a data mining method | Data Mining | Goals 1–2 → clustering and hierarchical clustering; goal 3 → association rules and subgroup discovery | ⬜ |
| 6 | Choose algorithms and hypotheses | Data Mining | k-means / Gaussian mixtures, agglomerative clustering of genre profiles, Apriori/FP-Growth, subgroup discovery for popularity | ⬜ |
| 7 | Data mining | **Data Mining** | Run the methods; tune cluster counts and rule thresholds | ⬜ |
| 8 | Interpret the mined patterns | **Interpretation/Evaluation** | Cluster validity (silhouette, stability); cluster and rule profiles in plain language; compare with known genre families; separate new findings from the obvious | ⬜ |
| 9 | Act on the discovered knowledge | (Using the knowledge) | Interactive explorer of the genre map and rules; documented findings. Spotify restricted its audio-features API for new apps in Nov 2024, so new tracks cannot be scored automatically. | ⬜ |

Legend: ⬜ not started · 🟡 in progress · ✅ done

## Known data issues to address

- **Multi-genre tracks:** there are 89,741 unique track IDs, and 16,299 tracks appear under more than one genre. 450 rows are exact duplicates.
- **The dataset card is inaccurate:** it says 125 genres, but the file has 114. It says `time_signature` ranges from 3 to 7, but the file also has 0 and 1.
- **Invalid values:** 157 tracks have `tempo` = 0, and the minimum `duration_ms` is 0.
- **Popularity:** 14.1% of rows have popularity 0, and popularity is a snapshot from an unknown date.
- One row is missing `artists`, `album_name` and `track_name`.

## Critique log

Critique rounds for each step are saved in [`critiques/`](critiques/). The process is described in [`../critic/`](../critic/).

| Stage | Round 1 | Round 2 | Round 3 | Final |
|---|---|---|---|---|
| Domain understanding | | | | |
| Selection | | | | |
| Preprocessing | | | | |
| Transformation | | | | |
| Data Mining | | | | |
| Interpretation/Evaluation | | | | |
| Using the knowledge | | | | |

## Links

- Medium article: [Link to be added]
- YouTube walkthrough: [Link to be added]
