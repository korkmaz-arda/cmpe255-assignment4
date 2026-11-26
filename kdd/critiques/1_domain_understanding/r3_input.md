## 1. Domain Understanding and Goals

KDD starts by understanding the domain and what the end user wants to learn (Fayyad step 1). Section numbers below are this notebook's; Fayyad's step numbers are given in each section's introduction.

### 1.1 Application domain and prior knowledge

**Expected output:** what the audio features measure and their limits; how genres are usually grouped.

**The domain.** Spotify describes every track with *audio features* computed by its own algorithms from the audio signal. The definitions and documented ranges are from Spotify's API documentation, quoted in `data/dataset_card.md`; the observed ranges are printed in 2.1.

| Feature | What it measures | Documented range | Observed in this file |
|---|---|---|---|
| danceability | Suitability for dancing: tempo, rhythm stability, beat strength | 0–1 | 0–0.99 |
| energy | Perceived intensity and activity (fast, loud, noisy) | 0–1 | 0–1 |
| loudness | Average loudness | typically −60 to 0 dB | −49.5 to +4.5 dB (above 0 is possible after mastering) |
| speechiness | Presence of spoken words (above 0.66 is almost all speech) | 0–1 | 0–0.97 |
| acousticness | Confidence the track is acoustic | 0–1 | 0–1 |
| instrumentalness | Confidence the track has no vocals (above 0.5 likely instrumental) | 0–1 | 0–1 |
| liveness | Confidence an audience is present (above 0.8 likely live) | 0–1 | 0–1 |
| valence | Musical positivity: cheerful vs sad or angry | 0–1 | 0–0.99 |
| tempo | Estimated beats per minute | not stated | 0–243 (0 = no beat found: a data-quality case, 3.2) |
| duration | Track length | milliseconds | 0 to 87 minutes (very short tracks: 3.2) |
| key, mode | Pitch class (0–11) and major (1) or minor (0) | categories | as documented |
| time signature | Estimated beats per bar | 3–7 | 0–5 (0 and 1 are invalid: 3.2) |
| explicit | Explicit lyrics | yes/no | as documented |
| popularity | A 0–100 score, mainly from total plays weighted towards recent ones, at collection time | 0–100 | 0–100 |

**Limits we must keep in mind:**

- **The features are model estimates, not measurements.** Spotify hasn't published how they are computed, and their behaviour may differ between genres. Spotify stopped offering this data feed to new applications in late 2024, so this snapshot can't be refreshed the same way. Patterns *between* these features may partly reflect how Spotify builds them.
- **"Confidence" features are probabilities, not amounts.** An acousticness of 0.9 means "probably acoustic", not "90% acoustic".
- **Tempo estimators sometimes report double or half the true tempo.** 4.2 checks how often.
- **The sample is not the catalogue.** The collector pulled about 1,000 tracks per Spotify genre search. Search results are ranked by Spotify, so each genre's sample probably leans towards better-known tracks. The data is equal-sized samples per label, not a random sample of Spotify, and G4 compares songs only within this sample.
- **Labels overlap.** A track can carry several genres, and the same song appears as several releases (single, album, compilation). 3.1 handles this, and the held-out checks in 6.1 keep each artist's songs together.

**Prior knowledge: how people group genres.** The cell below writes down, *before any mining*, how a listener would group the 114 labels: **9 style families and 3 non-style groups**. One rule applies throughout. Labels naming a musical **style** go into style families; instrument labels (acoustic, guitar, piano) count as styles, because each stands for a recognisable kind of music. Labels naming a **use or mood** (sleep, study, party), an **audience or performance type** (children, disney, comedy, show tunes) or a **country or language** (brazil, swedish, iranian) go into non-style groups, which we expect to scatter. Disputed placements, such as anime in pop, trip-hop in electronic, and disco and afrobeat with funk and soul, are our own judgement. Every Noise at Once (everynoise.com), a map of Spotify's genres built from its listening data, is the natural reference to check them against; we did not check them systematically.

**Prior knowledge about popularity.** Studies that tried to predict hit songs from audio found that sound alone predicts popularity poorly (Pachet and Roy, "Hit Song Science Is Not Yet a Science", ISMIR 2008). So we expect sound to explain little of popularity within a genre.

```python
# Prior knowledge, written down before any mining: how a listener would group these 114 labels.
# One rule throughout: a label goes into a STYLE family if it names a musical style; labels that name a use or
# mood (sleep, study, party, happy, sad...), an audience (children, kids, disney) or a performance type (comedy,
# show tunes), or a country/language (brazil, french...), go into non-style families. Instrument labels (acoustic,
# guitar, piano) count as styles: each stands for a recognisable kind of music (acoustic folk, solo piano).
HUMAN_FAMILY = {
    "rock & metal": ["alt-rock", "alternative", "black-metal", "death-metal", "emo", "goth", "grindcore", "grunge",
                     "hard-rock", "hardcore", "heavy-metal", "indie", "metal", "metalcore", "psych-rock", "punk",
                     "punk-rock", "rock", "rock-n-roll", "rockabilly", "j-rock", "industrial"],
    "electronic & dance": ["breakbeat", "chicago-house", "club", "dance", "deep-house", "detroit-techno", "drum-and-bass",
                           "dubstep", "edm", "electro", "electronic", "hardstyle", "house", "idm", "minimal-techno",
                           "progressive-house", "techno", "trance", "trip-hop", "j-dance", "garage"],
    "pop": ["pop", "indie-pop", "synth-pop", "power-pop", "k-pop", "j-pop", "j-idol", "cantopop", "mandopop", "pop-film", "anime"],
    "hip-hop & r&b": ["hip-hop", "r-n-b"],
    "latin & brazilian": ["latin", "latino", "reggaeton", "salsa", "samba", "pagode", "forro", "sertanejo", "mpb", "tango"],
    "jazz, blues, soul & funk": ["jazz", "blues", "soul", "funk", "groove", "gospel", "disco", "afrobeat"],
    "classical & ambient": ["classical", "opera", "piano", "ambient", "new-age"],
    "folk, country & acoustic": ["folk", "country", "bluegrass", "honky-tonk", "singer-songwriter", "songwriter", "acoustic", "guitar"],
    "reggae & ska": ["reggae", "dancehall", "ska", "dub"],
    "national / regional (non-style)": ["brazil", "indian", "iranian", "malay", "turkish", "world-music", "french", "german",
                                        "swedish", "british", "spanish"],
    "use & mood (non-style)": ["sleep", "study", "chill", "party", "happy", "sad", "romance"],
    "kids, comedy & stage (non-style)": ["children", "kids", "disney", "comedy", "show-tunes"],
}
family_of = {g: f for f, gs in HUMAN_FAMILY.items() for g in gs}
assert len(family_of) == sum(len(g) for g in HUMAN_FAMILY.values()) == 114, "every label in exactly one family"
NON_STYLE = {f for f in HUMAN_FAMILY if f.endswith("(non-style)")}
print(f"{len(HUMAN_FAMILY) - len(NON_STYLE)} style families and {len(NON_STYLE)} non-style groups")
pd.Series({f: len(g) for f, g in HUMAN_FAMILY.items()}, name="labels").sort_values(ascending=False).to_frame()
```

Output:
```text
9 style families and 3 non-style groups
```

Output:
```text
                                  labels
rock & metal                          22
electronic & dance                    21
pop                                   11
national / regional (non-style)       11
latin & brazilian                     10
jazz, blues, soul & funk               8
folk, country & acoustic               8
use & mood (non-style)                 7
classical & ambient                    5
kids, comedy & stage (non-style)       5
reggae & ska                           4
hip-hop & r&b                          2
```

**Family sizes are very uneven** (2 to 22 labels). So the comparisons in 6.1 use agreement measures that allow for group sizes (ARI and NMI), and a chance test that accounts for each family's size, rather than raw counts.

### 1.2 Goals of the end user

**Expected output:** knowledge goals, and what would count as new, useful knowledge.

**Users, goals and what would count as new.**

| Goal | User and decision it informs | What would count as new, useful knowledge |
|---|---|---|
| **G1. What defines a genre in sound?** | Music journalist or educator explaining genres | A ranking of features by how much they separate genres. Our expectation: energy and acousticness separate genres most, and tempo matters too (fast dance against slow ballads). A ranking that contradicts this would be new. |
| **G2. A data-driven genre map** | Playlist editor choosing "sounds like" neighbours | Groupings that differ from the human families *and* are stable under resampling: median ARI ≥ 0.8 counts as stable, 0.5–0.8 as moderately stable (a useful sketch), below 0.5 as unstable. |
| **G3. What goes together?** | Product team designing mood or activity playlists | Rules covering at least 3% of songs, with confidence ≥ 0.6 and lift ≥ 1.5, that link *different* dimensions (beyond "quiet = low energy") and hold on held-out artists |
| **G4. What marks popular songs?** | Curator deciding what to feature | Groups of at least 300 songs whose chance of being in the top quarter of **their own genre** has a lift of at least 1.2, or at most 0.83, holding on held-out artists |

**Terms, in one line each:**

- **Support:** the share of songs a rule covers. **Confidence:** how often the conclusion holds when the conditions do. **Lift:** how many times more often than for songs in general.
- **Held-out artists:** artists not used to find a pattern, on which it is then checked.
- **Resampling:** re-running an analysis on random re-draws of the data, to see how much the result moves.

**Why these thresholds.** Lift 1.2 means the top-quarter rate rises from 25% to 30%, a gap a curator would notice; 0.83 is 1/1.2, the same gap downwards. Confidence 0.6 means the conclusion holds for most songs the rule covers, and lift 1.5 that it holds 50% more often than usual. The 3% and 300-song minimums keep small, unstable groups out. Since many subgroups are tested, chance hits are controlled twice: by a Bonferroni correction for the number tested (5.3) and by the held-out check (6.1). The rule thresholds (3%, 0.6, 1.5) and the 300-song minimum were set in the mining code before any results were seen. The G4 bar (1.2 / 0.83), the G2 stability bands and the Bonferroni correction were added during review, after first results; 6.2 notes where that matters.

Restating the feature definitions, or "metal is loud", would not count as discovery.
