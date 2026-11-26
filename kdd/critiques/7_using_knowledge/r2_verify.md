# Verification: KDD · 7. Using the Discovered Knowledge, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:51 UTC · cost $0.05 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Fixed: R1-3, R1-4, R1-7 and R1-8. R1-1, R1-2, R1-5, R1-6, R1-9 and R1-10 are only partly addressed. Several numbers changed without explanation (11 vs 12 clusters, NMI 0.39 vs 0.42), and the limits section lost some clarity.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | partially_resolved | Screenshot is embedded (![...](app/screenshot_genre_map.png)) and explorer.py is named, but the text gives no actual link to the code, and the other two pages have no screenshots. The anime lookup output is gone. |
| R1-2 | yes | partially_resolved | Numbers added for the variance shares (45–49%, 8%, 15%), NMI 0.39, ARI 0.56, rule lift 2.3/1.8 and 80% confidence, and popularity lifts 1.25 and 0.78–0.81. Missing: the held-out lift values for rules, a base rate for popularity, and the within- vs between-genre tempo ratio. The brackets cite section numbers without a figure per finding. |
| R1-3 | yes | resolved | Beliefs are reframed as 'Our hypothesis H1' and 'Our assumption that tempo would be a clear genre marker, written when choosing the features in 1.1'. The 'common belief' wording is gone. |
| R1-4 | yes | resolved | The string-replace merge is replaced by rules.join(held[...], how='left') on the index, plus assert rules_out['lift B'].notna().any(). The output reports 37 of 42 rules checked. The assert only catches a total failure, which is acceptable. |
| R1-5 | yes | partially_resolved | The text says 'It locates them relative to itself'. The notebook still writes to a cwd-relative Path('app'), and the run command is still 'streamlit run kdd/app/explorer.py'. The explorer code isn't shown, so this can't be verified. The run command may not match where the notebook writes. |
| R1-6 | yes | partially_resolved | Section 7.2 now says 'Popularity within a genre' and 'The only consistent markers are small'. Nothing in 7 says explicitly that these are associations, not causes or recipes. The table's claim that explicit songs cluster in some genres isn't in the new text. The curator advice implies a caveat but doesn't state one. |
| R1-7 | yes | resolved | A 'How the knowledge can be used' section adds three uses, for a playlist editor, a product team and a curator. Each says what to do differently, including the popularity use for the curator. |
| R1-8 | yes | resolved | Finding 4 is now 'Popularity within a genre', and 'pop is popular' is no longer a finding. |
| R1-9 | yes | partially_resolved | NMI and ARI have glosses ('0 = unrelated and 1 = identical', '1 = the same clustering every time'). Lift, 'held-out' and 'top quarter' base rates aren't glossed. 'Held-out artists' and 'different cut points' are used without explanation. |
| R1-10 | yes | partially_resolved | The text now says 'Loud, electric music merges across rock, metal, dance and pop. Techno stands apart.' and 'techno separates from EDM and house'. It never names which electronic genres join the loud cluster, though the table claims it does. The contradiction is reduced but not explained. |

## New problems introduced by the revision

- Numbers changed without explanation: 12 clusters became 11, and NMI 0.42 became 0.39. The 7.2 summary may have been re-run or may be inconsistent with earlier sections.
- Finding 3 changed: the old 'quiet tracks are mostly instrumental' became 'instrumental tracks have low valence'. The use-case text says 'Tracks that aren't danceable, or are instrumental, mostly carry low valence', which is lift-based and overstated as 'mostly'.
- The 'Unstable genres (emo, ska, party)' list differs from the previous 'Emo, folk and Indian'. The limits no longer cite 6.1 for this.
- The old limit about the Latin and classical & ambient findings not holding up was replaced by 'No single-genre surprise passed the chance test'. This is less clear and uses unexplained jargon.
- The line 'estimation errors don't explain that' is asserted with no figure or reference.
- 'Use and country labels' replaces 'National and mood labels', and the anime and children's-music examples were dropped. The anime lookup example is gone from the explorer.
- The 'section of the evidence in brackets' wording is garbled.
