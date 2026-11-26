## 7. Using the Discovered Knowledge

Fayyad step 9: put the knowledge to use, document it, and resolve conflicts with earlier beliefs.

### 7.1 Knowledge explorer

**Expected output:** the knowledge incorporated into a tool.

```python
# Export what the explorer app needs. KDD_DIR is the notebook's folder (kdd/; in Colab, the working folder),
# and the app reads its files from its own folder, so `streamlit run kdd/app/explorer.py` works from the repository root.
KDD_DIR = next((p for p in [Path.cwd(), Path.cwd() / "kdd"] if (p / "kdd_spotify_tracks.ipynb").exists()), Path.cwd())
OUT = KDD_DIR / "app"
OUT.mkdir(exist_ok=True)
export = profiles.join(coords).join(genre_cluster).assign(
    cluster_name=lambda t: t["cluster"].map(cluster_name), family=lambda t: t.index.map(family_of),
    stability=stay, neighbours=lambda t: t.index.map(lambda g: ", ".join(nn[g])))
export.to_csv(OUT / "genres.csv")
export = export.assign(cluster_label=lambda t: t["cluster"].map(short_label))
export.to_csv(OUT / "genres.csv")
NICE = {"lift B": "held-out lift", "holds in B": "holds on held-out artists", "holds": "holds on held-out artists"}
rules_out = rules.join(held[["lift B", "holds in B"]], how="left").rename(columns=NICE)
assert rules_out["held-out lift"].notna().any(), "held-out columns joined"
rules_out.reset_index().to_csv(OUT / "rules.csv", index=False)
sg_out = sg.reset_index().merge(subgroup_check[["lift B", "holds"]].reset_index(), on="subgroup", how="left").rename(columns=NICE)
sg_out.to_csv(OUT / "subgroups.csv", index=False)
print("Saved", [p.name for p in sorted(OUT.glob("*.csv"))], f"- rules with a held-out check: {rules_out['held-out lift'].notna().sum()} of {len(rules_out)}")
print("The 'Characteristics that go together' page, cross-dimension rules:")
display(rules_out.loc[cross.index].round(2))
print("The 'What popular songs look like' page, by default only subgroups confirmed on held-out artists:")
shown = pd.read_csv(OUT / "subgroups.csv")
shown = shown[shown["holds on held-out artists"] == True].sort_values("lift")
shown[["subgroup", "songs", "rate %", "95% CI %", "lift", "held-out lift"]].round(2)
```

Output:
```text
Saved ['genres.csv', 'rules.csv', 'subgroups.csv'] - rules with a held-out check: 37 of 42
The 'Characteristics that go together' page, cross-dimension rules:
```

Output:
```text
                                                support  confidence  lift  held-out lift holds on held-out artists
rule                                                                                                              
danceability=low => valence=low                    0.09        0.80  2.25           2.30                      True
instrumental => valence=low                        0.12        0.63  1.78           1.79                      True
danceability=low & instrumental => valence=low     0.05        0.90  2.55           2.57                      True
danceability=low & slow => valence=low             0.03        0.89  2.51           2.53                      True
```

Output:
```text
The 'What popular songs look like' page, by default only subgroups confirmed on held-out artists:
```

Output:
```text
                              subgroup  songs  rate %   95% CI %  lift  held-out lift
10                                live   2685   15.53  14.2-17.0  0.70           0.63
69       energy=high AND long (5+ min)   6622   16.61  15.7-17.5  0.75           0.74
61        energy=high AND instrumental   6700   17.57  16.7-18.5  0.79           0.81
103  likely electric AND long (5+ min)   8278   17.94  17.1-18.8  0.81           0.81
17                       long (5+ min)  12233   18.16  17.5-18.9  0.82           0.82
68            energy=high AND explicit   4154   26.84  25.5-28.2  1.21           1.22
16                            explicit   6624   27.17  26.1-28.3  1.23           1.30
102       likely electric AND explicit   4654   28.28  27.0-29.6  1.28           1.35
```

**The knowledge explorer.** [`app/explorer.py`](app/explorer.py) is a small Streamlit app that reads the three exported files. It finds them relative to its own folder, so it runs from anywhere. It has three pages:

- **Genre map:** pick a genre to see its cluster and human family, its nearest-sounding genres, how stable its placement is, and its profile against a typical genre.
- **Characteristics that go together:** the rules, with a lift filter and the held-out check. The first table above is what it shows for the cross-dimension rules; *held-out lift* is the lift on artists the rule wasn't found on.
- **What popular songs look like:** the subgroups. By default it shows only the groups confirmed on held-out artists, sorted by lift, which is the second table above: explicit songs are more often popular, and live recordings, long tracks and energetic instrumentals less often.

The notebook writes the files to `kdd/app/` (it locates the `kdd` folder rather than assuming the working directory). Run it from the repository root with `pip install streamlit matplotlib pandas`, then `streamlit run kdd/app/explorer.py`. A screenshot of its genre page is below.

![The explorer's genre map page](app/screenshot_genre_map.png)

**How the knowledge can be used:**

- **A playlist editor building "sounds like" sets** should use the map's neighbours and clusters, not genre labels. For example, techno tracks belong apart from EDM and house. Unstable genres (emo, ska, party) are better treated as bridges than as members.
- **A product team designing "mood" playlists** can rely on the replicated rules. 63% of instrumental tracks are low in valence (lift 1.78, 1.79 on held-out artists), so a "focus" playlist built from instrumentals will tend to sound sombre unless valence is filtered for.
- **A curator** should not expect sound to predict popularity within a genre. The markers confirmed on held-out artists all lower the chance: live recordings (lift 0.63, post hoc), energetic long tracks (0.74), energetic instrumentals and electric long tracks (0.81) and long tracks (0.82), where 1 = the usual rate. These are associations within genre, not recipes for popularity. Genre-level popularity figures from this dataset reflect the collection, not the audience.

### 7.2 Documentation

**Expected output:** a summary of the discovered knowledge and its limits.

**Summary of the discovered knowledge.** The section with the evidence is given in brackets. All figures are from this run. Some differ from earlier drafts: the duration feature became log-minutes, which changed the genre profiles and so the number of clusters (12 to 11); and the families were corrected, which changed the agreement (6.2, loop-backs).

1. **What separates genres** (4.2): mainly acoustic vs electric sound, energy and loudness (45–49% of their variation lies between genres), vocals vs instrumental, and danceability. Tempo (8%) and liveness (15%) separate them little.
2. **The sound map** (5.3a, 6.1): it groups the 114 labels into 11 clusters that only loosely match the human families (NMI 0.40, where 0 = unrelated and 1 = identical). It is moderately stable (ARI 0.56, where 1 = the same clustering every time).
   - Loud, electric music merges across rock, metal and much of electronic dance (drum and bass, dubstep, hardstyle, trance).
   - Techno stands apart, and EDM and house sit with the danceable genres.
   - Use labels (such as sleep) and country labels (such as swedish) don't describe a sound.
3. **What goes together** (5.3b, 6.1): 80% of low-danceability tracks are low in valence (lift 2.25; 2.30 on held-out artists), and so are 63% of instrumental tracks (lift 1.78; 1.79 held out). *Held-out artists* are artists not used to find the rule. The instrumental rule and the two-condition danceability rules also hold with different *cut points* (the thresholds that define "low" and "high"). The single-condition danceability rule does not (5.3b), so the robust form of that finding is "low danceability together with instrumental or slow music".
4. **Popularity within a genre** (5.3c, 6.1): little explained by sound. On held-out artists: long tracks (lift 0.82), energetic long tracks (0.74), energetic instrumentals and electric long tracks (0.81) are less often in their genre's top quarter, and live recordings much less often (0.63, a post-hoc check), where 1 = the usual rate (22%, slightly below a quarter because popular songs listed under several genres count once). The figures are in the subgroup table of 6.1. Explicit lyrics raise the chance (lift 1.30, i.e. 30% more often), but that isn't sound.

**Conflicts with prior beliefs, and how they were resolved:**

- **Our hypothesis H1** (moderate agreement with the human families, NMI about 0.5) **was wrong**: NMI is 0.40. Audio features group music more by intensity than by tradition. We keep the human map as a description of how people *talk* about music, and the clusters as a description of how it *sounds*. The explorer shows both side by side.
- **Our expectation that tempo would mark genres** (1.2) **didn't hold.** 92% of its variation lies within genres (4.2), and octave errors, which are rare (1.2%), don't explain that.
- **Our family map put "electronic & dance" together.** In sound, techno separates from EDM and house, so the explorer shows techno's neighbours explicitly.

**Limits:**

- **The features are Spotify model estimates,** so relationships between them may partly be artefacts of the model.
- **Each genre is a 1,000-track search sample** from 2022, not a random sample of the genre.
- **Labels overlap.** The same track can sit under several genres (18% of track IDs), which blurs genre profiles and pulls overlapping genres together on the map.
- **Popularity is a single snapshot,** and differences between genres reflect the collection.
- **The clusters are only moderately stable,** and some genres move between them: emo stays with its cluster-mates in 16% of resamples, ska and party in 31% (6.1).
- **A single genre that seems out of place can't be proven so:** by chance alone, a genre's three most similar genres often all come from other families (6.1).
