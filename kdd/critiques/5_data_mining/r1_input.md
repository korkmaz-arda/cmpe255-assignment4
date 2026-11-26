## 5. Data Mining

Fayyad steps 5–7: match each goal to a method, choose algorithms, and run them.

### 5.1 Match goals to methods

**Expected output:** a goal-to-method mapping.

| Goal | Method | Why this method |
|---|---|---|
| G1 What defines a genre | Genre profiles + share of variance between genres (4.2) | Directly answers "which features differ between genres" |
| G2 Data-driven genre map | Hierarchical clustering of the genre profiles + the PCA map (4.3) | A tree shows groupings at every level and can be cut to compare with the 11 human families |
| G3 What goes together | Association rules (Apriori) on the yes/no items (4.4) | Finds combinations that co-occur more than chance, with support, confidence and lift |
| G4 What marks popular tracks | Subgroup discovery | Finds descriptions of track groups where "popular" is unusually common or rare, readable as plain rules |

A classifier that predicts genre from audio was considered and not used. The goal is understanding, not prediction, and with 114 overlapping labels its accuracy would mostly measure the label overlap.

### 5.2 Choose algorithms and hypotheses

**Expected output:** the chosen algorithms and parameters, with reasons.

**Choices and parameters:**

- **Clustering.** Ward linkage on the scaled genre profiles: it merges the pair of groups that adds the least spread, giving compact clusters. The number of clusters is chosen by the silhouette (how much closer genres are to their own cluster than to the next), searched between 8 and 14. That range is the resolution of the goal: the human map has 11 families. A coarser cut would score higher, but 4.3 already showed it puts about 80 genres in one cluster.
- **Association rules.** Apriori with minimum support 3% (at least about 2,600 tracks), rules of up to three items, confidence ≥ 0.6 and lift ≥ 1.5. Lift is how many times more often the conclusion holds when the condition is met than in general.
- **Subgroups.** An exhaustive search over one or two conditions from the rule items plus the human family, with at least 300 tracks per subgroup. Subgroups are ranked by WRAcc, the subgroup's size share × (its popular rate − the base rate), which balances size against strength.
- **Hypotheses going in:**
  - H1: the map will mostly follow the human families, except for national and mood labels.
  - H2: loudness, energy and acousticness will dominate the rules.
  - H3: popularity will favour pop and danceable tracks.

### 5.3 Data mining

**Expected output:** clusters and a genre map, association rules, and popularity subgroups.

**(a) Clustering the genres.**

```python
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
from sklearn.metrics import silhouette_score
Z = linkage(z.values, method="ward")
sil = {k: silhouette_score(z, fcluster(Z, k, criterion="maxclust")) for k in range(4, 16)}
display(pd.Series(sil, name="silhouette").round(3).to_frame().T)
# 4-5 clusters score highest but put about 80 genres in one cluster: too coarse to compare with 11 human families.
# The search is therefore limited to 8-14 clusters, the resolution of the goal (1.2).
K = max(range(8, 15), key=sil.get)
genre_cluster = pd.Series(fcluster(Z, K, criterion="maxclust"), index=z.index, name="cluster")
print(f"Chosen number of clusters: {K} (highest silhouette between 8 and 14); "
      f"largest cluster with 5 clusters would hold {pd.Series(fcluster(Z, 5, criterion='maxclust')).value_counts().max()} genres")
fig, ax = plt.subplots(figsize=(16, 5))
dendrogram(Z, labels=z.index.tolist(), leaf_rotation=90, leaf_font_size=7, color_threshold=Z[-(K - 1), 2], ax=ax)
ax.set_title(f"Genre tree (Ward linkage on scaled profiles); colours = {K} clusters"); plt.tight_layout(); plt.show()
```

Output:
```text
               4      5      6      7      8      9      10     11     12  \
silhouette  0.315  0.336  0.249  0.215  0.221  0.235  0.252  0.256  0.257   

               13     14     15  
silhouette  0.244  0.248  0.257
```

Output:
```text
Chosen number of clusters: 12 (highest silhouette between 8 and 14); largest cluster with 5 clusters would hold 80 genres
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1600x500 with 1 Axes>
```

```python
# Profile of each cluster: its members and the features that set it apart (scaled median; 0 = average genre).
cluster_profile = z.groupby(genre_cluster).mean()
for c, members in genre_cluster.groupby(genre_cluster):
    prof = cluster_profile.loc[c]
    top = prof.reindex(prof.abs().sort_values(ascending=False).index[:3])
    print(f"Cluster {c} ({len(members)} genres): " + ", ".join(f"{f} {v:+.1f}" for f, v in top.items()))
    print("   ", ", ".join(members.index))
```

Output:
```text
Cluster 1 (2 genres): danceability -1.7, instrumentalness +1.3, energy +1.2
    black-metal, grindcore
Cluster 2 (5 genres): energy +1.1, tempo +0.9, acousticness -0.9
    breakbeat, drum-and-bass, happy, hardstyle, trance
Cluster 3 (31 genres): acousticness -0.8, energy +0.7, loudness +0.5
    alt-rock, alternative, anime, club, dance, death-metal, deep-house, dub, dubstep, edm, electro, electronic, garage, goth, groove, grunge, hard-rock, hardcore, heavy-metal, house, industrial, j-idol, j-pop, j-rock, metal, metalcore, power-pop, progressive-house, punk, punk-rock, rock
Cluster 4 (20 genres): instrumentalness -0.5, liveness -0.4, speechiness -0.4
    blues, brazil, country, emo, french, german, gospel, indie, indie-pop, malay, mpb, pop, pop-film, psych-rock, r-n-b, soul, swedish, trip-hop, turkish, world-music
Cluster 5 (6 genres): valence +1.1, acousticness +0.5, instrumentalness -0.5
    forro, pagode, rockabilly, salsa, samba, sertanejo
Cluster 6 (16 genres): danceability +0.8, valence +0.7, acousticness -0.5
    afrobeat, dancehall, disco, funk, hip-hop, j-dance, k-pop, kids, latin, latino, party, reggae, reggaeton, ska, spanish, synth-pop
Cluster 7 (3 genres): acousticness +1.8, energy -1.5, danceability -1.0
    disney, opera, romance
Cluster 8 (17 genres): acousticness +0.9, energy -0.8, instrumentalness -0.5
    acoustic, bluegrass, british, cantopop, children, chill, folk, honky-tonk, indian, jazz, mandopop, rock-n-roll, sad, show-tunes, singer-songwriter, songwriter, tango
Cluster 9 (5 genres): instrumentalness +2.3, loudness -2.3, energy -1.9
    ambient, classical, new-age, piano, sleep
Cluster 10 (4 genres): instrumentalness +1.9, minutes +1.1, danceability +1.0
    chicago-house, detroit-techno, minimal-techno, techno
Cluster 11 (4 genres): instrumentalness +2.1, valence -0.8, energy -0.8
    guitar, idm, iranian, study
Cluster 12 (1 genres): speechiness +7.9, liveness +2.8, acousticness +1.5
    comedy
```

**(b) Association rules: which characteristics go together?**

```python
from mlxtend.frequent_patterns import apriori, association_rules
frequent = apriori(items, min_support=0.03, use_colnames=True, max_len=3)
rules = association_rules(frequent, metric="lift", min_threshold=1.5)
rules = rules[(rules["confidence"] >= 0.6) & (rules["consequents"].apply(len) == 1)]
rules["rule"] = rules["antecedents"].apply(lambda s: " & ".join(sorted(s))) + "  =>  " + rules["consequents"].apply(lambda s: next(iter(s)))
print(f"Frequent itemsets: {len(frequent):,}; rules with confidence >= 0.6 and lift >= 1.5: {len(rules):,}")
INTENSITY = {"energy=low", "energy=high", "loud", "quiet", "acousticness=low", "acousticness=high"}
show = ["rule", "support", "confidence", "lift"]
print("Strongest rules overall (mostly the same 'intensity' dimension seen from different angles):")
display(rules.sort_values("lift", ascending=False)[show].head(8).round(3))
cross = rules[~rules["consequents"].apply(lambda c: next(iter(c)) in INTENSITY)]
print(f"Rules whose conclusion is NOT an intensity item ({len(cross)}):")
cross.sort_values("lift", ascending=False)[show].head(12).round(3)
```

Output:
```text
Frequent itemsets: 175; rules with confidence >= 0.6 and lift >= 1.5: 65
Strongest rules overall (mostly the same 'intensity' dimension seen from different angles):
```

Output:
```text
                                                rule  support  confidence  \
174             energy=low & instrumental  =>  quiet    0.050       0.817   
55          danceability=low & energy=low  =>  quiet    0.033       0.748   
270      acousticness=high & instrumental  =>  quiet    0.050       0.731   
101  acousticness=high & danceability=low  =>  quiet    0.031       0.665   
139              energy=low & valence=low  =>  quiet    0.059       0.611   
156        acousticness=high & quiet  =>  energy=low    0.069       0.904   
54          danceability=low & quiet  =>  energy=low    0.033       0.860   
140              quiet & valence=low  =>  energy=low    0.059       0.857   

      lift  
174  8.486  
55   7.766  
270  7.596  
101  6.912  
139  6.345  
156  6.068  
54   5.773  
140  5.748
```

Output:
```text
Rules whose conclusion is NOT an intensity item (26):
```

Output:
```text
                                                  rule  support  confidence  \
243              quiet & valence=low  =>  instrumental    0.049       0.708   
268        acousticness=high & quiet  =>  instrumental    0.050       0.648   
173               energy=low & quiet  =>  instrumental    0.050       0.641   
36                             quiet  =>  instrumental    0.060       0.625   
84           danceability=low & quiet  =>  valence=low    0.036       0.948   
42      danceability=low & energy=low  =>  valence=low    0.041       0.933   
78    danceability=low & instrumental  =>  valence=low    0.045       0.902   
72   acousticness=high & danceability=low  =>  vale...    0.042       0.901   
90            danceability=low & slow  =>  valence=low    0.031       0.888   
96       danceability=low & minor key  =>  valence=low    0.031       0.812   
242              instrumental & quiet  =>  valence=low    0.049       0.806   
2                    danceability=low  =>  valence=low    0.089       0.795   

      lift  
243  3.715  
268  3.400  
173  3.362  
36   3.280  
84   2.721  
42   2.679  
78   2.588  
72   2.588  
90   2.548  
96   2.331  
242  2.315  
2    2.283
```

**(c) Popularity subgroups: which kinds of tracks are unusually often popular?**

```python
# Popular = top quarter of popularity among tracks with a live (non-zero) popularity.
live = tracks[tracks["popularity"] > 0]
POP_CUT = live["popularity"].quantile(0.75)
target = (live["popularity"] >= POP_CUT)
base = target.mean()
print(f"'Popular' = popularity >= {POP_CUT:.0f}; base rate {base:.1%} of {len(live):,} tracks")

def subgroups(table, target, conditions, max_depth=2, min_size=300):
    """Exhaustive subgroup search, scored by weighted relative accuracy (WRAcc = coverage x (rate - base rate))."""
    import itertools
    out = []
    base = target.mean()
    for depth in range(1, max_depth + 1):
        for combo in itertools.combinations(conditions, depth):
            mask = np.logical_and.reduce([conditions[c] for c in combo])
            n = mask.sum()
            if n < min_size:
                continue
            rate = target[mask].mean()
            out.append({"subgroup": " AND ".join(combo), "tracks": int(n), "popular %": 100 * rate,
                        "lift": rate / base, "WRAcc": (n / len(target)) * (rate - base)})
    return pd.DataFrame(out).sort_values("WRAcc", ascending=False)

cond = {c: items.loc[live.index, c].to_numpy() for c in items.columns}
cond.update({f"family={f}": (live["family"] == f).to_numpy() for f in HUMAN_FAMILY})
sg = subgroups(live, target.to_numpy(), cond)
print("Most over-represented among popular tracks:")
display(sg.head(10).round(3))
print("Most under-represented:")
sg.sort_values("WRAcc").head(8).round(3)
```

Output:
```text
'Popular' = popularity >= 50; base rate 26.4% of 80,392 tracks
Most over-represented among popular tracks:
```

Output:
```text
                             subgroup  tracks  popular %   lift  WRAcc
20                         family=pop    8526     42.623  1.616  0.017
175   acousticness=low AND family=pop    5099     40.047  1.518  0.009
16                           explicit    6938     35.846  1.359  0.008
291          minor key AND family=pop    2920     47.397  1.797  0.008
66   danceability=high AND family=pop    2169     54.633  2.071  0.008
109        energy=high AND family=pop    4522     39.142  1.484  0.007
171     acousticness=low AND explicit    4915     37.986  1.440  0.007
166         acousticness=low AND loud   16385     29.783  1.129  0.007
1                   danceability=high   25317     28.550  1.082  0.007
170    acousticness=low AND minor key   19320     29.068  1.102  0.006
```

Output:
```text
Most under-represented:
```

Output:
```text
                               subgroup  tracks  popular %   lift  WRAcc
8                          instrumental   15363     17.379  0.659 -0.017
163   acousticness=low AND instrumental    8810     12.679  0.481 -0.015
22             family=latin & brazilian    7605     11.479  0.435 -0.014
17                        long (5+ min)   12633     17.866  0.677 -0.013
97         energy=high AND instrumental    6886     12.039  0.456 -0.012
5                          valence=high   21716     22.223  0.842 -0.011
172  acousticness=low AND long (5+ min)    8579     16.202  0.614 -0.011
28          family=kids, mood & novelty    6529     14.014  0.531 -0.010
```
