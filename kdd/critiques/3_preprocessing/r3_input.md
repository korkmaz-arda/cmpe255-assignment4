## 3. Preprocessing (cleaning)

Fayyad step 3: remove noise, handle missing and invalid values, and decide what to do with duplicates.

### 3.1 Duplicates and multi-genre tracks

**Expected output:** cleaning decisions and their effect on row counts.

```python
log = [("raw rows", len(df))]
d = df.drop_duplicates()
log.append(("exact duplicate rows removed", len(d)))
d = d.assign(song=d["track_name"].str.lower().str.strip() + " | " + d["artists"].str.lower().str.strip())
versions = d.groupby("song")["track_id"].nunique()
genres_per_id = d.groupby("track_id")["track_genre"].nunique()
print(f"Track IDs under 2+ genres: {(genres_per_id > 1).sum():,}; rows they account for: {d['track_id'].isin(genres_per_id[genres_per_id > 1].index).sum():,}")
print(f"Songs (same name + artists) released under several track IDs: {(versions > 1).sum():,}; rows involved: {d['song'].isin(versions[versions > 1].index).sum():,}")
rows_per_genre = d["track_genre"].value_counts()
repeats = rows_per_genre - d.groupby("track_genre")["song"].nunique()
share = repeats / rows_per_genre
print(f"Same-song repeats within a genre (rows minus distinct songs): {repeats.sum():,} in all; median {share.median():.1%} of a genre's rows, "
      f"largest {share.max():.0%} ({share.idxmax()})")
pd.DataFrame(log, columns=["step", "rows"])
```

Output:
```text
Track IDs under 2+ genres: 16,299; rows they account for: 40,108
Songs (same name + artists) released under several track IDs: 4,747; rows involved: 21,610
Same-song repeats within a genre (rows minus distinct songs): 13,506 in all; median 6.4% of a genre's rows, largest 52% (jazz)
```

Output:
```text
                           step    rows
0                      raw rows  114000
1  exact duplicate rows removed  113550
```

**Duplicates.**

- **Exact duplicate rows:** 450 are removed.
- **Multi-genre tracks:** 16,299 track IDs are listed under two or more genres, in 40,108 rows. They stay in each of their genres for the genre profiles, because that is how the collector defined each genre's sample. Shared tracks pull overlapping genres' profiles together, which is why near-identical label pairs are flagged in 6.2.
- **Same song, several IDs.** 4,747 songs appear under more than one track ID, in 21,610 rows. Within a genre, repeats of the same song make up 13,506 rows: the median genre has 6.4% repeats, but jazz has 52%. Profiles use medians, which a few repeats barely move. Jazz's profile, however, counts many of its songs twice, which is a caveat for that genre. For rules and popularity, the song-level table in 3.3 removes all repeats.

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
print("Genres of tracks under 30 s:", d.loc[d["duration_ms"] < 30_000, "track_genre"].value_counts().head(5).to_dict())
print("Genres of time signature 0 or 1:", d.loc[d["time_signature"] <= 1, "track_genre"].value_counts().head(5).to_dict(),
      f"; 4/4 on {(d['time_signature'] == 4).mean():.0%} of rows")
print(f"Loudest track: {d['loudness'].max():.1f} dB; longest: {d['duration_ms'].max() / 60000:.0f} min "
      f"({d.loc[d['duration_ms'].idxmax(), 'track_genre']}); highest speechiness {d['speechiness'].max():.2f} ({d.loc[d['speechiness'].idxmax(), 'track_genre']})")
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
Genres of tracks under 30 s: {'iranian': 8, 'classical': 3, 'german': 2, 'british': 1, 'k-pop': 1}
Genres of time signature 0 or 1: {'sleep': 195, 'comedy': 56, 'ambient': 42, 'classical': 37, 'grindcore': 36} ; 4/4 on 89% of rows
Loudest track: 4.5 dB; longest: 87 min (minimal-techno); highest speechiness 0.96 (comedy)
```

```python
clean = d.dropna(subset=["track_name"]).copy()
clean = clean[clean["duration_ms"] >= 30_000]
clean.loc[clean["tempo"] == 0, "tempo"] = np.nan              # no detectable beat, not a tempo of 0
clean = clean.drop(columns="time_signature")                    # excluded from all analyses (2.2, 3.2)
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
| Under 30 seconds | 17 | Remove | Snippets and intros (mostly Iranian and classical), not tracks |
| Tempo = 0 | 157 | Set to missing | 138 are "sleep" tracks: no detectable beat, not a tempo of zero |
| Time signature 0 or 1 | 1,130 | Column excluded from all analyses | 89% of rows are 4/4, so the column barely varies. The invalid values sit in beatless or irregular genres (sleep 195, comedy 56, ambient, classical, grindcore). Setting them to missing would keep a column with almost no variation. |
| Loudness above 0 dB | 90 | Keep | Possible with modern mastering (maximum 4.5 dB); capped at the 99th percentile in 4.1 |

That leaves 113,533 rows. Extreme but genuine values are kept, such as an 87-minute minimal-techno track or speechiness of 0.96 for comedy. 4.1 caps them so they can't dominate distances.

### 3.3 Popularity and the song-level table

**Expected output:** analysis of popularity-0 tracks and how popularity is used.

```python
zero = clean["popularity"] == 0
best = clean.groupby("song")["popularity"].transform("max")
print(f"Popularity 0: {zero.mean():.1%} of rows; of those, the same song has a version with popularity above 0: {(best[zero] > 0).mean():.0%}")
print("Genres with the most popularity-0 rows:", clean.loc[zero, "track_genre"].value_counts().head(5).to_dict())
q = clean.loc[~zero, "popularity"].quantile([0.25, 0.5, 0.75])
print(f"Popularity above 0: quartiles {q.iloc[0]:.0f}, {q.iloc[1]:.0f}, {q.iloc[2]:.0f}")
fig, ax = plt.subplots(figsize=(7, 3))
clean["popularity"].plot(kind="hist", bins=50, ax=ax)
ax.set(title=f"Popularity: a spike at 0; half of the other rows lie between {q.iloc[0]:.0f} and {q.iloc[2]:.0f}",
       xlabel="popularity (0-100)", ylabel="rows")
plt.show()
```

Output:
```text
Popularity 0: 13.9% of rows; of those, the same song has a version with popularity above 0: 37%
Genres with the most popularity-0 rows: {'jazz': 681, 'iranian': 640, 'soul': 610, 'country': 587, 'latin': 585}
Popularity above 0: quartiles 23, 39, 53
```

Output:
```text
<Figure size 700x300 with 1 Axes>
```

```python
# Song-level table (one row per SONG): keep each song's most popular version; its genres are all the genres any
# of its versions is listed under. Family = the single family those genres share, or "mixed" if they differ.
song_genres = clean.groupby("song")["track_genre"].agg(lambda s: sorted(set(s)))
tracks = clean.sort_values(["popularity", "track_id"], ascending=[False, True], kind="stable").drop_duplicates("song").set_index("song")
tracks["genres"] = song_genres
tracks["family"] = tracks["genres"].apply(lambda gs: {family_of[g] for g in gs}).apply(lambda f: next(iter(f)) if len(f) == 1 else "mixed")
log.append(("song-level table: one row per song (most popular version)", len(tracks)))
print(f"Songs: {len(tracks):,}; listed under 2+ genres: {(tracks['genres'].str.len() > 1).sum():,}; family 'mixed': {(tracks['family'] == 'mixed').sum():,}")
# Popularity relative to the song's genre(s), so that the collector's per-genre sampling doesn't drive the patterns.
# Rule: a song is ranked among the songs (popularity > 0) of EACH genre it is listed under, and its rank is the mean
# of those percentiles. Ties share a rank (their average), so a tied block at a cut-off is all in or all out.
live = tracks[tracks["popularity"] > 0].copy()
song_genre = live["genres"].explode().rename("genre").to_frame().join(live["popularity"])
song_genre["pct"] = song_genre.groupby("genre")["popularity"].rank(pct=True)
live["pop_rank"] = song_genre.groupby(level=0)["pct"].mean()
live["popular"] = live["pop_rank"] > 0.75                 # top quarter within genre
live["unpopular"] = live["pop_rank"] <= 0.25              # bottom quarter within genre
log.append(("popularity analysis: songs with popularity > 0", len(live)))
print(f"Songs with popularity above 0: {len(live):,} ({len(live) / len(tracks):.0%}); ranked in 2+ genres (mean percentile): "
      f"{(live['genres'].str.len() > 1).sum():,}; popular (top quarter): {live['popular'].sum():,} ({live['popular'].mean():.1%}); "
      f"unpopular (bottom quarter): {live['unpopular'].sum():,}")
print("Genres with the most songs still at 0:", tracks.loc[tracks["popularity"] == 0, "track_genre"].value_counts().head(4).to_dict())
song_zero = tracks["genres"].explode().rename("genre").to_frame().join(tracks["popularity"]).assign(zero=lambda t: t["popularity"] == 0)
zero_share = song_zero.groupby("genre")["zero"].mean()
print(f"Zero share per genre at song level: median {zero_share.median():.0%}, largest {zero_share.max():.0%} ({zero_share.idxmax()}); "
      f"genres above 50%: {(zero_share > 0.5).sum()}; fewest ranked songs in a genre: {song_genre.groupby('genre').size().min()}")
pd.DataFrame(log, columns=["step", "rows"])
```

Output:
```text
Songs: 81,192; listed under 2+ genres: 13,407; family 'mixed': 8,063
Songs with popularity above 0: 76,459 (94%); ranked in 2+ genres (mean percentile): 11,986; popular (top quarter): 16,927 (22.1%); unpopular (bottom quarter): 19,441
Genres with the most songs still at 0: {'iranian': 612, 'romance': 523, 'classical': 265, 'country': 212}
```

Output:
```text
Zero share per genre at song level: median 3%, largest 65% (iranian); genres above 50%: 2; fewest ranked songs in a genre: 304
```

Output:
```text
                                                        step    rows
0                                                   raw rows  114000
1                               exact duplicate rows removed  113550
2                                      missing names removed  113549
3                                  tracks under 30 s removed  113533
4  song-level table: one row per song (most popular version)   81192
5             popularity analysis: songs with popularity > 0   76459
```

**Popularity.**

- **Zeros are common.** 13.9% of rows have popularity 0, concentrated in jazz, Iranian, soul, country and Latin. Among the other rows, half lie between 23 and 53 (median 39).
- **Many zeros are unplayed duplicate copies.** For 37% of them, the same song has a version with popularity above 0, under another ID. Many zeros therefore mean "this copy isn't the one people play", not "nobody listens".

**The song-level table** (G3, G4) keeps one row per song: its most popular version (ties broken by track ID, so the choice is the same on every run), with all the genres any of its versions is listed under.

- **Size.** That gives 81,192 songs. 13,407 of them are listed under two or more genres, and 8,063 of those span different families (family "mixed").
- **Zeros left over.** 4,733 songs still have popularity 0 in every version, mostly Iranian, romance, classical and country. They are kept for rules but left out of the popularity analysis. We *assume* a 0 means an old, niche or unplayed song rather than a rejected one; that is untested. The cost for G4: the bottom-ranked group excludes songs nobody plays.

**"Popular" and "unpopular" within genre** (76,459 songs with popularity above 0):

- **The rule.** Each song is ranked among the played songs of *each* genre it is listed under, and its rank is the mean of those percentiles (11,986 songs are ranked in two or more genres). This removes the collector's genre-level differences (2.2) from G4.
- **Popular** = rank in the top quarter (16,927 songs). Ties share a rank, so a block of equal scores at the cut-off is either all in or all out; that is why 22.1%, not exactly 25%, are popular. **Unpopular** = bottom quarter (19,441 songs).
- **Zero-heavy genres** (2.2): at song level, only 2 genres have more than half zeros, and every genre keeps at least 304 ranked songs.
