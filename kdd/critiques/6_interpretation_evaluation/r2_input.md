## 6. Interpretation / Evaluation

Fayyad step 8: are the patterns valid, stable and new? What do they mean?

### 6.1 Evaluate patterns

**Expected output:** cluster validity and stability; rule and subgroup checks on held-out data.

```python
# Stability: rebuild every genre profile from a bootstrap sample of its tracks, recluster at K = 10-13, and compare
# with the clustering at the same K on the full data (adjusted Rand index: 1 = identical, 0 = chance).
rng = np.random.default_rng(SEED)
groups = {g: capped.loc[clean["track_genre"] == g, FEATURES].to_numpy() for g in z.index}
fills = profiles.loc[z.index].to_numpy()
stab = {k: [] for k in range(10, 14)}
together = np.zeros((len(z), len(z)))
full = {k: fcluster(Z, k, criterion="maxclust") for k in stab}
for _ in range(100):
    boot = np.array([np.nanmedian(groups[g][rng.integers(0, len(groups[g]), len(groups[g]))], axis=0) for g in z.index])
    boot = np.where(np.isnan(boot), fills, boot)
    Zb = linkage(scaler.transform(pd.DataFrame(boot, columns=FEATURES)), "ward")
    for k in stab:
        lab = fcluster(Zb, k, criterion="maxclust")
        stab[k].append(adjusted_rand_score(full[k], lab))
        if k == K:
            together += (lab[:, None] == lab[None, :])
together /= 100
display(pd.DataFrame({k: {"median ARI": np.median(v), "5th pct": np.percentile(v, 5), "95th pct": np.percentile(v, 95)} for k, v in stab.items()}).T.round(2))
same = genre_cluster.to_numpy()[:, None] == genre_cluster.to_numpy()[None, :]
stay = pd.Series((together * same).sum(axis=1) / same.sum(axis=1), index=z.index)
print("Least stable genres (share of resamples they stay with their cluster-mates):", stay.nsmallest(6).round(2).to_dict())
```

Output:
```text
    median ARI  5th pct  95th pct
10        0.56     0.44      0.68
11        0.56     0.45      0.69
12        0.51     0.40      0.69
13        0.46     0.40      0.60
```

Output:
```text
Least stable genres (share of resamples they stay with their cluster-mates): {'emo': 0.16, 'ska': 0.31, 'party': 0.31, 'black-metal': 0.31, 'breakbeat': 0.36, 'trance': 0.36}
```

```python
# Does the data-driven map agree with the human families (1.1)? All labels, and style families only.
fam = pd.Series(z.index.map(family_of), index=z.index)
style = ~fam.isin(NON_STYLE)
print(f"Agreement with human families, all 114 labels: ARI {adjusted_rand_score(fam, genre_cluster):.2f}, NMI {normalized_mutual_info_score(fam, genre_cluster):.2f}")
print(f"Style families only ({style.sum()} labels): ARI {adjusted_rand_score(fam[style], genre_cluster[style]):.2f}, "
      f"NMI {normalized_mutual_info_score(fam[style], genre_cluster[style]):.2f}")
display(pd.crosstab(fam.rename("human family"), genre_cluster.map(lambda c: f"C{c}").rename("cluster")))

# Surprises: style genres whose 3 nearest genres (by profile) all come from other families, where that is unlikely
# by chance given the family's size (checked by shuffling the family labels 500 times).
from sklearn.metrics import pairwise_distances
D = pd.DataFrame(pairwise_distances(z), index=z.index, columns=z.index)
nn = {g: D.loc[g].drop(g).nsmallest(3).index.tolist() for g in z.index}
same_family_nn = pd.Series({g: sum(family_of[n] == family_of[g] for n in ns) for g, ns in nn.items()})
pos = {g: i for i, g in enumerate(z.index)}
fam_arr = fam.to_numpy()
zero_by_chance = np.zeros(len(z))
for i in range(500):
    shuffled = np.random.default_rng(i).permutation(fam_arr)
    zero_by_chance += np.array([sum(shuffled[pos[n]] == shuffled[pos[g]] for n in nn[g]) == 0 for g in z.index])
p_zero = pd.Series(zero_by_chance / 500, index=z.index)
surprise = same_family_nn[(same_family_nn == 0) & style & (p_zero < 0.6)]
print(f"Style genres whose 3 nearest genres all come from other families, where chance alone would give that < 60% of the time ({len(surprise)}):")
for g in surprise.index:
    print(f"  {g} ({family_of[g]}; chance {p_zero[g]:.2f}) -> {', '.join(f'{n} ({family_of[n]})' for n in nn[g])}")
```

Output:
```text
Agreement with human families, all 114 labels: ARI 0.16, NMI 0.39
Style families only (96 labels): ARI 0.18, NMI 0.40
```

Output:
```text
cluster                          C1  C10  C11  C2  C3  C4  C5  C6  C7  C8  C9
human family                                                                 
classical & ambient               4    0    0   0   0   0   0   0   0   0   1
electronic & dance                0    0    0   4   1   9   0   0   6   1   0
folk, country & acoustic          0    2    0   0   1   0   0   0   0   5   0
hip-hop & r&b                     0    0    0   0   0   0   0   0   1   1   0
jazz, blues, soul & funk          0    1    0   0   0   1   0   0   2   3   0
kids, comedy & stage              0    1    1   0   0   0   0   0   1   1   1
latin & brazilian                 0    1    0   0   0   0   0   5   3   2   0
national / regional (non-style)   0    0    0   0   1   0   0   0   2   8   0
pop                               0    0    0   0   0   4   0   0   2   5   0
reggae & ska                      0    0    0   0   0   2   0   0   2   0   0
rock & metal                      0    1    0   0   0  16   1   1   0   3   0
use & mood (non-style)            1    2    0   0   1   2   0   0   0   0   1
```

Output:
```text
Style genres whose 3 nearest genres all come from other families, where chance alone would give that < 60% of the time (0):
```

```python
# Rules and subgroups on held-out data. Split SONGS in half by artist (one artist's songs stay together);
# mine on half A, check on half B. Item thresholds are fixed (4.4), not fitted, so nothing is learned from half B.
from sklearn.model_selection import GroupShuffleSplit
first_artist = tracks["artists"].str.split(";").str[0]
a_idx, b_idx = next(GroupShuffleSplit(n_splits=1, test_size=0.5, random_state=SEED).split(tracks, groups=first_artist))
A, B = tracks.index[a_idx], tracks.index[b_idx]

def check_rule(rule, rows):
    """Support, confidence and lift of a rule on the given songs."""
    conditions, conclusion = rule.split(" => ")
    matched = items.loc[rows, conditions.split(" & ")].all(axis=1)
    confidence = items.loc[rows][matched][conclusion].mean()
    return {"support B": matched.mean(), "confidence B": confidence, "lift B": confidence / items.loc[rows, conclusion].mean()}

rules_A = mine_rules(items.loc[A])
held = pd.DataFrame({r: {"lift A": rules_A.loc[r, "lift"], **check_rule(r, B)} for r in rules_A.index}).T
held["holds in B"] = (held["confidence B"] >= 0.6) & (held["lift B"] >= 1.5)
print(f"Rules mined on half A: {len(held)}; meeting both thresholds on half B: {held['holds in B'].mean():.0%}; "
      f"median lift A {held['lift A'].median():.2f} vs B {held['lift B'].median():.2f}")
print("Cross-dimension rules on half B:")
display(held[[is_cross(r) for r in held.index]].sort_values("lift A", ascending=False).head(8).round(3))

inA, inB = live.index.isin(A), live.index.isin(B)
sgA = subgroups({c: v[inA] for c, v in conds.items()}, popular[inA])
check_list = list(sgA.sort_values("WRAcc", ascending=False).head(8).index) + list(sgA.sort_values("WRAcc").head(5).index)
base_B = popular[inB].mean()
rows = []
for s in check_list:
    m = np.logical_and.reduce([conds[c][inB] for c in s.split(" AND ")])
    k, n = int(popular[inB][m].sum()), int(m.sum())
    ci = binomtest(k, n).proportion_ci()
    lift_b = (k / n) / base_B
    rows.append({"subgroup": s, "lift A": sgA.loc[s, "lift"], "songs B": n, "rate B %": 100 * k / n, "lift B": lift_b,
                 "95% CI of rate B": f"{100 * ci.low:.1f}-{100 * ci.high:.1f}",
                 "holds": (lift_b >= 1.2 and ci.low > base_B) or (lift_b <= 1 / 1.2 and ci.high < base_B)})
print(f"Base rate in half B: {100 * base_B:.1f}%. Pass rule: lift >= 1.2 (or <= 0.83) in B, with the 95% interval excluding the base rate.")
subgroup_check = pd.DataFrame(rows).set_index("subgroup")
subgroup_check.round(2)
```

Output:
```text
Rules mined on half A: 38; meeting both thresholds on half B: 100%; median lift A 2.58 vs B 2.63
Cross-dimension rules on half B:
```

Output:
```text
                                                lift A  support B  confidence B  lift B  holds in B
danceability=low & instrumental => valence=low   2.533      0.055         0.900   2.575        True
danceability=low & slow => valence=low           2.487      0.036         0.886   2.535        True
danceability=low => valence=low                  2.200      0.115         0.805   2.301        True
instrumental & long (5+ min) => valence=low      1.931      0.058         0.628   1.797        True
instrumental => valence=low                      1.770      0.202         0.625   1.787        True
```

Output:
```text
Base rate in half B: 24.4%. Pass rule: lift >= 1.2 (or <= 0.83) in B, with the 95% interval excluding the base rate.
```

Output:
```text
                                    lift A  songs B  rate B %  lift B 95% CI of rate B  holds
subgroup                                                                                     
acousticness=low AND loud             1.07     7671     26.41    1.08        25.4-27.4  False
loud                                  1.06     9022     25.69    1.05        24.8-26.6  False
energy=high AND loud                  1.05     8428     25.90    1.06        25.0-26.9  False
acousticness=low AND explicit         1.15     2380     31.55    1.29        29.7-33.5   True
energy=high AND explicit              1.16     2099     28.30    1.16        26.4-30.3  False
danceability=high                     1.02    12349     25.23    1.03        24.5-26.0  False
explicit                              1.09     3406     30.42    1.25        28.9-32.0   True
danceability=high AND valence=high    1.05     5499     24.64    1.01        23.5-25.8  False
long (5+ min)                         0.87     6184     20.70    0.85        19.7-21.7  False
energy=high AND instrumental          0.77     3513     19.87    0.81        18.6-21.2   True
acousticness=low AND instrumental     0.84     4549     20.40    0.84        19.2-21.6  False
energy=high AND long (5+ min)         0.81     3348     19.09    0.78        17.8-20.5   True
acousticness=low AND long (5+ min)    0.85     4180     20.91    0.86        19.7-22.2  False
```

**Validity and stability.**

- **Clusters are moderately stable, not firm.** Rebuilding every genre profile from a resample of its tracks and reclustering 100 times gives a median adjusted Rand index (ARI) of 0.56 against the original clustering at 10 or 11 clusters. ARI is 1 for identical clusterings and 0 for chance. Stability falls at 12–13 clusters (0.51, 0.46), which supports the coarser cut. Some genres move often: emo stays with its cluster-mates in only 16% of resamples, and ska, party and black metal in 31%. Their placement shouldn't be read into.
- **Agreement with the human families is low.** ARI is 0.16 and NMI 0.39, and the same holds when only the style families are compared (ARI 0.18, NMI 0.40). NMI (normalised mutual information) is 0 for unrelated groupings and 1 for identical ones. The crosstab shows where they meet and where they don't:
  - **Where they agree:** classical & ambient forms its own cluster (4 of 5 genres in C1), and five Latin & Brazilian genres form C6.
  - **Where they don't:** rock & metal (16 genres) merges with half of electronic & dance (9) and part of pop (4) in one loud, electric cluster (C4).
- **No single genre is a proven outlier.** The test asks whether a genre's three nearest neighbours all come from other families more often than chance would explain, given its family's size. No style genre passes. Single-genre "surprises", such as anime sounding like rock, are therefore anecdotes, not established findings.
- **Rules are reliable.** Mined on one half of the artists and checked on the other, all 38 rules met both thresholds again (median lift 2.58 on the first half, 2.63 on the second). That shows reliability, not novelty: with tens of thousands of songs, correlations between features replicate easily.
- **Popularity subgroups: only a few hold.** Pass rule: lift ≥ 1.2 (or ≤ 0.83) on the held-out half, with the 95% interval excluding the base rate. Four of the 13 checked pass:
  - explicit songs (lift 1.25) and explicit, non-acoustic songs (1.29);
  - energetic instrumentals (0.81) and energetic long tracks (0.78).

  Long tracks overall are consistently below the base rate (0.85), but just miss the 0.83 bar.

### 6.2 Interpret patterns

**Expected output:** plain-language interpretation, comparison with prior knowledge, new versus obvious findings, and possible loop-backs.

**What the patterns mean, and what is new.** Each finding cites its evidence.

1. **Genres are defined mostly by four dimensions** (4.2): acoustic vs electric, energy and loudness, vocal vs instrumental, and danceability. *Not* by tempo or liveness (only 8% and 15% of their variation lies between genres), and tempo estimation errors don't explain that (1.2% of tracks). **New for many readers:** tempo is a weak genre marker overall. It separates only a few fast electronic genres.

2. **The sound map matches the labels only loosely** (6.1: NMI 0.39). The clear agreements are classical and ambient, Latin dance styles, and techno, which stands apart from the rest of electronic music in its own instrumental, long-track cluster (C2). The clear disagreement is that rock, metal, most electronic dance and part of pop merge into one loud, electric cluster (C4). By audio features, "loud and electric" matters more than the tradition a genre comes from. Single-genre oddities (anime with rock, children's music with rock-n-roll in C10) are visible, but not beyond chance once family size is accounted for (6.1). Near-identical labels (songwriter / singer-songwriter, reggae / reggaeton) sit together by construction (2.2), which is not a discovery. "Happy" and "Iranian" behave as market or use labels, not sounds (4.2). **Useful for playlist editors:** a genre label is a weak guide to how a track sounds.

3. **What goes together** (5.3, 6.1):
   - **Expected (H2 confirmed).** 38 of the 42 pruned rules involve the intensity items, for example quiet ↔ low energy ↔ acoustic, with lift up to 8.3.
   - **Linking other dimensions.** Four rules do: **tracks you can't dance to are mostly low in valence** (80%, 2.3 times the usual rate), and **instrumental tracks are too** (63%, 1.8 times). Both hold on held-out artists, and 3 of the 4 also hold with different cut points.
   - **A caution.** Danceability, valence and instrumentalness are all Spotify model outputs, so part of this link may come from how the features are built (1.1).

4. **What marks popular songs within their genre** (5.3, 6.1):
   - Effects are small (H3 confirmed: no lift above 1.3).
   - **Explicit songs** are in their genre's top quarter more often (lift 1.25 on held-out artists).
   - **Energetic instrumentals and energetic long tracks** are there less often (0.78–0.81).
   - These are associations, not recipes. Explicit songs cluster in hip-hop and pop, and the comparison within genre only partly removes that.
   - The family table in 5.3 shows much bigger differences, such as hip-hop 56% against Latin 10% above the overall 75th percentile, but those mostly reflect how the collector sampled genres (2.2). They are not claimed as knowledge.

**The hypotheses:**

- **H1 (moderate agreement, NMI about 0.5): not supported.** Agreement is lower (0.39–0.40).
- **H2 (intensity dominates the rules): supported.** 38 of 42 rules.
- **H3 (sound matters little for popularity within genre): supported.**

**Loop-backs made during the process:**

- **Back to step 3, popularity zeros.** A first analysis treated every popularity-0 row as unpopular. Finding idle copies of played songs led to the song-level table.
- **Back to step 3, duplicates and genre.** A first version kept each track's first-listed genre, an arbitrary choice. Songs now carry all their genres, with a "mixed" family when those differ.
- **Back to step 5, number of clusters.** The first cut chose 5 clusters, one of which held 60 or more genres; the search was then limited to the resolution of the goal.
- **Back to step 5, popularity.** Popularity was first compared across all songs. Because of the sampling bias it is now compared within genre.

**Loop-backs this evaluation suggests:**

- **Remove non-music labels before clustering.** Comedy is a cluster of one, because it is speech.
- **Merge near-identical labels.**
- **Test whether the unstable genres** (emo, ska, party) are better treated as bridges between clusters.
