## 2. Selection (create the target dataset)

Fayyad step 2: choose the data and the attributes the discovery will use.

### 2.1 Acquire data

**Expected output:** the target dataset and its provenance.

```python
DATA_PATH = Path("data") / "spotify_tracks.csv"
source = DATA_PATH if DATA_PATH.exists() else f"{REPO_RAW}/kdd/data/spotify_tracks.csv"
df = pd.read_csv(source, index_col=0)
print(f"Loaded {source}")
print(f"Rows: {len(df):,}  Columns: {df.shape[1]}")
assert set(df["track_genre"].unique()) == set(family_of), "every genre has a human family"
per_genre = df["track_genre"].value_counts()
print(f"Genres: {per_genre.size}; rows per genre: {per_genre.min()}-{per_genre.max()}")
print(f"Unique track IDs: {df['track_id'].nunique():,}")
df.head(3)
```

Output:
```text
Loaded data/spotify_tracks.csv
Rows: 114,000  Columns: 20
Genres: 114; rows per genre: 1000-1000
Unique track IDs: 89,741
```

Output:
```text
                 track_id                 artists        album_name  \
0  5SuOikwiRyPMVoIQDJUgSV             Gen Hoshino            Comedy   
1  4qPNDBW1i3p13qLCt0Ki3A            Ben Woodward  Ghost (Acoustic)   
2  1iJBSr7s7jYXzM8EGcbK5b  Ingrid Michaelson;ZAYN    To Begin Again   

         track_name  popularity  duration_ms  explicit  danceability  energy  \
0            Comedy          73       230666     False         0.676   0.461   
1  Ghost - Acoustic          55       149610     False         0.420   0.166   
2    To Begin Again          57       210826     False         0.438   0.359   

   key  loudness  mode  speechiness  acousticness  instrumentalness  liveness  \
0    1    -6.746     0       0.1430        0.0322          0.000001     0.358   
1    1   -17.235     1       0.0763        0.9240          0.000006     0.101   
2    0    -9.734     1       0.0557        0.2100          0.000000     0.117   

   valence   tempo  time_signature track_genre  
0    0.715  87.917               4    acoustic  
1    0.267  77.489               4    acoustic  
2    0.120  76.332               4    acoustic
```

**Target dataset and provenance.** The Kaggle "Spotify Tracks Dataset" (maharshipandya, 2022) was collected with the Spotify Web API: up to 1,000 tracks for each of 114 genre labels, with the audio features and popularity at collection time. The dataset card says 125 genres, but the file has 114 (see `data/README.md`). There are 114,000 rows, but only 89,741 distinct track IDs, because a track can appear under several genres.

### 2.2 Selection decisions

**Expected output:** the unit of analysis, the attributes used, and the selection bias inherited from the collector.

```python
AUDIO = ["danceability", "energy", "loudness", "speechiness", "acousticness", "instrumentalness", "liveness", "valence", "tempo"]
genres_per_id = df.groupby("track_id")["track_genre"].nunique()
print(f"Track IDs listed under 2+ genres: {(genres_per_id > 1).sum():,} ({(genres_per_id > 1).mean():.1%}); max {genres_per_id.max()} genres")
# Which genres share the most tracks? (A first hint of how the collector's genre labels overlap.)
multi = df[df["track_id"].isin(genres_per_id[genres_per_id > 1].index)]
pairs = multi.merge(multi, on="track_id").query("track_genre_x < track_genre_y")
pairs.groupby(["track_genre_x", "track_genre_y"]).size().sort_values(ascending=False).head(10).rename("shared tracks").to_frame()
```

Output:
```text
Track IDs listed under 2+ genres: 16,299 (18.2%); max 9 genres
```

Output:
```text
                                 shared tracks
track_genre_x     track_genre_y               
singer-songwriter songwriter              1000
reggae            reggaeton                804
latino            reggaeton                745
dub               dubstep                  728
punk              punk-rock                629
edm               house                    629
latino            reggae                   623
latin             latino                   605
alt-rock          alternative              594
indie             indie-pop                580
```

**Selection decisions.**

- **Unit of analysis: depends on the question.**
  - For genre profiles and the genre map (G1, G2), the unit is a **genre's set of tracks**: the 1,000 rows listed under it, even if a track also appears under another genre.
  - For rules and popularity (G3, G4), the unit is the **track**: one row per track ID (3.3), so a song listed under three genres doesn't count three times.
- **Attributes used:** the nine audio features and duration (in minutes) for profiles and the map. Mode (major/minor), explicit lyrics and popularity are used for rules and subgroups.
- **Attributes not used:**
  - `key` (12 pitch classes): it has no order, and musically it says little about genre.
  - `time_signature`: unreliable, see 3.2.
  - The names: they are text, used only to find duplicates.

**Selection bias inherited from the collector:**

- **Equal sizes.** Every genre has exactly 1,000 tracks, whatever its real size, so this is a sample *per label*, not a sample of all music.
- **Spotify's search decides membership.** Its search for a genre label decides which tracks are included, probably favouring popular ones.
- **Labels overlap heavily.** 18.2% of track IDs sit under two or more genres. All 1,000 "songwriter" tracks are also "singer-songwriter", and reggae and reggaeton share 804. Near-identical labels will look alike in the data for that reason alone.
- **Single snapshot.** Popularity is from one moment in 2022.
