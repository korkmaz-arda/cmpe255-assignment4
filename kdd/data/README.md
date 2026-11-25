# Data: Spotify Tracks Dataset

| | |
|---|---|
| File | `spotify_tracks.csv` (20.1 MB, MD5 `e50a70711e823b75c8ebe231468f5faf`). Renamed from the Kaggle file `dataset.csv`. |
| Kaggle | [maharshipandya/-spotify-tracks-dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) |
| Original source | Collected from the Spotify Web API by the dataset author. The license on the dataset card is BSD. |
| Shape | 114,000 rows × 20 columns, plus an unnamed index column |
| Coverage | 114 genres × 1,000 tracks each. No collection date is given. |

`dataset_card.md` is the dataset card that came with the download. It has the column descriptions for popularity and the audio features. Two points in the card don't match the data:

- The card says 125 genres. The file has **114**.
- The card says `time_signature` ranges from 3 to 7. The file also has the values 0 and 1.

Every genre has exactly 1,000 tracks, so the tracks were apparently collected genre by genre. The card does not describe the collection method. The same track can appear under several genres: there are 89,741 unique `track_id`s, and 16,299 of them appear under more than one genre.

The file is stored here unchanged. All cleaning happens in the notebook.
