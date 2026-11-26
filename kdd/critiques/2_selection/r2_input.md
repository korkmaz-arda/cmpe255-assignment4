## 2. Selection (create the target dataset)

Fayyad step 2: choose the data and the attributes the discovery will use.

### 2.1 Acquire data

**Expected output:** the target dataset and its provenance.

```python
import hashlib
DATA_PATH = Path("data") / "spotify_tracks.csv"
source = DATA_PATH if DATA_PATH.exists() else f"{REPO_RAW}/kdd/data/spotify_tracks.csv"
df = pd.read_csv(source, index_col=0)
if DATA_PATH.exists():
    assert hashlib.md5(DATA_PATH.read_bytes()).hexdigest() == "e50a70711e823b75c8ebe231468f5faf", "not the documented file"
print(f"Loaded {source}: {len(df):,} rows x {df.shape[1]} columns (MD5 checked)")
assert set(df["track_genre"].unique()) == set(family_of)
per_genre = df["track_genre"].value_counts()
print(f"Genres: {per_genre.size}; rows per genre: {per_genre.min()}-{per_genre.max()}; unique track IDs: {df['track_id'].nunique():,}")
pd.set_option("display.max_colwidth", 120); pd.set_option("display.width", 250)
df.head(3).T
```

Output:
```text
Loaded data/spotify_tracks.csv: 114,000 rows x 20 columns (MD5 checked)
Genres: 114; rows per genre: 1000-1000; unique track IDs: 89,741
```

Output:
```text
                                       0                       1                       2
track_id          5SuOikwiRyPMVoIQDJUgSV  4qPNDBW1i3p13qLCt0Ki3A  1iJBSr7s7jYXzM8EGcbK5b
artists                      Gen Hoshino            Ben Woodward  Ingrid Michaelson;ZAYN
album_name                        Comedy        Ghost (Acoustic)          To Begin Again
track_name                        Comedy        Ghost - Acoustic          To Begin Again
popularity                            73                      55                      57
duration_ms                       230666                  149610                  210826
explicit                           False                   False                   False
danceability                       0.676                    0.42                   0.438
energy                             0.461                   0.166                   0.359
key                                    1                       1                       0
loudness                          -6.746                 -17.235                  -9.734
mode                                   0                       1                       1
speechiness                        0.143                  0.0763                  0.0557
acousticness                      0.0322                   0.924                    0.21
instrumentalness                0.000001                0.000006                     0.0
liveness                           0.358                   0.101                   0.117
valence                            0.715                   0.267                    0.12
tempo                             87.917                  77.489                  76.332
time_signature                         4                       4                       4
track_genre                     acoustic                acoustic                acoustic
```

**Target dataset and provenance.** The Kaggle "Spotify Tracks Dataset" (maharshipandya, 2022) was collected with the Spotify Web API: about 1,000 tracks for each of 114 genre labels, with the audio features and popularity at collection time. The dataset card says 125 genres, but the file has 114 (`data/README.md`). The file's MD5 fingerprint is checked on load. There are 114,000 rows, but only 89,741 distinct track IDs, because a track can appear under several genres.

### 2.2 Selection decisions

**Expected output:** the unit of analysis, the attributes used, and the selection bias inherited from the collector.

```python
AUDIO = ["danceability", "energy", "loudness", "speechiness", "acousticness", "instrumentalness", "liveness", "valence", "tempo"]
genres_per_id = df.groupby("track_id")["track_genre"].nunique()
print(f"Track IDs listed under 2+ genres: {(genres_per_id > 1).sum():,} ({(genres_per_id > 1).mean():.1%}); max {genres_per_id.max()} genres")
multi = df[df["track_id"].isin(genres_per_id[genres_per_id > 1].index)]
pairs = multi.merge(multi, on="track_id").query("track_genre_x < track_genre_y")
display(pairs.groupby(["track_genre_x", "track_genre_y"]).size().sort_values(ascending=False).head(6).rename("shared tracks").to_frame())

pop = df.groupby("track_genre")["popularity"].agg(median="median", zero_share=lambda s: (s == 0).mean())
print(f"Median popularity per genre: {pop['median'].min():.0f} to {pop['median'].max():.0f} (all rows: {df['popularity'].median():.0f}); "
      f"share at 0 per genre: {pop['zero_share'].min():.0%} to {pop['zero_share'].max():.0%}")
from scipy.stats import chi2_contingency
def cramers_v(a, b):
    ct = pd.crosstab(a, b); return np.sqrt(chi2_contingency(ct)[0] / (ct.values.sum() * (min(ct.shape) - 1)))
print(f"Association with genre (Cramér's V, 0 = none, 1 = perfect): key {cramers_v(df['track_genre'], df['key']):.2f}, "
      f"mode {cramers_v(df['track_genre'], df['mode']):.2f}; time signature 0 or 1 (invalid): {(df['time_signature'] <= 1).mean():.1%} of rows")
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
```

Output:
```text
Median popularity per genre: 0 to 66 (all rows: 35); share at 0 per genre: 0% to 68%
Association with genre (Cramér's V, 0 = none, 1 = perfect): key 0.09, mode 0.25; time signature 0 or 1 (invalid): 1.0% of rows
```

**Selection decisions.** The four goals are restated in one line each: G1 what defines a genre, G2 the genre map, G3 what goes together, G4 what marks popular songs.

- **Unit of analysis.** For G1 and G2 it is a **genre's set of tracks**: the 1,000 rows listed under it. For G3 and G4 it is the **song**: one row per song (3.3), so a song released three times, or listed under three genres, counts once.
- **Attributes used.** The nine audio features and duration (table in 1.1) for profiles and the map. Mode, explicit lyrics and popularity are used for rules and subgroups.
- **Attributes left out:**
  - **Key:** its association with genre is negligible (Cramér's V 0.09, where 0 = none and 1 = perfect). Mode (major/minor) is stronger (0.25) and is used.
  - **Time signature:** 1.0% of rows have the invalid values 0 or 1, and the estimate is unreliable for beatless music (3.2).
  - **Names:** text, used only to find duplicates.

**Selection bias inherited from the collector, and its consequences:**

- **Equal sizes per label.** Every genre has 1,000 tracks, however big it really is, so niche genres are over-represented. *Consequence:* rule support and popularity baselines describe this genre-balanced mix. For G4, popularity is therefore compared **within each genre** (3.3).
- **Search decides membership, and popularity varies hugely by genre.** The median popularity per genre runs from 0 to 66, and the share of zero-popularity tracks from 0% to 68%. Popularity differences *between* genres therefore mostly reflect the collection, not listeners.
- **Labels overlap heavily.** 18.2% of track IDs sit under two or more genres. All 1,000 "songwriter" tracks are also "singer-songwriter", and reggae and reggaeton share 804. *Consequence:* such pairs will sit together on the map by construction. That is flagged when interpreting the map (6.2), not counted as a discovery.
- **Single snapshot.** Popularity is from one moment in 2022.
- **Model estimates.** The features are Spotify's model estimates (1.1).
