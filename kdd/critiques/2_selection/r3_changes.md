# Changes after round 3 critique: KDD · 2. Selection

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | 2.2 now computes and shows the after-dedup zero share per genre next to the before-dedup one (median 4%, 3 genres above half, at least 282 played songs), labels the table 'before dedup', explains why jazz drops (68% to 37%), and says why 3.3's song-level figures are slightly lower. | 2.2 code + text |
| R3-2 | major | Partially fixed | The narrowed scope is stated: G4's 'unpopular' is the bottom quarter of played songs, and never-played songs are left out of the popularity findings. A separate never-played vs played comparison was not added. | 2.2 text; 5.3c |
| R3-3 | minor | Fixed | The 'lowest median' group is dropped; the count of genres with median 0 (7) is printed; the table shows highest median and the five most zero-heavy genres. | 2.2 code + text |
| R3-4 | minor | Fixed | Popularity is quoted from the Spotify Web API track-object reference, including that duplicate copies are scored independently; 0 now means no recent plays for that copy. | 2.2 text |
| R3-5 | minor | Fixed | Added the takeaway: tempo 0, duration 0 and time signature 0–1 are invalid (handled in 3.2), loudness above 0 dB is possible, the rest is within the documented ranges. | 2.1 text |
| R3-6 | minor | Fixed | The G1/G2 unit is now one row per track and genre after exact duplicates are removed, with the count (904–1,000 per genre) printed. | 2.2 code + text |
| R3-7 | minor | Fixed | Added a bias-corrected Cramér's V for time signature (valid values): 0.23, about the same as mode. The text now calls leaving it out a scope choice and a limit on G1. | 2.2 code + text |
