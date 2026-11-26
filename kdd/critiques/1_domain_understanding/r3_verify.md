# Verification: KDD · 1. Domain Understanding and Goals, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:26 UTC · cost $0.06 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Eight of nine issues are resolved. R2-4 is partially resolved: the popularity claim now has a citation, but the disputed placements are still unsourced and are only labelled as the authors' judgement. That is acceptable under the critic's fallback. The new problems are minor: Bonferroni is undefined, the tie rule is deferred to 3.3, and the observed ranges can't be checked here.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | 'brazil' now in national/regional; 'afrobeat' in jazz, blues, soul & funk; 'kids, comedy & stage (non-style)' with NON_STYLE = families ending '(non-style)'; instrument note: 'instrument labels (acoustic, guitar, piano) count as styles'. Output '9 style families and 3 non-style groups'. Counts match (latin 10, jazz 8). |
| R2-2 | yes | resolved | Table has 'Documented range' and 'Observed in this file' columns; time signature '0 and 1 are invalid: 3.2', tempo '0 = no beat found... 3.2', loudness 'above 0 is possible after mastering'. Observed values deferred to 2.1 (not shown here), and the table's observed time signature '0–5' hides that 2 isn't documented, minor. |
| R2-3 | yes | resolved | 'at least 3% of songs', 'Groups of at least 300 songs', 'Bonferroni correction ... (5.3) and the held-out check (6.1)'. Tie handling is only in 3.3 (not in this section), a cross-reference rather than a definition here. |
| R2-4 | yes | partially_resolved | Popularity prior now cites 'Pachet and Roy ... ISMIR 2008'. Disputed placements are labelled 'our own judgement', with Every Noise at Once as reference and 'we did not check them systematically'. No source for the placements, but the critic's allowed fallback (reword as authors' judgement) is applied honestly. |
| R2-5 | yes | resolved | 'Why these thresholds' paragraph gives reasons for lift 1.2/0.83, confidence 0.6, lift 1.5, 3%/300, and states which were set before results and which were added after first results. |
| R2-6 | yes | resolved | G1: 'energy and acousticness separate genres most, and tempo matters too'. G2: 'median ARI ≥ 0.8 counts as stable, 0.5–0.8 moderately stable, below 0.5 unstable'. |
| R2-7 | yes | resolved | 'Terms, in one line each' defines support, confidence, lift, held-out artists, resampling. |
| R2-8 | yes | resolved | Dropped .T; sorted table one row per family. Takeaway: 'agreement measures that allow for group sizes (ARI and NMI), and a chance test that accounts for each family's size'. |
| R2-9 | yes | resolved | 'Search results are ranked by Spotify, so each genre's sample probably leans towards better-known tracks ... G4 compares songs only within this sample.' |

## New problems introduced by the revision

- The 'Observed in this file' column states concrete values (e.g. 0–243, 87 minutes, −49.5 to +4.5) that are only 'printed in 2.1' and can't be verified here. Any mismatch with 2.1 would be a contradiction.
- 'Bonferroni correction' is new jargon and is not in the glossary. Also, the Bonferroni correction and the G4 bar were added after first results, which weakens the claim that the thresholds are principled. This is disclosed, but it is a post-hoc risk.
- The tie rule for the 75th-percentile cut-off is deferred to 3.3 and isn't stated in 1.2.
- The 'Documented range' for tempo is 'not stated' and for loudness 'typically −60 to 0 dB'. Both are hard to check against the dataset card. The observed time signature '0–5' contradicts the documented '3–7' without comment on 6–7 being absent.
