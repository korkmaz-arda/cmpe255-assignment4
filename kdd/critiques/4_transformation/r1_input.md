## 4. Transformation (reduction and projection)

Fayyad step 4: turn the cleaned data into forms the mining methods can use.

### 4.1 Scaling

**Expected output:** scaled audio features.

```python
from sklearn.preprocessing import StandardScaler
FEATURES = AUDIO + ["minutes"]
display(clean[FEATURES].describe().T[["mean", "std", "min", "50%", "max"]].round(2))
scaler = StandardScaler().fit(clean[FEATURES].fillna(clean[FEATURES].median()))
print("Features are put on a common scale (mean 0, standard deviation 1), so loudness in dB and tempo in beats per minute "
      "don't outweigh the 0-1 features.")
```

Output:
```text
                    mean    std    min     50%     max
danceability        0.57   0.17   0.00    0.58    0.98
energy              0.64   0.25   0.00    0.68    1.00
loudness           -8.24   5.01 -49.53   -7.00    4.53
speechiness         0.08   0.11   0.00    0.05    0.96
acousticness        0.31   0.33   0.00    0.17    1.00
instrumentalness    0.16   0.31   0.00    0.00    1.00
liveness            0.21   0.19   0.00    0.13    1.00
valence             0.47   0.26   0.00    0.46    1.00
tempo             122.35  29.65  30.20  122.03  243.37
minutes             3.80   1.77   0.50    3.55   87.29
```

Output:
```text
Features are put on a common scale (mean 0, standard deviation 1), so loudness in dB and tempo in beats per minute don't outweigh the 0-1 features.
```

**Scaling.** The features live on different scales: loudness in dB (median −7), tempo in beats per minute (median 122), duration in minutes, and the rest between 0 and 1. Every feature is standardised (mean 0, standard deviation 1), so no feature dominates the distances used for clustering and the map. The scaler is fitted on the cleaned rows, and gaps (missing tempo) are filled with the median for this step only.

### 4.2 Genre profiles

**Expected output:** one feature profile per genre.

```python
profiles = clean.groupby("track_genre")[FEATURES].median()
z = pd.DataFrame(scaler.transform(profiles), index=profiles.index, columns=FEATURES)
# How distinct are genres? The share of each feature's variance that lies BETWEEN genres (eta squared).
eta2 = {f: clean.groupby("track_genre")[f].mean().sub(clean[f].mean()).pow(2).mul(per_genre.reindex(clean.groupby("track_genre")[f].mean().index)).sum()
        / ((clean[f] - clean[f].mean()) ** 2).sum() for f in FEATURES}
display(pd.Series(eta2, name="share of variance between genres").sort_values(ascending=False).round(2).to_frame())
print("Most extreme genres per feature (median, scaled):")
for f in ["acousticness", "energy", "danceability", "speechiness", "instrumentalness", "valence"]:
    print(f"  {f}: highest {list(z[f].nlargest(3).index)}, lowest {list(z[f].nsmallest(3).index)}")
```

Output:
```text
                  share of variance between genres
acousticness                                  0.49
energy                                        0.46
instrumentalness                              0.45
loudness                                      0.45
speechiness                                   0.44
danceability                                  0.42
valence                                       0.31
minutes                                       0.17
liveness                                      0.15
tempo                                         0.08
```

Output:
```text
Most extreme genres per feature (median, scaled):
  acousticness: highest ['classical', 'piano', 'new-age'], lowest ['grindcore', 'black-metal', 'death-metal']
  energy: highest ['grindcore', 'death-metal', 'happy'], lowest ['sleep', 'classical', 'new-age']
  danceability: highest ['kids', 'chicago-house', 'latino'], lowest ['sleep', 'grindcore', 'iranian']
  speechiness: highest ['comedy', 'j-dance', 'dancehall'], lowest ['honky-tonk', 'cantopop', 'bluegrass']
  instrumentalness: highest ['sleep', 'new-age', 'ambient'], lowest ['brazil', 'cantopop', 'comedy']
  valence: highest ['salsa', 'rockabilly', 'forro'], lowest ['sleep', 'iranian', 'ambient']
```

**Genre profiles (G1).** Each genre gets the median of each feature over its tracks, then the same scaling.

**Which features define genres?** The first table shows the share of each feature's variation that lies *between* genres rather than within them. Acousticness (0.49), energy (0.46), instrumentalness (0.45), loudness (0.45), speechiness (0.44) and danceability (0.42) are strongly genre-bound. Tempo (0.08), liveness (0.15) and duration (0.17) are not: a fast or a live track can belong to almost any genre. That is the first piece of knowledge, and it isn't obvious for tempo, which many people would call a genre marker.

**The extremes are as expected:**

- **Most acoustic and least energetic:** classical, piano and new-age.
- **Least acoustic:** grindcore, black metal and death metal.
- **Most danceable:** kids, Chicago house and latino.
- **Most spoken:** comedy.
- **Happiest:** salsa, rockabilly and forró.
- **Saddest:** sleep, Iranian and ambient.

### 4.3 Projection for visual discovery

**Expected output:** a 2-D map of genres.

```python
from sklearn.decomposition import PCA
pca = PCA(random_state=SEED).fit(z)
coords = pd.DataFrame(pca.transform(z)[:, :2], index=z.index, columns=["PC1", "PC2"])
print("Variance explained by the first components:", (100 * pca.explained_variance_ratio_[:4]).round(1))
loadings = pd.DataFrame(pca.components_[:2].T, index=FEATURES, columns=["PC1", "PC2"]).round(2)
display(loadings)
fig, ax = plt.subplots(figsize=(13, 9))
fam_colors = dict(zip(HUMAN_FAMILY, sns.color_palette("tab20", len(HUMAN_FAMILY))))
for g, r in coords.iterrows():
    ax.scatter(r["PC1"], r["PC2"], color=fam_colors[family_of[g]], s=25)
    ax.annotate(g, (r["PC1"], r["PC2"]), fontsize=7, alpha=0.8)
for f, c in fam_colors.items():
    ax.scatter([], [], color=c, label=f)
ax.legend(fontsize=8, loc="lower left"); ax.set(title="Genre map: first two principal components of the genre profiles",
                                               xlabel="PC1", ylabel="PC2"); plt.show()
print("PC1 extremes:", list(coords["PC1"].nsmallest(4).index), "...", list(coords["PC1"].nlargest(4).index))
print("PC2 extremes:", list(coords["PC2"].nsmallest(4).index), "...", list(coords["PC2"].nlargest(4).index))
```

Output:
```text
Variance explained by the first components: [44.1 19.3 15.9 10. ]
```

Output:
```text
                   PC1   PC2
danceability     -0.23  0.25
energy           -0.50 -0.25
loudness         -0.45  0.01
speechiness      -0.03  0.29
acousticness      0.53  0.43
instrumentalness  0.38 -0.57
liveness         -0.03  0.13
valence          -0.21  0.43
tempo            -0.14 -0.17
minutes          -0.03 -0.21
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1300x900 with 1 Axes>
```

Output:
```text
PC1 extremes: ['party', 'j-idol', 'hardstyle', 'ska'] ... ['sleep', 'new-age', 'classical', 'ambient']
PC2 extremes: ['iranian', 'minimal-techno', 'black-metal', 'grindcore'] ... ['comedy', 'children', 'tango', 'honky-tonk']
```

**A 2-D map of genres (G2).** A principal component analysis (PCA) summarises the 10 scaled features into a few axes:

- **PC1 (44% of the variation)** runs from loud, energetic, electric genres (party, J-idol, hardstyle, ska) to calm, acoustic, instrumental ones (sleep, new-age, classical, ambient). Its loadings: energy −0.50, loudness −0.45, acousticness +0.53, instrumentalness +0.38.
- **PC2 (19%)** separates vocal, cheerful, acoustic genres (comedy, children, tango, honky-tonk) from instrumental, dark ones (Iranian, minimal techno, black metal, grindcore).

Together the two axes keep 63% of the information, enough for a readable map. Colours show the human families. Rock & metal and electronic & dance overlap in the loud, electric region, while classical & ambient sits alone on the right.

### 4.4 Discretization

**Expected output:** banded features for association rule mining.

```python
# Items for rule mining, on the track-level table. Bands use thresholds that mean something to a listener.
items = pd.DataFrame(index=tracks.index)
for f in ["danceability", "energy", "valence", "acousticness"]:
    items[f"{f}=low"] = tracks[f] < 0.33
    items[f"{f}=high"] = tracks[f] > 0.66
items["instrumental"] = tracks["instrumentalness"] > 0.5          # Spotify: above 0.5 likely has no vocals
items["spoken"] = tracks["speechiness"] > 0.33                    # Spotify: 0.33-0.66 mixes music and speech
items["live"] = tracks["liveness"] > 0.8                          # Spotify: above 0.8 likely a live recording
items["loud"] = tracks["loudness"] > -5
items["quiet"] = tracks["loudness"] < -15
items["fast"] = tracks["tempo"] > 140
items["slow"] = tracks["tempo"] < 90
items["minor key"] = tracks["mode"] == 0
items["explicit"] = tracks["explicit"]
items["long (5+ min)"] = tracks["minutes"] > 5
items = items.astype(bool)
items.mean().mul(100).round(1).sort_values(ascending=False).rename("% of tracks").to_frame().T
```

Output:
```text
             acousticness=low  energy=high  minor key  valence=low  \
% of tracks              59.3         52.2       36.4         34.8   

             danceability=high  valence=high  fast  loud  acousticness=high  \
% of tracks               31.3          27.0  25.9  23.5               23.3   

             instrumental  long (5+ min)  energy=low  slow  danceability=low  \
% of tracks          19.1           15.5        14.9  14.7              11.2   

             quiet  explicit  spoken  live  
% of tracks    9.6       8.5     3.6   3.3
```

**Discretization for rule mining (G3).** Rules need yes/no items, so each track gets items defined by thresholds that mean something to a listener:

- **The 0–1 features** are split into low (below 0.33) and high (above 0.66).
- **Spotify's own cut points:** instrumental (instrumentalness above 0.5), spoken (speechiness above 0.33) and live (liveness above 0.8).
- **Loudness:** loud (above −5 dB) and quiet (below −15 dB).
- **Tempo:** fast (above 140 BPM) and slow (below 90 BPM).
- **Other items:** minor key, explicit, and long (over 5 minutes).

The table shows how common each item is. They range from 59% (low acousticness) down to 3% (live).
