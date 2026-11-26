# Critique: KDD · 2. Selection, round 1

Critic: `claude-opus-5-5` · 2026-11-26 06:31 UTC · cost $0.13 · prompt: [`r1_prompt.md`](r1_prompt.md) · raw output: [`r1_critique.json`](r1_critique.json) · reviewed: [`r1_input.md`](r1_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **8**/10 | **7**/10 | **7**/10 | **7**/10 | **0** |

> This is a strong Selection section. Provenance, the 125-vs-114 genre discrepancy, duplicate track IDs and genre-label overlap are all quantified from outputs, and the unit of analysis is chosen to fit each goal. The main gaps: it doesn't say the audio features are Spotify's own algorithmic estimates; it doesn't spell out what per-label sampling means for later rule and popularity findings; some exclusions and bias claims are asserted rather than checked; and feature names go unexplained for a lay audience.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| SE1 | Done | 2.1 covers the target dataset and provenance (Kaggle maharshipandya 2022, Spotify Web API, 114 vs 125 genres, 89,741 unique IDs). 2.2 sets a unit of analysis per goal (genre track set for G1/G2, deduplicated track for G3/G4), lists attributes used and excluded, and gives four inherited biases backed by the overlap table. |

## Score justifications

- **Methodology coverage (9):** All four SE1 outputs are present and developed. Deduplication details are deferred to 3.3, which is acceptable.
- **Technical soundness (8):** The loading, assertions, overlap computation and numbers are consistent and reproducible. Only small points are open: no checksum on the fallback download, and the dedup rule is not yet specified.
- **Evidence & reasoning (7):** Overlap bias is shown with data. But the claims that key says little about genre and that search favours popular tracks are not checked. The time_signature exclusion is justified only by a forward reference. The biggest gap is that the audio features are not identified as Spotify's model outputs.
- **Goal alignment & insight (7):** Units are tied to G1-G4, and the overlap finding is linked to the genre map. The consequences of equal-size, popularity-skewed sampling for rule support and for what 'unusually popular' means are left to the reader.
- **Clarity & accessibility (7):** The structure is clear, with expected outputs and plain bullets. But terms like speechiness, valence, instrumentalness, liveness and popularity are not defined, and G1-G4 are referenced without a reminder.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R1-1 | evidence | major | Selection bias inherited from the collector (four bullets) | The list leaves out the biggest provenance limit. The 'audio characteristics' are Spotify's own black-box model estimates (0-1 scores such as danceability and valence), not measured sound. The audio-features API was also deprecated in late 2024, so the data cannot be re-collected. Any 'what defines a genre' finding is really about Spotify's feature model. | Add a bullet saying the features are Spotify-computed estimates with undocumented methods and possible dependence on genre or catalogue, that the endpoint is deprecated, and that conclusions therefore apply to Spotify's representation of music. |
| R1-2 | evidence | major | "Its search for a genre label decides which tracks are included, probably favouring popular ones." | The popularity skew is a guess, but it is checkable now and it matters for G4. | Show the popularity distribution, e.g. a quick describe() or histogram with the share of zeros and the median per genre. Then state whether the evidence supports or weakens the claim. |
| R1-3 | evidence | minor | "`key` (12 pitch classes): it has no order, and musically it says little about genre." | Having no order is an argument about encoding, not about relevance; key could be one-hot encoded or used in rules. The claim that key says little about genre is not supported. | Run a quick check, e.g. key distribution by genre or a chi-square/Cramér's V test, or reword this as an explicit scope assumption. |
| R1-4 | evidence | minor | "`time_signature`: unreliable, see 3.2." | The exclusion decision is justified only by a later section. | Add one sentence of evidence here, e.g. the share of rows with value 0 or 1, or note that this is a provisional exclusion confirmed in 3.2. |
| R1-5 | alignment | major | "Every genre has exactly 1,000 tracks, whatever its real size, so this is a sample per label, not a sample of all music." | The bias is named, but its consequences for later goals are not spelled out. For G3/G4, rule support and confidence, and 'unusually popular', will reflect the per-label design (niche genres overrepresented), not music at large. | Add a 'so what' line: rule support and popularity baselines are relative to this genre-balanced sample. Say whether you will compare within genre or reweight. |
| R1-6 | alignment | minor | "Near-identical labels will look alike in the data for that reason alone." | The artifact is identified, but no plan follows. Songwriter and singer-songwriter will trivially merge on the genre map, which could be mistaken for a discovery. | State the planned handling: merge identical labels, compute profiles on non-shared tracks as a sensitivity check, or flag these pairs when interpreting the map. |
| R1-7 | clarity | major | AUDIO = ["danceability", "energy", ..., "valence", "tempo"] | Medium readers won't know what speechiness, instrumentalness, liveness, valence or the popularity score (0-100, recency-weighted) mean. | Add a short table with each attribute, a one-line meaning and its range/unit, next to the 'Attributes used' bullet. |
| R1-8 | clarity | minor | "For genre profiles and the genre map (G1, G2)... For rules and popularity (G3, G4)" | The G1-G4 labels are defined elsewhere, and the brief lists three goals, so the four-way split is unclear here. | Restate G1-G4 in one line each at the top of 2.2. |
| R1-9 | soundness | minor | source = DATA_PATH if DATA_PATH.exists() else f"{REPO_RAW}/kdd/data/spotify_tracks.csv" | Nothing checks that the local and remote copies are the same file. | Print or assert a checksum (e.g. MD5) of the loaded file. |

## Top revisions

1. State that the audio features are Spotify's algorithmic estimates (and the API is deprecated), and scope the conclusions to that representation.
2. Check the popularity-skew claim with a distribution of popularity, overall and per genre.
3. Explain what per-label equal sampling means for G3/G4 rule support and the 'unusually popular' baseline.
4. Add a plain-language glossary table for the audio features and popularity.
5. Say how near-identical labels (songwriter/singer-songwriter, etc.) will be handled so the genre map doesn't 'discover' collection artifacts.
