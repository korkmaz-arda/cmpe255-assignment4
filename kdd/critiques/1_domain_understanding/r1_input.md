## 1. Domain Understanding and Goals

KDD starts by understanding the domain and what the end user wants to learn (Fayyad step 1).

### 1.1 Application domain and prior knowledge

**Expected output:** what the audio features measure and their limits; how genres are usually grouped.

**The domain.** Spotify describes every track with *audio features* computed by an algorithm from the audio signal. The definitions come from Spotify's API documentation, quoted in `data/dataset_card.md`:

| Feature | What it measures | Range |
|---|---|---|
| danceability | Suitability for dancing: tempo, rhythm stability, beat strength | 0–1 |
| energy | Perceived intensity and activity (fast, loud, noisy) | 0–1 |
| loudness | Average loudness | about −60 to 0 dB |
| speechiness | Presence of spoken words (above 0.66 is almost all speech) | 0–1 |
| acousticness | Confidence the track is acoustic | 0–1 |
| instrumentalness | Confidence the track has no vocals (above 0.5 likely instrumental) | 0–1 |
| liveness | Confidence an audience is present (above 0.8 likely live) | 0–1 |
| valence | Musical positiveness: happy and cheerful vs sad and angry | 0–1 |
| tempo | Estimated beats per minute | — |

**Limits we must keep in mind:**

- **The features are model outputs, not measurements.** Spotify has not published how they are computed. Spotify stopped offering this endpoint to new applications in late 2024, so this snapshot can't be refreshed the same way.
- **"Confidence" features are probabilities, not amounts.** An acousticness of 0.9 means "probably acoustic", not "90% acoustic".
- **Popularity is a recency-weighted play count** at collection time, rated separately for every release of the same song.
- **Genres are labels Spotify attaches to its search,** not properties of the audio. A track can carry several.

**Prior knowledge: how people group genres.** The next cell writes down, *before any mining*, how a typical listener would group the 114 labels into 11 families (rock & metal, electronic & dance, pop, and so on). It is our judgement, not ground truth, and it gives step 6 something concrete to compare the data-driven map with. Labels that name a country or a mood ("swedish", "sad", "happy") don't describe a sound, and we expect them to scatter.

```python
# Prior knowledge, written down before any mining: how a music listener would group these 114 genre labels.
# This is our judgement, not ground truth; step 6 compares the data-driven map with it.
HUMAN_FAMILY = {
    "rock & metal": ["alt-rock", "alternative", "black-metal", "death-metal", "emo", "goth", "grindcore", "grunge",
                     "hard-rock", "hardcore", "heavy-metal", "indie", "metal", "metalcore", "psych-rock", "punk",
                     "punk-rock", "rock", "rock-n-roll", "rockabilly", "j-rock", "industrial"],
    "electronic & dance": ["breakbeat", "chicago-house", "club", "dance", "deep-house", "detroit-techno", "drum-and-bass",
                           "dubstep", "edm", "electro", "electronic", "hardstyle", "house", "idm", "minimal-techno",
                           "progressive-house", "techno", "trance", "trip-hop", "j-dance", "party", "garage"],
    "pop": ["pop", "indie-pop", "synth-pop", "power-pop", "k-pop", "j-pop", "j-idol", "cantopop", "mandopop", "pop-film", "anime"],
    "hip-hop & r&b": ["hip-hop", "r-n-b"],
    "latin & brazilian": ["latin", "latino", "reggaeton", "salsa", "samba", "pagode", "forro", "sertanejo", "mpb", "brazil", "tango"],
    "jazz, blues, soul & funk": ["jazz", "blues", "soul", "funk", "groove", "gospel", "disco"],
    "classical & ambient": ["classical", "opera", "piano", "ambient", "new-age", "sleep", "study", "chill"],
    "folk, country & acoustic": ["folk", "country", "bluegrass", "honky-tonk", "singer-songwriter", "songwriter", "acoustic", "guitar"],
    "reggae & ska": ["reggae", "dancehall", "ska", "dub"],
    "national / regional": ["afrobeat", "indian", "iranian", "malay", "turkish", "world-music", "french", "german",
                            "swedish", "british", "spanish"],
    "kids, mood & novelty": ["children", "kids", "disney", "comedy", "show-tunes", "happy", "sad", "romance"],
}
family_of = {g: f for f, gs in HUMAN_FAMILY.items() for g in gs}
pd.Series({f: len(g) for f, g in HUMAN_FAMILY.items()}, name="genres").to_frame()
```

Output:
```text
                          genres
rock & metal                  22
electronic & dance            22
pop                           11
hip-hop & r&b                  2
latin & brazilian             11
jazz, blues, soul & funk       7
classical & ambient            8
folk, country & acoustic       8
reggae & ska                   4
national / regional           11
kids, mood & novelty           8
```

### 1.2 Goals of the end user

**Expected output:** knowledge goals, and what would count as new, useful knowledge.

**Who would use this knowledge?** People who curate or recommend music, such as playlist editors, music-app product teams or a music journalist, and readers curious about what genre labels mean in sound.

**Knowledge goals:**

1. **G1. What defines a genre in sound?** Which audio features separate genres, and what is each genre's profile?
2. **G2. A data-driven genre map.** Which genres sound alike, and how does that grouping compare with the human families (prior knowledge)?
3. **G3. What goes together?** Which combinations of audio characteristics occur together far more often than chance?
4. **G4. What marks popular tracks?** Which kinds of tracks are over- or under-represented among popular ones?

**What counts as new, useful knowledge.** A pattern must be:

- **Valid:** it holds on data it wasn't found on (6.1).
- **Not obvious:** for example, genres that *sound* like a different family than their name suggests, or rules that link different dimensions, beyond "quiet tracks are low-energy".
- **Usable:** it can be browsed or acted on (7.1).

Restating the feature definitions, or "metal is loud", would not count as discovery.
