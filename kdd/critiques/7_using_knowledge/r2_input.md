## 7. Using the Discovered Knowledge

Fayyad step 9: put the knowledge to use, document it, and resolve conflicts with earlier beliefs.

### 7.1 Knowledge explorer

**Expected output:** the knowledge incorporated into a tool.

```python
# Export what the explorer app (app/explorer.py, next to this notebook) needs.
OUT = Path("app")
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
```

Output:
```text
Saved ['genres.csv', 'rules.csv', 'subgroups.csv'] - rules with a held-out check: 37 of 42
```

**The knowledge explorer.** `app/explorer.py` is a small Streamlit app that reads the three exported files. It locates them relative to itself, so it runs from anywhere. It has three pages:

- **Genre map:** pick a genre to see its cluster and human family, its nearest-sounding genres, how stable its placement is, and its profile against a typical genre.
- **Characteristics that go together:** the rules, with a lift filter and the held-out check.
- **What popular songs look like:** the subgroups, with their held-out result.

Run it with `pip install streamlit matplotlib pandas`, then `streamlit run kdd/app/explorer.py`. A screenshot of its genre page is below.

![The explorer's genre map page](app/screenshot_genre_map.png)

**How the knowledge can be used:**

- **A playlist editor building "sounds like" sets** should use the map's neighbours and clusters, not genre labels. For example, techno-family tracks belong apart from EDM and house. Unstable genres (emo, ska, party) are better treated as bridges than as members.
- **A product team designing "mood" playlists** can rely on the replicated rules. Tracks that aren't danceable, or are instrumental, mostly carry low valence, so a "focus" playlist built from instrumentals will tend to sound sombre unless valence is filtered for.
- **A curator** should not expect sound to predict popularity within a genre. The only consistent markers are small, such as explicit lyrics and shorter, non-instrumental tracks. Genre-level popularity figures from this dataset reflect the collection, not the audience.

### 7.2 Documentation

**Expected output:** a summary of the discovered knowledge and its limits.

**Summary of the discovered knowledge** (section of the evidence in brackets):

1. **What separates genres** (4.2): mainly acoustic vs electric sound, energy and loudness (45–49% of their variation lies between genres), vocals vs instrumental, and danceability. Tempo (8%) and liveness (15%) separate them little.
2. **The sound map** (5.3, 6.1): it groups the 114 labels into 11 clusters that only loosely match the human families (NMI 0.39, where 0 = unrelated and 1 = identical). It is moderately stable (ARI 0.56, where 1 = the same clustering every time).
   - Loud, electric music merges across rock, metal, dance and pop.
   - Techno stands apart.
   - Use and country labels don't describe a sound.
3. **What goes together** (5.3, 6.1): low danceability goes with low valence (80% confidence, lift 2.3), and so do instrumental tracks (lift 1.8). Both hold on held-out artists and under different cut points.
4. **Popularity within a genre** (6.1): little explained by sound. Explicit songs are slightly more often in the top quarter (lift 1.25); energetic instrumentals and energetic long tracks less often (0.78–0.81).

**Conflicts with prior beliefs, and how they were resolved:**

- **Our hypothesis H1** (moderate agreement with the human families) **was wrong.** Audio features group music more by intensity than by tradition. We keep the human map as a description of how people *talk* about music, and the clusters as a description of how it *sounds*. The explorer shows both side by side.
- **Our assumption that tempo would be a clear genre marker**, written when choosing the features in 1.1, **didn't hold.** It varies more within genres than between them, and estimation errors don't explain that.
- **Our family map put "electronic & dance" together.** In sound, techno separates from EDM and house, so the explorer shows techno's neighbours explicitly.

**Limits:**

- **The features are Spotify model estimates,** so relationships between them may partly be artefacts of the model.
- **Each genre is a 1,000-track search sample** from 2022, not a random sample of the genre.
- **Labels overlap.**
- **Popularity is a single snapshot,** and differences between genres mostly reflect the collection.
- **The clusters are only moderately stable,** and some genres move between them.
- **No single-genre "surprise" passed the chance test.**
