## 7. Using the Discovered Knowledge

Fayyad step 9: put the knowledge to use, document it, and resolve conflicts with earlier beliefs.

### 7.1 Knowledge explorer

**Expected output:** the knowledge incorporated into a tool.

```python
# Export what the explorer app needs: genre profiles, map coordinates, clusters, neighbours, rules and subgroups.
OUT = Path("app")
OUT.mkdir(exist_ok=True)
export = profiles.join(coords).join(genre_cluster).assign(family=lambda t: t.index.map(family_of),
                                                         stability=stay, neighbours=lambda t: t.index.map(lambda g: ", ".join(nn[g])))
export.to_csv(OUT / "genres.csv")
held.merge(rules[["rule", "support", "confidence", "lift"]].assign(rule=lambda r: r["rule"].str.replace("  =>  ", " => ")),
           on="rule", how="right").to_csv(OUT / "rules.csv", index=False)
sg.to_csv(OUT / "subgroups.csv", index=False)
print("Saved", [p.name for p in sorted(OUT.glob("*.csv"))])
print("Run:  streamlit run kdd/app/explorer.py")
```

Output:
```text
Saved ['genres.csv', 'rules.csv', 'subgroups.csv']
Run:  streamlit run kdd/app/explorer.py
```

**The knowledge explorer.** `app/explorer.py` is a small Streamlit app that reads the three exported files. It has three pages:

- **Genre map:** pick a genre to see its place on the map, its cluster and human family, its nearest-sounding genres, its stability, and its profile against a typical genre.
- **Characteristics that go together:** the rules, with a lift filter and the held-out check.
- **What popular tracks look like:** the subgroups.

Run it with:

```
pip install streamlit matplotlib pandas
streamlit run kdd/app/explorer.py
```

For example, a playlist editor can look up "anime" and see that it sounds closer to alternative rock than to J-pop.

### 7.2 Documentation

**Expected output:** a summary of the discovered knowledge and its limits.

**Summary of the discovered knowledge:**

1. Genres differ mostly in acoustic vs electric sound, energy and loudness, vocals vs instrumental, and danceability. Tempo and liveness barely separate them.
2. A sound-based map groups the 114 genres into 12 clusters that only loosely match the human families (NMI 0.42).
   - Anime sounds like alternative rock, children's music like rock-n-roll, and techno like its own family.
   - National and mood labels don't describe a sound.
3. Low danceability goes with sad-sounding tracks, and quiet tracks are mostly instrumental. These rules hold on artists they weren't found on.
4. Popular tracks are over-represented in pop, among danceable pop, and among explicit tracks, and under-represented among instrumental and long tracks.

**Conflicts with prior beliefs, and how they were resolved:**

- **"Genres are defined by tempo"** (a common belief) is contradicted. Tempo varies more within genres than between them.
- **"Electronic music is one family"** is contradicted. Techno separates from EDM and house.
- **Our own family map (1.1) expected rock and electronic to separate.** In audio terms they merge into one loud, electric cluster. We keep the human map as a description of how people *talk* about music, and the clusters as a description of how it *sounds*. The explorer shows both side by side instead of forcing one to replace the other.

**Limits:**

- **The features come from an undisclosed Spotify model.**
- **Each genre is a 1,000-track search sample** from 2022, not a random sample of the genre.
- **Labels overlap,** so near-identical labels look alike for that reason alone.
- **Popularity is a single snapshot,** biased towards what was playing then.
- **Unstable placements.** Emo, folk and Indian change cluster often (6.1).
- **Unconfirmed patterns.** The Latin popularity finding and the classical & ambient subgroup did not hold up and are not claimed as knowledge.
