## 1. Domain Understanding and Goals

KDD starts by understanding the domain and what the end user wants to learn (Fayyad step 1). Section numbers below are this notebook's; Fayyad's step numbers are given in each section's introduction.

### 1.1 Application domain and prior knowledge

**Expected output:** what the audio features measure and their limits; how genres are usually grouped.

**The domain.** Spotify describes every track with *audio features* computed by its own algorithms from the audio signal. The definitions are from Spotify's API documentation, quoted in `data/dataset_card.md`:

| Feature | What it measures | Range / type |
|---|---|---|
| danceability | Suitability for dancing: tempo, rhythm stability, beat strength | 0–1 |
| energy | Perceived intensity and activity (fast, loud, noisy) | 0–1 |
| loudness | Average loudness | about −50 to +5 dB |
| speechiness | Presence of spoken words (above 0.66 is almost all speech) | 0–1 |
| acousticness | Confidence the track is acoustic | 0–1 |
| instrumentalness | Confidence the track has no vocals (above 0.5 likely instrumental) | 0–1 |
| liveness | Confidence an audience is present (above 0.8 likely live) | 0–1 |
| valence | Musical positivity: cheerful vs sad or angry | 0–1 |
| tempo | Estimated beats per minute | about 30–245 |
| duration | Track length | milliseconds |
| key, mode | Pitch class (0–11) and major (1) or minor (0) | categories |
| time signature | Estimated beats per bar | 3–7 |
| explicit | Explicit lyrics | yes/no |
| popularity | A 0–100 score, mainly from total plays weighted towards recent ones, at collection time | 0–100 |

**Limits we must keep in mind:**

- **The features are model estimates, not measurements.** Spotify hasn't published how they are computed, and their behaviour may differ between genres. Spotify stopped offering this data feed to new applications in late 2024, so this snapshot can't be refreshed the same way. Patterns *between* these features may partly reflect how Spotify builds them.
- **"Confidence" features are probabilities, not amounts.** An acousticness of 0.9 means "probably acoustic", not "90% acoustic".
- **Tempo estimators sometimes report double or half the true tempo.** 4.2 checks how often.
- **The sample is not the catalogue.** The collector pulled about 1,000 tracks per Spotify genre search. So the data is equal-sized samples per label, not a random sample of Spotify. Every frequency and every "more than chance" in this notebook refers to that mix.
- **Labels overlap.** A track can carry several genres, and the same song appears as several releases (single, album, compilation). 3.1 handles this, and the held-out checks in 6.1 keep each artist's songs together.

**Prior knowledge: how people group genres.** The cell below writes down, *before any mining*, how a listener would group the 114 labels into 12 families. One rule applies throughout: labels naming a musical **style** go into style families. Labels naming a **use or mood** (sleep, study, party, happy, sad) or a **country or language** (swedish, iranian) go into two separate non-style families, which we expect to scatter. Disputed placements follow common usage: anime in pop, trip-hop in electronic, disco in funk and soul. This is a judgement, not ground truth. Popularity is known to differ strongly between genres and to depend on marketing and timing more than on sound, so we expect sound to explain little of popularity within a genre.

```python
# Prior knowledge, written down before any mining: how a listener would group these 114 labels.
# One rule throughout: a label goes into a STYLE family if it names a musical style; labels that name a
# use or mood (sleep, study, party, happy, sad...) or a country/language go into their own non-style families.
HUMAN_FAMILY = {
    "rock & metal": ["alt-rock", "alternative", "black-metal", "death-metal", "emo", "goth", "grindcore", "grunge",
                     "hard-rock", "hardcore", "heavy-metal", "indie", "metal", "metalcore", "psych-rock", "punk",
                     "punk-rock", "rock", "rock-n-roll", "rockabilly", "j-rock", "industrial"],
    "electronic & dance": ["breakbeat", "chicago-house", "club", "dance", "deep-house", "detroit-techno", "drum-and-bass",
                           "dubstep", "edm", "electro", "electronic", "hardstyle", "house", "idm", "minimal-techno",
                           "progressive-house", "techno", "trance", "trip-hop", "j-dance", "garage"],
    "pop": ["pop", "indie-pop", "synth-pop", "power-pop", "k-pop", "j-pop", "j-idol", "cantopop", "mandopop", "pop-film", "anime"],
    "hip-hop & r&b": ["hip-hop", "r-n-b"],
    "latin & brazilian": ["latin", "latino", "reggaeton", "salsa", "samba", "pagode", "forro", "sertanejo", "mpb", "brazil", "tango"],
    "jazz, blues, soul & funk": ["jazz", "blues", "soul", "funk", "groove", "gospel", "disco"],
    "classical & ambient": ["classical", "opera", "piano", "ambient", "new-age"],
    "folk, country & acoustic": ["folk", "country", "bluegrass", "honky-tonk", "singer-songwriter", "songwriter", "acoustic", "guitar"],
    "reggae & ska": ["reggae", "dancehall", "ska", "dub"],
    "national / regional (non-style)": ["afrobeat", "indian", "iranian", "malay", "turkish", "world-music", "french", "german",
                                        "swedish", "british", "spanish"],
    "use & mood (non-style)": ["sleep", "study", "chill", "party", "happy", "sad", "romance"],
    "kids, comedy & stage": ["children", "kids", "disney", "comedy", "show-tunes"],
}
family_of = {g: f for f, gs in HUMAN_FAMILY.items() for g in gs}
assert len(family_of) == sum(len(g) for g in HUMAN_FAMILY.values()) == 114, "every label in exactly one family"
NON_STYLE = {"national / regional (non-style)", "use & mood (non-style)"}
pd.Series({f: len(g) for f, g in HUMAN_FAMILY.items()}, name="labels").to_frame().T
```

Output:
```text
        rock & metal  electronic & dance  pop  hip-hop & r&b  \
labels            22                  21   11              2   

        latin & brazilian  jazz, blues, soul & funk  classical & ambient  \
labels                 11                         7                    5   

        folk, country & acoustic  reggae & ska  \
labels                         8             4   

        national / regional (non-style)  use & mood (non-style)  \
labels                               11                       7   

        kids, comedy & stage  
labels                     5
```

**Family sizes are very uneven** (2 to 22 labels), so later comparisons must allow for family size (6.1).

### 1.2 Goals of the end user

**Expected output:** knowledge goals, and what would count as new, useful knowledge.

**Users, goals and what would count as new.**

| Goal | User and decision it informs | What would count as new, useful knowledge |
|---|---|---|
| **G1. What defines a genre in sound?** | Music journalist or educator explaining genres | A ranking of features by how much they separate genres, especially if it contradicts common belief |
| **G2. A data-driven genre map** | Playlist editor choosing "sounds like" neighbours | Groupings that differ from the human families *and* are stable under resampling |
| **G3. What goes together?** | Product team designing mood or activity playlists | Rules with lift ≥ 1.5 and confidence ≥ 0.6 that link *different* dimensions, beyond "quiet = low energy", and hold on held-out artists |
| **G4. What marks popular songs?** | Curator deciding what to feature | Sound characteristics with a lift of at least 1.2, or at most 0.83, in the chance of being in the top quarter of **their own genre**, holding on held-out artists |

Restating the feature definitions, or "metal is loud", would not count as discovery.
