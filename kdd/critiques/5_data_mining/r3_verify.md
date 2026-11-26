# Verification: KDD · 5. Data Mining, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:26 UTC · cost $0.10 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are fixed with evidence in the section: R2-1, R2-2, R2-3, R2-5, R2-6 and R2-8. R2-4, R2-7 and R2-9 are only partly fixed. The popularity-0 rationale is still absent from 5.3. Some cluster names remain uninformative. The non-style groups are not explained here. The revision also introduces unexplained changes in the numbers (base rate 25.2% to 22.1%, family shares, item names) and a few claims with no printed support (live-recordings lift, max lift 1.44).

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | "The 8–14 range is set by the comparison goal, not by the data"; stability deferred to 6.1 (not claimed here); H1 reported with and without singletons: "style only, without one-genre clusters 0.40"; singleton outliers printed and described. |
| R2-2 | yes | resolved | binomtest now used; tables have "95% CI %" and "significant (Bonferroni)" columns; "154 subgroups tested, 47 significant after correction". |
| R2-3 | yes | resolved | "300 songs pin the rate down only to about ±5 points"; confidence reason points to 1.2 ("holds for most covered songs"); 1,000-song check: "8 of the top 8 stay". The confidence reason is only referenced to 1.2, not shown here. |
| R2-4 | yes | partially_resolved | The author says the sentence is in 3.3 and 5.3 text. The 5.3 code comment still reads only "(songs with popularity > 0)". The takeaway says "The base rate is 22.1% (3.3)" and gives no reason why popularity 0 is dropped. The G4 row now cites 3.3. The needed sentence is not visible in this section. |
| R2-5 | yes | resolved | The new cell computes NMI (0.40 in all three variants), H2 "38 of 42" and H3 "largest lift 1.44 (audio-only 1.17)". It prints the numbers but gives no explicit held/not-held verdict in the section. The reply says H1 not supported, but only 6.2 judges it. No cluster × family cross-tab. |
| R2-6 | yes | resolved | The middle-ground count is printed (18). The failed rule is printed: "not found: ['danceability=low => valence=low']". The text names the non-obvious rule (instrumental → low valence) and links it to 7.1 playlists. |
| R2-7 | yes | partially_resolved | Names now add "vs C10: less danceability" and the plural is fixed ("1 genre"). Some names are still weak or odd. C1 and C3 are still near-mirror names ("less loudness" / "more loudness"). C2 "vs C3: less acousticness" is a feature not in its top two. C10 vs C8 names "more acousticness", which repeats the base name. |
| R2-8 | yes | resolved | A takeaway block follows each part (clustering, rules, subgroups with the family table). The dendrogram is truncated (truncate_mode="lastp", p=K) with cluster labels. |
| R2-9 | yes | partially_resolved | The text says "9 style families" and H1 uses style families. The 10-vs-9 inconsistency is gone. The 'mixed' and non-style groups are still not explained in 5.2, and the family table still lists 13 groups. The 3-group breakdown is in 1.1, which is outside this section. |

## New problems introduced by the revision

- The family-table output changed. The 'mixed' share went from 47.1 to 46.8 and the national share from 22.7 to 24.9. The family counts also changed, as 'jazz, blues, soul & funk' went from 27.0 to 21.2. The base rate moved from 25.2% to 22.1% and the audio-only lifts changed, so the data or the pipeline changed. Nothing explains why. A 'likely acoustic'/'likely electric' item rename also appeared silently.
- The 5.2 hypotheses paragraph says the H1 numeric criteria were added after a first run had shown an NMI of 0.42. This reads as a post-hoc admission. The final NMI is 0.40, not 0.42. The paragraph forward-references 6.2, so the H1 verdict is not given in this section.
- The first run's NMI of 0.42 differs from the 0.40 reported now, and the section does not say why.
- The text says audio-only subgroups reach at most 1.17, but the largest overall lift is 1.44. The top-8 table shows a maximum of 1.315, so the 1.44 subgroup is unseen. The claim that all 47 significant effects are small is not shown in the table.
- The 'live recordings' bullet (lift 0.3–0.6, groups of 300–1,200) comes from no printed output. The smallest audio-only lift of 0.30 is the only support, and the 'live' item is never displayed.
- The text says 'with 10 clusters a close second (0.262)', which matches the table. It also says 6.1 finds both equally stable, which cannot be checked here.
- In the new rules takeaway, the 'low danceability → low valence' failure is explained by 'its low band moves with the new cut points'. That explanation is asserted, not shown.
- The first rules table now has renamed items ('likely acoustic', 'instrumental & likely acoustic'). The rules text does not mention this change.
- The stability explanation relies on 6.1, which is outside this section.
