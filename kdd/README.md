# Project 3: KDD, Patterns in Spotify Tracks

**Methodology:** KDD (Knowledge Discovery in Databases), following Fayyad, Piatetsky-Shapiro and Smyth (1996)
**Dataset:** [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset), collected from the Spotify Web API. 114,000 rows covering 114 genres with 1,000 tracks each. Each track has a popularity score and Spotify's audio features: danceability, energy, acousticness, valence, tempo and so on. See [`data/`](data/).
**Knowledge goals:**
1. What audio characteristics define each genre, and which genres turn out to be the same "sound" under different names?
2. How does a genre map built from the data compare with the usual human grouping of music?
3. Which combinations of audio characteristics go together (association rules), and which ones mark unusually popular or unpopular tracks?

**Notebook:** [`kdd_spotify_tracks.ipynb`](kdd_spotify_tracks.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/kdd/kdd_spotify_tracks.ipynb)

The results come from a local run with Python 3.11 and the package versions in [`requirements.txt`](../requirements.txt). On Colab's own servers, newer versions give slightly different numbers.

## Results

- **What separates genres:** acoustic vs electric sound, energy and loudness, vocal vs instrumental, and danceability. Tempo and liveness separate them little.
- **The genre map:** 11 clusters that agree only loosely with a human grouping (NMI 0.40, against 0.19 for shuffled labels). They are moderately stable: small clusters such as techno & house are firm, while the big "loud & electric" cluster holds together in only about half of the resamples.
- **What goes together:** about 90% of tracks that are hard to dance to *and* instrumental or slow are low in valence (musical positivity), and so are 63% of instrumental tracks. Both replicate on held-out artists.
- **Popularity within a genre:** sound barely raises it (no audio-only group above a 10% lift on held-out artists). Long tracks and energetic instrumentals are less often in their genre's top quarter, and live recordings much less often (a post-hoc check).
- **Explorer app:** `streamlit run kdd/app/explorer.py` ([`app/`](app/)) browses the map, the rules and the popularity groups.

## Phase checklist

The KDD process is iterative, and any step can loop back to an earlier one; the notebook records each loop-back. The numbers are notebook sections.

| # | Fayyad step | KDD stage | Work done | Where |
|---|---|---|---|---|
| 1 | Understand the domain, prior knowledge and goals | (Prerequisite) | What the audio features measure and their limits; a human family map written before mining; four goals with what would count as new | 1.1–1.2 ✅ |
| 2 | Create a target dataset | **Selection** | Unit of analysis (genre's tracks; songs); attributes; the collector's selection bias and its consequences | 2.1–2.2 ✅ |
| 3 | Data cleaning and preprocessing | **Preprocessing** | Duplicates and multi-genre tracks; invalid values; popularity zeros; a song-level table; within-genre popularity ranks | 3.1–3.3 ✅ |
| 4 | Data reduction and projection | **Transformation** | Capping and scaling; genre profiles; PCA map; yes/no items for rule mining | 4.1–4.4 ✅ |
| 5–6 | Match goals to methods; choose algorithms and hypotheses | Data Mining | Ward clustering, Apriori rules, subgroup discovery; hypotheses H1–H3 | 5.1–5.2 ✅ |
| 7 | Data mining | **Data Mining** | Clusters, rules and popularity subgroups | 5.3 ✅ |
| 8 | Interpret the mined patterns | **Interpretation/Evaluation** | Stability (bootstrap), agreement with the human map, held-out artists, family coherence, hypotheses, loop-backs | 6.1–6.2 ✅ |
| 9 | Act on the discovered knowledge | (Using the knowledge) | Knowledge explorer app; summary of the knowledge, conflicts with prior beliefs, limits | 7.1–7.2 ✅ |

## Data issues and how they were handled

- **Multi-genre tracks:** there are 89,741 unique track IDs, and 16,299 tracks appear under more than one genre. 450 rows are exact duplicates. *Handled:* exact duplicates removed; songs carry all their genres (3.1, 3.3).
- **The dataset card is inaccurate:** it says 125 genres, but the file has 114. It says `time_signature` ranges from 3 to 7, but the file also has 0 and 1.
- **Invalid values:** 157 tracks have `tempo` = 0, and the minimum `duration_ms` is 0. *Handled:* tempo 0 set to missing, tracks under 30 s removed, time signature left out (3.2).
- **Popularity:** 13.9% of rows have popularity 0, often an unplayed duplicate copy of a played song, and popularity is a 2022 snapshot. *Handled:* one row per song (its most popular version) and within-genre ranks (3.3).
- One row is missing `artists`, `album_name` and `track_name`.

## Critique log

Every phase is reviewed by an isolated LLM critic over several rounds, as described in [`../critic/`](../critic/). Each round's prompt, raw output, changes and verification are in [`critiques/`](critiques/). The table below is generated by `critic/run_critique.py`.

<!-- critique-status:start -->
| Phase | Round 1 | Round 2 | Round 3 | Status | Blind judge prefers |
|---|---|---|---|---|---|
| [1. Domain Understanding and Goals](critiques/1_domain_understanding/) | 7/7/6/7/8 | 9/7/6/8/7 | 9/8/8/9/8 | passed (round 3) | final version (r3_input.md) |
| [2. Selection](critiques/2_selection/) | 9/8/7/7/7 | 9/7/7/7/7 | 9/8/7/7/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [3. Preprocessing](critiques/3_preprocessing/) | 7/6/6/8/7 | 8/6/7/8/8 | 9/8/8/9/8 | passed (round 3) | final version (r3_input.md) |
| [4. Transformation](critiques/4_transformation/) | 8/6/6/6/7 | 9/7/7/7/8 | 9/8/7/8/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [5. Data Mining](critiques/5_data_mining/) | 8/6/6/6/6 | 8/7/7/6/6 | 8/7/6/7/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [6. Interpretation / Evaluation](critiques/6_interpretation_evaluation/) | 8/6/5/7/7 | 8/7/7/7/7 | 8/6/7/8/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [7. Using the Discovered Knowledge](critiques/7_using_knowledge/) | 8/6/5/6/7 | 8/6/6/8/6 | 9/7/7/8/6 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [Whole notebook](critiques/0_notebook/) | 9/7/7/8/6 | 9/7/7/8/7 | 9/8/7/8/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |

Scores are methodology coverage / technical soundness / evidence & reasoning / goal alignment & insight / clarity & accessibility, each out of 10 (rubric: [`critic/rubric_scales.md`](../critic/rubric_scales.md)). A phase passes when all five are ≥ 8, there are no blocking issues, the verifier finds no false "fixed" claims, and at least 2 rounds were run (maximum 3).
<!-- critique-status:end -->

## Links

- Medium article: [What 114,000 Spotify tracks say about genres](https://medium.com/@arda_58979/kdd-what-114-000-spotify-tracks-say-about-genres-9d633caf59c9)
- YouTube walkthrough: [Link to be added]
