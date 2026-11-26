## 7. Using the Discovered Knowledge

Fayyad step 9: put the knowledge to use, document it, and resolve conflicts with earlier beliefs.

### 7.1 Knowledge explorer

**Expected output:** the knowledge incorporated into a tool.

```python
# Export what the explorer app needs. KDD_DIR is the notebook's folder (kdd/; in Colab, the working folder),
# and the app reads its files from its own folder, so `streamlit run kdd/app/explorer.py` works from the repository root.
KDD_DIR = Path.cwd()
OUT = KDD_DIR / "app"
OUT.mkdir(exist_ok=True)
export = profiles.join(coords).join(genre_cluster).assign(
    cluster_name=lambda t: t["cluster"].map(cluster_name), family=lambda t: t.index.map(family_of),
    stability=stay, neighbours=lambda t: t.index.map(lambda g: ", ".join(nn[g])))
export.to_csv(OUT / "genres.csv")
rules_out = rules.join(held[["lift B", "holds in B"]], how="left")
assert rules_out["lift B"].notna().any(), "held-out columns joined"
rules_out.reset_index().to_csv(OUT / "rules.csv", index=False)
sg.reset_index().merge(subgroup_check[["lift B", "holds"]].reset_index(), on="subgroup", how="left").to_csv(OUT / "subgroups.csv", index=False)
print("Saved", [p.name for p in sorted(OUT.glob("*.csv"))], f"- rules with a held-out check: {rules_out['lift B'].notna().sum()} of {len(rules_out)}")
print("What the 'Characteristics that go together' page lists for the cross-dimension rules:")
display(rules_out.loc[cross.index].round(2))
print("What the 'What popular songs look like' page lists first:")
pd.read_csv(OUT / "subgroups.csv").sort_values("WRAcc", ascending=False).head(4).round(3)
```

Output:
```text
Saved ['genres.csv', 'rules.csv', 'subgroups.csv'] - rules with a held-out check: 37 of 42
What the 'Characteristics that go together' page lists for the cross-dimension rules:
```

Output:
```text
                                                support  confidence  lift  lift B holds in B
rule                                                                                        
danceability=low => valence=low                    0.09        0.80  2.25    2.30       True
instrumental => valence=low                        0.12        0.63  1.78    1.79       True
danceability=low & instrumental => valence=low     0.05        0.90  2.55    2.57       True
danceability=low & slow => valence=low             0.03        0.89  2.51    2.53       True
```

Output:
```text
What the 'What popular songs look like' page lists first:
```

Output:
```text
                         subgroup  songs  rate %   95% CI %   lift  WRAcc  significant (Bonferroni)  audio only  lift B  holds
97       likely electric AND loud  15365  24.387  23.7-25.1  1.102  0.005                      True        True   1.101  False
16                       explicit   6624  27.174  26.1-28.3  1.227  0.004                      True       False   1.296   True
11                           loud  17907  23.762  23.1-24.4  1.073  0.004                      True        True   1.062  False
102  likely electric AND explicit   4654  28.277  27.0-29.6  1.277  0.004                      True       False   1.345   True
```

**The knowledge explorer.** [`app/explorer.py`](app/explorer.py) is a small Streamlit app that reads the three exported files. It finds them relative to its own folder, so it runs from anywhere. It has three pages:

- **Genre map:** pick a genre to see its cluster and human family, its nearest-sounding genres, how stable its placement is, and its profile against a typical genre.
- **Characteristics that go together:** the rules, with a lift filter and the held-out check. The first table above is what it shows for the cross-dimension rules.
- **What popular songs look like:** the subgroups, with their intervals and held-out result. The second table above shows its first rows.

Run it from the repository root with `pip install streamlit matplotlib pandas`, then `streamlit run kdd/app/explorer.py`. A screenshot of its genre page is below.

![The explorer's genre map page](app/screenshot_genre_map.png)

**How the knowledge can be used:**

- **A playlist editor building "sounds like" sets** should use the map's neighbours and clusters, not genre labels. For example, techno tracks belong apart from EDM and house. Unstable genres (emo, ska, party) are better treated as bridges than as members.
- **A product team designing "mood" playlists** can rely on the replicated rules. 63% of instrumental tracks are low in valence (lift 1.78, 1.79 on held-out artists), so a "focus" playlist built from instrumentals will tend to sound sombre unless valence is filtered for.
- **A curator** should not expect sound to predict popularity within a genre. The consistent markers are small: long tracks, energetic instrumentals, energetic long tracks and live recordings are less often popular. These are associations within genre, not recipes for popularity. Genre-level popularity figures from this dataset reflect the collection, not the audience.

### 7.2 Documentation

**Expected output:** a summary of the discovered knowledge and its limits.

**Summary of the discovered knowledge.** The section with the evidence is given in brackets. All figures are from this run; some differ slightly from earlier drafts because the families were corrected (6.2, loop-backs).

1. **What separates genres** (4.2): mainly acoustic vs electric sound, energy and loudness (45–49% of their variation lies between genres), vocals vs instrumental, and danceability. Tempo (8%) and liveness (15%) separate them little.
2. **The sound map** (5.3a, 6.1): it groups the 114 labels into 11 clusters that only loosely match the human families (NMI 0.40, where 0 = unrelated and 1 = identical). It is moderately stable (ARI 0.56, where 1 = the same clustering every time).
   - Loud, electric music merges across rock, metal and much of electronic dance (drum and bass, dubstep, hardstyle, trance).
   - Techno stands apart, and EDM and house sit with the danceable genres.
   - Use labels (such as sleep) and country labels (such as swedish) don't describe a sound.
3. **What goes together** (5.3b, 6.1): 80% of low-danceability tracks are low in valence (lift 2.25; 2.30 on held-out artists), and so are 63% of instrumental tracks (lift 1.78; 1.79 held out). *Held-out artists* are artists not used to find the rule. The instrumental rule and the two-condition versions also hold with different cut points.
4. **Popularity within a genre** (5.3c, 6.1): little explained by sound. Long tracks, energetic instrumentals, energetic long tracks and live recordings are less often in their genre's top quarter (lift 0.63–0.82 on held-out artists, where 1 = the 22% base rate). Explicit lyrics raise the chance (lift 1.30, i.e. 30% more often), but that isn't sound.

**Conflicts with prior beliefs, and how they were resolved:**

- **Our hypothesis H1** (moderate agreement with the human families, NMI about 0.5) **was wrong**: NMI is 0.40. Audio features group music more by intensity than by tradition. We keep the human map as a description of how people *talk* about music, and the clusters as a description of how it *sounds*. The explorer shows both side by side.
- **Our expectation that tempo would mark genres** (1.2) **didn't hold.** 92% of its variation lies within genres (4.2), and octave errors, which are rare (1.2%), don't explain that.
- **Our family map put "electronic & dance" together.** In sound, techno separates from EDM and house, so the explorer shows techno's neighbours explicitly.

**Limits:**

- **The features are Spotify model estimates,** so relationships between them may partly be artefacts of the model.
- **Each genre is a 1,000-track search sample** from 2022, not a random sample of the genre.
- **Labels overlap.**
- **Popularity is a single snapshot,** and differences between genres reflect the collection.
- **The clusters are only moderately stable,** and some genres move between them: emo stays with its cluster-mates in 16% of resamples, ska and party in 31% (6.1).
- **Single-genre "surprises" can't be tested** with three neighbours (6.1).
