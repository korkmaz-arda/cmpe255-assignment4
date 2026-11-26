## 5. Data Mining

Fayyad steps 5–7: match each goal to a method, choose algorithms, and run them.

### 5.1 Match goals to methods

**Expected output:** a goal-to-method mapping.

| Goal | Method | Why this method |
|---|---|---|
| G1 What defines a genre | Genre profiles + share of variance between genres (4.2) | Directly answers "which features differ between genres" |
| G2 Data-driven genre map | Hierarchical clustering of the genre profiles, shown on the PCA map (4.3) | A tree shows groupings at every level and can be cut to compare with the human families |
| G3 What goes together | Association rules (Apriori) on the yes/no items, pruned (4.4) | Finds combinations that occur together more than chance, with support, confidence and lift |
| G4 What marks popular songs | Subgroup discovery on "top quarter within genre" (3.3) | Finds plain-language descriptions of song groups where popularity is unusually common or rare |

A classifier that predicts genre from audio was considered and not used. The goal is understanding, not prediction, and with 114 overlapping labels its accuracy would mostly measure the overlap.

### 5.2 Choose algorithms and hypotheses

**Expected output:** the chosen algorithms and parameters, with reasons.

**Choices and parameters:**

- **Clustering.** Ward linkage on the scaled genre profiles: it merges the pair of groups that adds the least spread, giving compact clusters.
  - The number of clusters is the one with the highest *silhouette* between 8 and 14. The silhouette measures how much closer genres are to their own cluster than to the next one.
  - **The 8–14 range is set by the comparison goal**, not by the data: the human map has 9 style families, so the clusters are cut at a similar resolution.
  - Across 4–15 clusters the silhouette is only 0.22–0.27, so the cluster structure is weak; its stability is tested in 6.1.
- **Association rules.** Apriori with minimum support 3% (at least about 2,400 songs), conditions of one or two items, confidence ≥ 0.6 and lift ≥ 1.5 (reasons in 1.2: the conclusion holds for most covered songs, and 50% more often than usual).
  - **Pruning.** A two-condition rule is kept only if its lift is at least 5% higher than that of each one-condition rule with the same conclusion. Otherwise the extra condition adds nothing.
- **Subgroups.** An exhaustive search over one or two conditions, each subgroup covering at least 300 songs. At a 25% rate, 300 songs pin the rate down only to about ±5 points, so small subgroups can show only large effects; 5.3 checks that the top lists don't change with a 1,000-song minimum. They are ranked by WRAcc, the subgroup's share of songs × (its popular rate − the base rate), which balances size against strength. Each subgroup gets a 95% interval and a Bonferroni-corrected test.
- **Hypotheses going in, each with a test.** H1 was first written as "the map will follow the human families"; the numeric criteria were added during review, after a first run had shown an NMI of 0.42. 6.2 judges H1 on both wordings.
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
# The tree, cut at the K clusters (each leaf = one cluster; its members are listed below).
from scipy.cluster.hierarchy import to_tree
_, nodes = to_tree(Z, rd=True)
def leaf_label(i):
    members = nodes[i].pre_order()
    n = len(members)
    return f"C{genre_cluster.iloc[members[0]]} ({n} genre{'s' if n > 1 else ''})"
fig, ax = plt.subplots(figsize=(12, 4))
dendrogram(Z, truncate_mode="lastp", p=K, leaf_label_func=leaf_label, leaf_rotation=45, ax=ax)
ax.set_title(f"Genre tree (Ward linkage), cut at {K} clusters: clusters that join low down sound alike")
plt.tight_layout()
plt.show()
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
<Figure size 1200x400 with 1 Axes>
```

```python
# Name each cluster after its two most distinctive features (mean of its genres' scaled profiles), plus the
# feature that best separates it from its nearest cluster, so that similar clusters get different names.
cluster_profile = z.groupby(genre_cluster).mean()
short = lambda f: f.replace("log_minutes", "length")
def describe(c):
    prof = cluster_profile.loc[c]
    top = prof.reindex(prof.abs().sort_values(ascending=False).index[:2])
    base = " & ".join(("high " if v > 0 else "low ") + short(f) for f, v in top.items())
    sib = ((cluster_profile.drop(c) - prof) ** 2).sum(axis=1).idxmin()
    diff = prof - cluster_profile.loc[sib]
    f = diff.abs().idxmax()
    return f"{base}; vs C{sib}: {'more' if diff[f] > 0 else 'less'} {short(f)}"
cluster_name = {c: f"C{c}: {describe(c)}" for c in cluster_profile.index}
for c, members in genre_cluster.groupby(genre_cluster):
    print(f"{cluster_name[c]} ({len(members)} genre{'s' if len(members) > 1 else ''}): {', '.join(members.index)}")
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
for c in genre_cluster.value_counts()[lambda v: v == 1].index:
    g = genre_cluster.index[genre_cluster == c][0]
    print(f"One-genre cluster C{c}: {g}; most extreme features (scaled):", z.loc[g].reindex(z.loc[g].abs().sort_values(ascending=False).index[:3]).round(1).to_dict())
```

Output:
```text
C1: low loudness & high instrumentalness; vs C3: less loudness (5 genres): ambient, classical, new-age, piano, sleep
C2: high instrumentalness & high length; vs C3: less acousticness (4 genres): chicago-house, detroit-techno, minimal-techno, techno
C3: high instrumentalness & low loudness; vs C1: more loudness (4 genres): guitar, idm, iranian, study
C4: low acousticness & high energy; vs C7: less danceability (34 genres): alt-rock, alternative, anime, black-metal, breakbeat, club, death-metal, drum-and-bass, dub, dubstep, electronic, garage, goth, groove, grunge, happy, hard-rock, hardcore, hardstyle, heavy-metal, industrial, j-idol, j-pop, j-rock, metal, metalcore, party, power-pop, progressive-house, punk, punk-rock, rock, ska, trance
C5: low length & low danceability; vs C4: more instrumentalness (1 genre): grindcore
C6: high valence & high acousticness; vs C7: more acousticness (6 genres): forro, pagode, rockabilly, salsa, samba, sertanejo
C7: high danceability & low acousticness; vs C4: more danceability (19 genres): afrobeat, dance, dancehall, deep-house, disco, edm, electro, funk, hip-hop, house, j-dance, k-pop, kids, latin, latino, reggae, reggaeton, spanish, synth-pop
C8: low instrumentalness & low speechiness; vs C10: less acousticness (29 genres): acoustic, blues, brazil, british, cantopop, country, emo, folk, french, german, gospel, indian, indie, indie-pop, malay, mandopop, mpb, pop, pop-film, psych-rock, r-n-b, show-tunes, singer-songwriter, songwriter, soul, swedish, trip-hop, turkish, world-music
C9: high acousticness & low energy; vs C10: less danceability (3 genres): disney, opera, romance
C10: high acousticness & low energy; vs C8: more acousticness (8 genres): bluegrass, children, chill, honky-tonk, jazz, rock-n-roll, sad, tango
C11: high speechiness & high liveness; vs C6: more speechiness (1 genre): comedy
```

Output:
```text
[Figure output: the image itself is not shown to the reviewer]
<Figure size 1200x800 with 1 Axes>
```

Output:
```text
Comedy: speechiness 0.51 (median genre 0.05), liveness 0.74; next-highest speechiness: ['j-dance', 'dancehall', 'grindcore']
One-genre cluster C11: comedy; most extreme features (scaled): {'speechiness': 5.0, 'liveness': 2.8, 'acousticness': 1.5}
One-genre cluster C5: grindcore; most extreme features (scaled): {'log_minutes': -1.8, 'danceability': -1.8, 'instrumentalness': 1.7}
```

**What the clustering found.**

- **11 clusters.** Their silhouette (0.267) is the highest between 8 and 14, with 10 clusters a close second (0.262). 6.1 finds both equally stable.
- **Two clusters hold one genre each.** Grindcore (C5) has very short, undanceable tracks. Comedy (C11) is speech recorded live.
- **One large loud, electric cluster** (C4, 34 genres) and a danceable one (C7, 19 genres). The four techno and Chicago-house genres form their own instrumental, long-track cluster (C2).
- **Names that tell siblings apart.** Each name gives the two features that set the cluster apart from all genres, then the feature that separates it from its nearest cluster. For example, C9 (Disney, opera, romance) and C10 (bluegrass, jazz, tango and others) are both acoustic and calm, but C9 is less danceable.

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
middle = rules[[r.split(" => ")[1] not in INTENSITY for r in rules.index]]
print(f"Rules after pruning: {len(rules)}. With an intensity item on either side: {len(rules) - len(cross)}; "
      f"linking other dimensions only: {len(cross)}; with a conclusion that is not an intensity item: {len(middle)}")
print("Strongest rules overall (mostly one 'intensity' dimension seen from different angles):")
display(rules.sort_values("lift", ascending=False).head(6).round(3))
print("Rules linking OTHER dimensions:")
display(cross.sort_values("lift", ascending=False).head(10).round(3))
# Robustness: do the cross-dimension rules survive if the 0-1 features are cut at the data's own thirds instead?
rules_t = mine_rules(make_items(tracks, bands="terciles"))
print(f"Cross-dimension rules also found with tercile cut points: {sum(r in rules_t.index for r in cross.index)} of {len(cross)}; "
      f"not found: {[r for r in cross.index if r not in rules_t.index]}")
```

Output:
```text
Rules after pruning: 42. With an intensity item on either side: 38; linking other dimensions only: 4; with a conclusion that is not an intensity item: 18
Strongest rules overall (mostly one 'intensity' dimension seen from different angles):
```

Output:
```text
                                             support  confidence   lift
rule                                                                   
energy=low & instrumental => quiet             0.052       0.815  8.298
danceability=low & energy=low => quiet         0.033       0.753  7.667
instrumental & likely acoustic => quiet        0.051       0.730  7.435
danceability=low & likely acoustic => quiet    0.032       0.673  6.845
energy=low & valence=low => quiet              0.060       0.618  6.289
likely acoustic & quiet => energy=low          0.070       0.902  6.039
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
danceability=low & slow => valence=low            0.031       0.888  2.511
danceability=low => valence=low                   0.091       0.797  2.253
instrumental => valence=low                       0.124       0.629  1.778
```

Output:
```text
Cross-dimension rules also found with tercile cut points: 3 of 4; not found: ['danceability=low => valence=low']
```

**What the rules found.** 42 rules survive pruning.

- **38 involve an intensity item,** as expected (H2). The strongest, such as "low energy and instrumental → quiet" (lift 8.3), restate one dimension from different angles.
- **18 have a conclusion that is not an intensity item**, for example a conclusion about valence or vocals.
- **Four link other dimensions only, and all conclude "low valence":** low danceability (80% confidence, lift 2.25), instrumental (63%, lift 1.78), and two combinations of these with each other or with slow tempo (89–90%).
- **Robustness.** With the data's own thirds as cut points, 3 of the 4 are found again. The one that isn't is the single-condition "low danceability → low valence", because its "low" band moves with the new cut points; its two-condition versions are found.
- **The non-obvious one:** instrumental tracks are scored low in valence more often than vocal ones. That matters for "focus" playlists built from instrumentals (7.1).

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
            k = int(target[mask].sum())
            test = binomtest(k, n, base)
            ci = test.proportion_ci()
            out.append({"subgroup": " AND ".join(combo), "songs": n, "rate %": 100 * k / n, "95% CI %": f"{100 * ci.low:.1f}-{100 * ci.high:.1f}",
                        "lift": k / n / base, "WRAcc": n / n_all * (k / n - base), "p": test.pvalue})
    res = pd.DataFrame(out).set_index("subgroup")
    res["significant (Bonferroni)"] = res["p"] * len(res) < 0.05      # corrected for the number of subgroups tested
    res["audio only"] = ~res.index.str.contains("explicit")           # 'explicit' is a lyrics flag, not sound
    return res.drop(columns="p")

conds = {c: live_items[c].to_numpy() for c in live_items.columns}
sg = subgroups(conds, popular)
print(f"Base rate: {popular.mean():.1%} of {len(live):,} songs are in their genre's top quarter; {len(sg)} subgroups tested, "
      f"{sg['significant (Bonferroni)'].sum()} significant after correction")
display(sg.sort_values("WRAcc", ascending=False).head(8).round(3))
print("Least often popular within their genre:")
display(sg.sort_values("WRAcc").head(6).round(3))
big = sg[sg["songs"] >= 1000]
for label, asc in [("top", False), ("bottom", True)]:
    a_, b_ = set(sg.sort_values("WRAcc", ascending=asc).head(8).index), set(big.sort_values("WRAcc", ascending=asc).head(8).index)
    print(f"With at least 1,000 songs per subgroup, {len(a_ & b_)} of the {label} 8 stay in the {label} 8")
print(f"Largest lift among audio-only subgroups: {sg.loc[sg['audio only'], 'lift'].max():.2f}; smallest: {sg.loc[sg['audio only'], 'lift'].min():.2f}")

# For context only (confounded by how the collector sampled genres): share of songs above the overall 75th percentile, by family.
cut75 = live["popularity"].quantile(0.75)
(100 * live.groupby("family")["popularity"].apply(lambda s: (s >= cut75).mean())).round(1).sort_values(ascending=False).rename("% above overall 75th percentile").to_frame()
```

Output:
```text
Base rate: 22.1% of 76,459 songs are in their genre's top quarter; 154 subgroups tested, 47 significant after correction
```

Output:
```text
                                       songs  rate %   95% CI %   lift  WRAcc  significant (Bonferroni)  audio only
subgroup                                                                                                           
likely electric AND loud               15365  24.387  23.7-25.1  1.102  0.005                      True        True
explicit                                6624  27.174  26.1-28.3  1.227  0.004                      True       False
loud                                   17907  23.762  23.1-24.4  1.073  0.004                      True        True
likely electric AND explicit            4654  28.277  27.0-29.6  1.277  0.004                      True       False
energy=high AND loud                   16806  23.724  23.1-24.4  1.072  0.003                      True        True
danceability=high                      23934  23.134  22.6-23.7  1.045  0.003                      True        True
danceability=high AND likely electric  15707  23.486  22.8-24.2  1.061  0.003                      True        True
danceability=high AND explicit          3003  29.104  27.5-30.8  1.315  0.003                      True       False
```

Output:
```text
Least often popular within their genre:
```

Output:
```text
                                   songs  rate %   95% CI %   lift  WRAcc  significant (Bonferroni)  audio only
subgroup                                                                                                       
long (5+ min)                      12233  18.164  17.5-18.9  0.820 -0.006                      True        True
energy=high AND long (5+ min)       6622  16.611  15.7-17.5  0.750 -0.005                      True        True
likely electric AND long (5+ min)   8278  17.939  17.1-18.8  0.810 -0.005                      True        True
energy=high AND instrumental        6700  17.567  16.7-18.5  0.794 -0.004                      True        True
likely electric AND instrumental    8578  18.652  17.8-19.5  0.843 -0.004                      True        True
instrumental AND long (5+ min)      4561  16.334  15.3-17.4  0.738 -0.003                      True        True
```

Output:
```text
With at least 1,000 songs per subgroup, 8 of the top 8 stay in the top 8
With at least 1,000 songs per subgroup, 8 of the bottom 8 stay in the bottom 8
Largest lift among audio-only subgroups: 1.17; smallest: 0.30
```

Output:
```text
                                  % above overall 75th percentile
family                                                           
hip-hop & r&b                                                55.9
mixed                                                        46.8
pop                                                          42.4
rock & metal                                                 27.5
use & mood (non-style)                                       27.3
classical & ambient                                          26.8
national / regional (non-style)                              24.9
electronic & dance                                           22.2
jazz, blues, soul & funk                                     21.2
folk, country & acoustic                                     21.0
reggae & ska                                                 20.1
kids, comedy & stage (non-style)                             10.6
latin & brazilian                                             9.8
```

**What the subgroups found.** The base rate is 22.1% (3.3). 154 subgroups were tested, and 47 remain significant after the Bonferroni correction, but the effects are small.

- **More often popular:** loud, electric songs (lift 1.10) and explicit songs (1.23), especially explicit songs that are also electric, loud or danceable (1.28–1.31). *Explicit* is a lyrics flag, not a sound; the audio-only subgroups reach at most 1.17.
- **Less often popular:** long tracks (0.82), and long or instrumental tracks that are also energetic or electric (0.74–0.84).
- **A small but strong effect:** live recordings are rarely popular within their genre (lift 0.3–0.6, in groups of 300–1,200 songs). They are too small to rank high on WRAcc, so 6.1 checks "live" on held-out artists too.
- **Stable lists.** With a 1,000-song minimum, all of the top 8 and bottom 8 stay the same.
- **The family table** shows much bigger differences (hip-hop 56% above the overall 75th percentile, Latin 10%). Those reflect how the collector sampled genres (2.2) and are not claimed as knowledge.

The hypothesis checks below summarise H1–H3 against these outputs.

```python
# The hypotheses of 5.2, checked against the outputs above (6.1 adds stability and held-out checks).
fam = pd.Series(z.index.map(family_of), index=z.index)
style = ~fam.isin(NON_STYLE)
single = genre_cluster.map(genre_cluster.value_counts()) == 1
nmi = lambda m: normalized_mutual_info_score(fam[m], genre_cluster[m])
print(f"H1 (NMI with the human families about 0.5): all labels {nmi(fam.notna()):.2f}; style families only {nmi(style):.2f}; "
      f"style only, without one-genre clusters {nmi(style & ~single):.2f}")
print(f"H2 (more than half the rules involve intensity items): {len(rules) - len(cross)} of {len(rules)}")
print(f"H3 (no subgroup with lift above 1.5): largest lift {sg['lift'].max():.2f} (audio-only {sg.loc[sg['audio only'], 'lift'].max():.2f})")
```

Output:
```text
H1 (NMI with the human families about 0.5): all labels 0.40; style families only 0.40; style only, without one-genre clusters 0.40
H2 (more than half the rules involve intensity items): 38 of 42
H3 (no subgroup with lift above 1.5): largest lift 1.44 (audio-only 1.17)
```
