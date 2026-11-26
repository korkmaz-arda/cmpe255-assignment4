## 5. Data Mining

Fayyad steps 5–7: match each goal to a method, choose algorithms, and run them.

### 5.1 Match goals to methods

**Expected output:** a goal-to-method mapping.

| Goal | Method | Why this method |
|---|---|---|
| G1 What defines a genre | Genre profiles + share of variance between genres (4.2) | Directly answers "which features differ between genres" |
| G2 Data-driven genre map | Hierarchical clustering of the genre profiles, shown on the PCA map (4.3) | A tree shows groupings at every level and can be cut to compare with the human families |
| G3 What goes together | Association rules (Apriori) on the yes/no items, pruned (4.4) | Finds combinations that occur together more than chance, with support, confidence and lift |
| G4 What marks popular songs | Subgroup discovery on "top quarter within genre" | Finds plain-language descriptions of song groups where popularity is unusually common or rare |

A classifier that predicts genre from audio was considered and not used. The goal is understanding, not prediction, and with 114 overlapping labels its accuracy would mostly measure the overlap.

### 5.2 Choose algorithms and hypotheses

**Expected output:** the chosen algorithms and parameters, with reasons.

**Choices and parameters:**

- **Clustering.** Ward linkage on the scaled genre profiles: it merges the pair of groups that adds the least spread, giving compact clusters.
  - The number of clusters is the one with the highest *silhouette* between 8 and 14. The silhouette measures how much closer genres are to their own cluster than to the next one.
  - That range is the resolution of G2: the human map has 10 style families.
  - Coarser cuts score about the same. Across 4–15 clusters the silhouette is 0.22–0.27, which is low, so the cluster structure is weak and 6.1 tests its stability.
- **Association rules.** Apriori with minimum support 3% (at least about 2,400 songs), conditions of one or two items, confidence ≥ 0.6, and lift ≥ 1.5. *Lift* is how many times more often the conclusion holds when the condition is met than in general. These are common defaults, chosen so that a rule covers enough songs to matter and at least halves the uncertainty about its conclusion.
  - **Pruning.** A two-condition rule is kept only if its lift is at least 5% higher than that of each one-condition rule with the same conclusion. Otherwise the extra condition adds nothing.
- **Subgroups.** An exhaustive search over one or two conditions, each subgroup covering at least 300 songs (about 0.4% of them, enough for a tight rate). They are ranked by WRAcc, the subgroup's share of songs × (its popular rate − the base rate), which balances size against strength.
- **Hypotheses going in, each with a test:**
  - **H1:** the map will agree moderately with the human style families (NMI around 0.5).
  - **H2:** most rules will link the intensity items (more than half).
  - **H3:** within a genre, sound will matter little for popularity (no subgroup with a lift above 1.5).

### 5.3 Data mining

**Expected output:** clusters and a genre map, association rules, and popularity subgroups.

**(a) Clustering the genres.**

```python
from scipy.cluster.hierarchy import linkage, fcluster, dendrogram
from sklearn.metrics import silhouette_score, adjusted_rand_score, normalized_mutual_info_score
Z = linkage(z.values, method="ward")
sil = {k: silhouette_score(z, fcluster(Z, k, criterion="maxclust")) for k in range(4, 16)}
display(pd.Series(sil, name="silhouette").round(3).to_frame().T)
K = max(range(8, 15), key=sil.get)
genre_cluster = pd.Series(fcluster(Z, K, criterion="maxclust"), index=z.index, name="cluster")
print(f"Chosen: {K} clusters (highest silhouette between 8 and 14). With 5 clusters, one would hold "
      f"{pd.Series(fcluster(Z, 5, criterion='maxclust')).value_counts().max()} genres.")
fig, ax = plt.subplots(figsize=(16, 5))
dendrogram(Z, labels=z.index.tolist(), leaf_rotation=90, leaf_font_size=7, color_threshold=Z[-(K - 1), 2], ax=ax)
ax.set_title(f"Genre tree (Ward linkage): genres that join low down sound alike; colours = {K} clusters"); plt.tight_layout(); plt.show()
```

Output:
```text
               4      5      6      7      8      9      10     11    12    13     14     15
silhouette  0.266  0.268  0.251  0.243  0.248  0.255  0.262  0.267  0.22  0.22  0.224  0.233
```

Output:
```text
Chosen: 11 clusters (highest silhouette between 8 and 14). With 5 clusters, one would hold 60 genres.
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1600x500 with 1 Axes>
```

```python
# Name each cluster after its two most distinctive features (mean of its genres' scaled profiles).
cluster_profile = z.groupby(genre_cluster).mean()
def describe(c):
    prof = cluster_profile.loc[c]
    top = prof.reindex(prof.abs().sort_values(ascending=False).index[:2])
    return " & ".join(("high " if v > 0 else "low ") + f.replace("log_minutes", "length") for f, v in top.items())
cluster_name = {c: f"C{c}: {describe(c)}" for c in cluster_profile.index}
for c, members in genre_cluster.groupby(genre_cluster):
    print(f"{cluster_name[c]} ({len(members)} genres): {', '.join(members.index)}")
fig, ax = plt.subplots(figsize=(12, 8))
pal = sns.color_palette("tab20", K)
for c, members in genre_cluster.groupby(genre_cluster):
    pts = coords.loc[members.index]
    ax.scatter(pts["PC1"], pts["PC2"], color=pal[c - 1], s=30, label=cluster_name[c])
for g in LABEL:
    ax.annotate(g, coords.loc[g], fontsize=8)
ax.legend(fontsize=7, loc="lower left"); ax.set(title="The same map coloured by data-driven cluster", xlabel="PC1", ylabel="PC2"); plt.show()
print(f"Comedy: speechiness {profiles.loc['comedy', 'speechiness']:.2f} (median genre {profiles['speechiness'].median():.2f}), "
      f"liveness {profiles.loc['comedy', 'liveness']:.2f}; next-highest speechiness: {list(profiles['speechiness'].nlargest(4).index[1:])}")
```

Output:
```text
C1: low loudness & high instrumentalness (5 genres): ambient, classical, new-age, piano, sleep
C2: high instrumentalness & high length (4 genres): chicago-house, detroit-techno, minimal-techno, techno
C3: high instrumentalness & low loudness (4 genres): guitar, idm, iranian, study
C4: low acousticness & high energy (34 genres): alt-rock, alternative, anime, black-metal, breakbeat, club, death-metal, drum-and-bass, dub, dubstep, electronic, garage, goth, groove, grunge, happy, hard-rock, hardcore, hardstyle, heavy-metal, industrial, j-idol, j-pop, j-rock, metal, metalcore, party, power-pop, progressive-house, punk, punk-rock, rock, ska, trance
C5: low length & low danceability (1 genres): grindcore
C6: high valence & high acousticness (6 genres): forro, pagode, rockabilly, salsa, samba, sertanejo
C7: high danceability & low acousticness (19 genres): afrobeat, dance, dancehall, deep-house, disco, edm, electro, funk, hip-hop, house, j-dance, k-pop, kids, latin, latino, reggae, reggaeton, spanish, synth-pop
C8: low instrumentalness & low speechiness (29 genres): acoustic, blues, brazil, british, cantopop, country, emo, folk, french, german, gospel, indian, indie, indie-pop, malay, mandopop, mpb, pop, pop-film, psych-rock, r-n-b, show-tunes, singer-songwriter, songwriter, soul, swedish, trip-hop, turkish, world-music
C9: high acousticness & low energy (3 genres): disney, opera, romance
C10: high acousticness & low energy (8 genres): bluegrass, children, chill, honky-tonk, jazz, rock-n-roll, sad, tango
C11: high speechiness & high liveness (1 genres): comedy
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1200x800 with 1 Axes>
```

Output:
```text
Comedy: speechiness 0.51 (median genre 0.05), liveness 0.74; next-highest speechiness: ['j-dance', 'dancehall', 'grindcore']
```

**(b) Association rules: which characteristics go together?**

```python
from mlxtend.frequent_patterns import apriori, association_rules

def mine_rules(it, min_support=0.03):
    """Apriori rules (one conclusion), confidence >= 0.6 and lift >= 1.5, keeping a two-condition rule only if its
    lift beats each one-condition rule with the same conclusion by 5% (otherwise the extra condition adds nothing)."""
    r = association_rules(apriori(it, min_support=min_support, use_colnames=True, max_len=3), metric="lift", min_threshold=1.5)
    r = r[(r["confidence"] >= 0.6) & (r["consequents"].apply(len) == 1)].copy()
    r["conclusion"] = r["consequents"].apply(lambda s: next(iter(s)))
    r["conditions"] = r["antecedents"].apply(lambda s: tuple(sorted(s)))
    all_lift = association_rules(apriori(it, min_support=min_support, use_colnames=True, max_len=2), metric="lift", min_threshold=0)
    single = {(next(iter(a)), next(iter(c))): l for a, c, l in zip(all_lift["antecedents"], all_lift["consequents"], all_lift["lift"])}
    keep = [len(a) == 1 or all(l > single.get((x, c), 0) * 1.05 for x in a) for a, c, l in zip(r["conditions"], r["conclusion"], r["lift"])]
    r = r[keep]
    r["rule"] = r["conditions"].apply(" & ".join) + " => " + r["conclusion"]
    return r.set_index("rule")[["support", "confidence", "lift"]]

def is_cross(rule):
    left, right = rule.split(" => ")
    return not any(i in INTENSITY for i in left.split(" & ") + [right])

rules = mine_rules(items)
cross = rules[[is_cross(r) for r in rules.index]]
print(f"Rules after pruning: {len(rules)}; with no 'intensity' item on either side: {len(cross)}")
print("Strongest rules overall (mostly one 'intensity' dimension seen from different angles):")
display(rules.sort_values("lift", ascending=False).head(6).round(3))
print("Rules linking OTHER dimensions:")
display(cross.sort_values("lift", ascending=False).head(10).round(3))
# Robustness: do the cross-dimension rules survive if the 0-1 features are cut at the data's own thirds instead?
rules_t = mine_rules(make_items(tracks, bands="terciles"))
print(f"Cross-dimension rules also found with tercile cut points: {sum(r in rules_t.index for r in cross.index)} of {len(cross)}")
```

Output:
```text
Rules after pruning: 42; with no 'intensity' item on either side: 4
Strongest rules overall (mostly one 'intensity' dimension seen from different angles):
```

Output:
```text
                                               support  confidence   lift
rule                                                                     
energy=low & instrumental => quiet               0.052       0.815  8.299
danceability=low & energy=low => quiet           0.033       0.753  7.665
acousticness=high & instrumental => quiet        0.051       0.731  7.436
acousticness=high & danceability=low => quiet    0.032       0.672  6.844
energy=low & valence=low => quiet                0.060       0.618  6.289
acousticness=high & quiet => energy=low          0.070       0.902  6.039
```

Output:
```text
Rules linking OTHER dimensions:
```

Output:
```text
                                                support  confidence   lift
rule                                                                      
danceability=low & instrumental => valence=low    0.047       0.903  2.554
danceability=low & slow => valence=low            0.031       0.888  2.512
danceability=low => valence=low                   0.091       0.797  2.253
instrumental => valence=low                       0.124       0.629  1.778
```

Output:
```text
Cross-dimension rules also found with tercile cut points: 3 of 4
```

**(c) Popularity subgroups: which kinds of songs are unusually often popular within their genre?**

```python
import itertools
from scipy.stats import binomtest
# "Popular" = in the top quarter of popularity WITHIN the song's genre (songs with popularity > 0).
live_items = items.loc[live.index]
popular = (live["pop_rank"] > 0.75).to_numpy()

def subgroups(conds, target, min_size=300, max_depth=2):
    """Exhaustive search over one or two conditions, scored by WRAcc = coverage x (rate - base rate)."""
    base, n_all, out = target.mean(), len(target), []
    for depth in range(1, max_depth + 1):
        for combo in itertools.combinations(conds, depth):
            mask = np.logical_and.reduce([conds[c] for c in combo])
            n = int(mask.sum())
            if n < min_size:
                continue
            rate = target[mask].mean()
            out.append({"subgroup": " AND ".join(combo), "songs": n, "rate %": 100 * rate, "lift": rate / base,
                        "WRAcc": n / n_all * (rate - base)})
    return pd.DataFrame(out).set_index("subgroup")

conds = {c: live_items[c].to_numpy() for c in live_items.columns}
sg = subgroups(conds, popular)
print(f"Base rate: {popular.mean():.1%} of {len(live):,} songs are in their genre's top quarter")
display(sg.sort_values("WRAcc", ascending=False).head(8).round(3))
print("Least often popular within their genre:")
display(sg.sort_values("WRAcc").head(6).round(3))

# For context only (confounded by how the collector sampled genres): share of songs above the overall 75th percentile, by family.
cut75 = live["popularity"].quantile(0.75)
(100 * live.groupby("family")["popularity"].apply(lambda s: (s >= cut75).mean())).round(1).sort_values(ascending=False).rename("% above overall 75th percentile").to_frame().T
```

Output:
```text
Base rate: 25.2% of 76,459 songs are in their genre's top quarter
```

Output:
```text
                                songs  rate %   lift  WRAcc
subgroup                                                   
acousticness=low AND loud       15364  27.239  1.080  0.004
explicit                         6624  29.438  1.167  0.004
loud                            17908  26.698  1.059  0.003
acousticness=low AND explicit    4654  30.812  1.222  0.003
energy=high AND loud            16807  26.685  1.058  0.003
loud AND minor key               6882  28.001  1.110  0.003
danceability=high AND explicit   3003  31.269  1.240  0.002
danceability=high               23933  25.973  1.030  0.002
```

Output:
```text
Least often popular within their genre:
```

Output:
```text
                                    songs  rate %   lift  WRAcc
subgroup                                                       
long (5+ min)                       12234  21.653  0.859 -0.006
instrumental                        14970  22.578  0.895 -0.005
energy=high AND instrumental         6701  19.997  0.793 -0.005
acousticness=low AND instrumental    8579  21.156  0.839 -0.005
energy=high AND long (5+ min)        6623  20.066  0.796 -0.004
acousticness=low AND long (5+ min)   8279  21.609  0.857 -0.004
```

Output:
```text
family                           hip-hop & r&b  mixed   pop  rock & metal  use & mood (non-style)  jazz, blues, soul & funk  classical & ambient  national / regional (non-style)  electronic & dance  folk, country & acoustic  reggae & ska  \
% above overall 75th percentile           55.9   47.1  42.4          27.5                    27.3                      27.0                 26.8                             22.7                22.2                      21.0          20.1   

family                           kids, comedy & stage  latin & brazilian  
% above overall 75th percentile                  10.6                9.9
```
