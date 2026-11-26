# Verification: KDD · 2. Selection, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:51 UTC · cost $0.05 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Popularity, key, time signature, consequences and the overlap plan are resolved. R1-1 and R1-7 depend on section 1.1, so they are only partly resolved here. The MD5 check is conditional and its message is misleading. The G1-G4 restatement is placed after the code, not at the top of 2.2.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | partially_resolved | Section 2.2 only has a thin bullet: "Model estimates. The features are Spotify's model estimates (1.1)." The undocumented methods, the deprecated endpoint (cannot re-collect) and the scope of conclusions are not stated in 2.2. The author says they are in 1.1, which is outside this section and can't be verified here. The author also says "closed to new applications", but that does not appear in 2.2. |
| R1-2 | yes | resolved | Code computes median and zero share per genre. Output: "Median popularity per genre: 0 to 66 (all rows: 35); share at 0 per genre: 0% to 68%". The text concludes that between-genre differences mostly reflect the collection, and that G4 compares within genre. |
| R1-3 | yes | resolved | Cramér's V is computed: key 0.09, mode 0.25. Text: "its association with genre is negligible (Cramér's V 0.09...)". |
| R1-4 | yes | resolved | "1.0% of rows have the invalid values 0 or 1, and the estimate is unreliable for beatless music (3.2)." The figure is computed in code. |
| R1-5 | yes | resolved | "Consequence: rule support and popularity baselines describe this genre-balanced mix. For G4, popularity is therefore compared within each genre (3.3)." |
| R1-6 | yes | resolved | "such pairs will sit together on the map by construction. That is flagged when interpreting the map (6.2), not counted as a discovery." The merge proposal the author mentions is not in this section, but a plan is stated. |
| R1-7 | yes | partially_resolved | 2.2 only refers to "table in 1.1". No table is in this section, so it can't be verified here. Readers of 2.2 still see a bare AUDIO list. Popularity's scale is not explained here. |
| R1-8 | yes | resolved | "G1 what defines a genre, G2 the genre map, G3 what goes together, G4 what marks popular songs." This is placed after the code and outputs, not at the top of 2.2. That is a minor placement issue. |
| R1-9 | yes | partially_resolved | An MD5 assert is added, but only if DATA_PATH.exists(). The remote fallback is never checked. The printout says "(MD5 checked)" even when the remote copy was loaded, which is misleading. |

## New problems introduced by the revision

- The 'MD5 checked' message prints unconditionally, so it is false when the remote fallback is used.
- The G1-G4 restatement comes after the code and outputs, although the table says it is at the top of 2.2. The text also says 'unit... G3 and G4 it is the song ... a song released three times', which adds a re-release dedup claim not shown here.
- The R1-1 bullet is vague and there is no deprecation or scope-of-conclusion statement in this section.
- Dropping the top-10 overlap pairs to 6 and changing the sample statement from 'up to 1,000' to 'about 1,000' conflicts with the exact 1,000 per genre shown. This is minor.
- The explanation of 'unreliable for beatless music' is asserted without evidence here.
