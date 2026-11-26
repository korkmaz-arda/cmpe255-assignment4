## 3. Preprocessing (cleaning)

Fayyad step 3: remove noise, handle missing and invalid values, and decide what to do with duplicates.

### 3.1 Duplicates and multi-genre tracks

**Expected output:** cleaning decisions and their effect on row counts.

```python
log = [("raw rows", len(df))]
d = df.drop_duplicates()
log.append(("exact duplicate rows removed", len(d)))
same_song = d.assign(key=d["track_name"].str.lower() + " | " + d["artists"].str.lower())
versions = same_song.groupby("key")["track_id"].nunique()
print(f"Songs (same name + artists) released under several track IDs: {(versions > 1).sum():,}; "
      f"rows involved: {same_song['key'].isin(versions[versions > 1].index).sum():,}")
pd.DataFrame(log, columns=["step", "rows"])
```

Output:
```text
Songs (same name + artists) released under several track IDs: 4,747; rows involved: 21,610
```

Output:
```text
                           step    rows
0                      raw rows  114000
1  exact duplicate rows removed  113550
```

**Duplicates.**

- **Exact duplicate rows:** 450 are removed.
- **Multi-genre tracks** are kept in each of their genres for the genre profiles, because that is how the collector defined each genre's sample (2.2).
- **Same song, several IDs.** 4,747 songs with the same name and artists appear under more than one track ID, in 21,610 rows: re-releases, compilations, singles versus albums. Spotify rates each ID's popularity separately. 3.3 deals with this for the popularity analysis.

### 3.2 Missing and invalid values

**Expected output:** treatment of missing names, tempo = 0, duration = 0 and time signature 0/1.

```python
checks = pd.Series({
    "missing artist / album / track name": d[["artists", "album_name", "track_name"]].isna().any(axis=1).sum(),
    "tempo = 0": (d["tempo"] == 0).sum(),
    "duration under 30 s": (d["duration_ms"] < 30_000).sum(),
    "time signature 0 or 1": (d["time_signature"] <= 1).sum(),
    "loudness above 0 dB": (d["loudness"] > 0).sum(),
}, name="rows")
display(checks.to_frame())
print("Genres of tempo-0 tracks:", d.loc[d["tempo"] == 0, "track_genre"].value_counts().head(4).to_dict())
print("Genres of time-signature 0/1 tracks:", d.loc[d["time_signature"] <= 1, "track_genre"].value_counts().head(5).to_dict())
```

Output:
```text
                                     rows
missing artist / album / track name     1
tempo = 0                             157
duration under 30 s                    17
time signature 0 or 1                1130
loudness above 0 dB                    90
```

Output:
```text
Genres of tempo-0 tracks: {'sleep': 138, 'guitar': 4, 'iranian': 4, 'ambient': 3}
Genres of time-signature 0/1 tracks: {'sleep': 195, 'comedy': 56, 'ambient': 42, 'classical': 37, 'grindcore': 36}
```

```python
clean = d.dropna(subset=["track_name"]).copy()
clean = clean[clean["duration_ms"] >= 30_000]
clean.loc[clean["tempo"] == 0, "tempo"] = np.nan          # no detectable beat, not a tempo of 0
clean["minutes"] = clean["duration_ms"] / 60_000
log += [("missing names removed", len(d.dropna(subset=["track_name"]))), ("tracks under 30 s removed", len(clean))]
pd.DataFrame(log, columns=["step", "rows"])
```

Output:
```text
                           step    rows
0                      raw rows  114000
1  exact duplicate rows removed  113550
2         missing names removed  113549
3     tracks under 30 s removed  113533
```

**Missing and invalid values.**

| Problem | Rows | Decision | Why |
|---|---|---|---|
| Missing artist, album and track name | 1 | Remove | Can't be checked for duplicates |
| Under 30 seconds | 17 | Remove | Snippets and intros, not tracks |
| Tempo = 0 | 157 | Set to missing | 138 are "sleep" tracks: no detectable beat, not a tempo of zero |
| Time signature 0 or 1 | 1,130 | Not used | Mostly sleep, comedy, ambient and classical, where a time signature means little |
| Loudness above 0 dB | 90 | Keep | Possible with modern mastering; the scaled value is not extreme |

That leaves 113,533 rows. Extreme but genuine values, such as an 87-minute track or speechiness of 0.96 for comedy, are kept. Genre profiles use **medians**, which a few outliers can't move.

### 3.3 Popularity

**Expected output:** analysis of popularity-0 tracks and how popularity is used.

```python
zero = clean["popularity"] == 0
key = clean["track_name"].str.lower() + " | " + clean["artists"].str.lower()
best = clean.assign(key=key).groupby("key")["popularity"].transform("max")
print(f"Popularity 0: {zero.mean():.1%} of rows")
print(f"  ... of which the same song has a non-zero version under another ID: {(best[zero] > 0).mean():.0%}")
print("Genres with the most popularity-0 rows:", clean.loc[zero, "track_genre"].value_counts().head(5).to_dict())
fig, ax = plt.subplots(figsize=(7, 3))
clean["popularity"].plot(kind="hist", bins=50, ax=ax, title="Popularity (0-100)"); plt.show()
```

Output:
```text
Popularity 0: 13.9% of rows
  ... of which the same song has a non-zero version under another ID: 37%
Genres with the most popularity-0 rows: {'jazz': 681, 'iranian': 640, 'soul': 610, 'country': 587, 'latin': 585}
```

Output:
```text
<Figure size 700x300 with 1 Axes>
```

```python
# Track-level table for rules and popularity: one row per track ID (its first genre listing),
# popularity-0 versions of songs that have a live version elsewhere removed.
tracks = clean.assign(key=key, best=best)
tracks = tracks[~((tracks["popularity"] == 0) & (tracks["best"] > 0))].drop_duplicates("track_id")
tracks["family"] = tracks["track_genre"].map(family_of)
log.append(("track-level table: one row per track, dead duplicates removed", len(tracks)))
print(f"Popularity 0 in the track table: {(tracks['popularity'] == 0).mean():.1%}")
pd.DataFrame(log, columns=["step", "rows"])
```

Output:
```text
Popularity 0 in the track table: 7.4%
```

Output:
```text
                                                step    rows
0                                           raw rows  114000
1                       exact duplicate rows removed  113550
2                              missing names removed  113549
3                          tracks under 30 s removed  113533
4  track-level table: one row per track, dead dup...   86845
```

**Popularity.** 13.9% of rows have popularity 0, concentrated in jazz, Iranian, soul, country and Latin. For 37% of them, the same song has a non-zero version under another ID. So many zeros mean "this copy is not the one people play", not "nobody listens". Treating them as unpopular would be noise.

**Decision.** In the track-level table, a zero-popularity copy is removed when the same song has a live version elsewhere, and each track ID is kept once. That gives 86,845 tracks, of which 7.4% still have popularity 0. The popularity analysis (G4) uses only tracks with popularity above 0 (80,392), and defines "popular" as the top quarter (popularity ≥ 50).
