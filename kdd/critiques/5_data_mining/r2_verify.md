# Verification: KDD · 5. Data Mining, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:51 UTC · cost $0.08 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Fixed fully: R1-5, R1-6, R1-8. Partially: R1-1, R1-2, R1-3, R1-4, R1-7. Most partial verdicts depend on content deferred to 3.3, 6.1 and 6.2, which I can't verify here. In-section takeaways for the rule and subgroup tables are still missing. New problems: duplicate cluster names (C9 and C10), singleton clusters, an inconsistent family count (10 vs 11), and hypotheses that are never evaluated in this section.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | partially_resolved | 5.2 says silhouette 0.22–0.27 'so the cluster structure is weak and 6.1 tests its stability'; K=11 chosen. But the stability check (ARI 0.56 etc.) and 6.1 are not in this section, so it is not verifiable. The range is still restricted to 8–14, so the circularity remains. The silhouette for K=11 (0.267) beats K=5 (0.268) only by a hair, and K=4 (0.266) is nearly identical. 'Coarser cuts score about the same' is correct, but the earlier justification for the range was dropped. |
| R1-2 | yes | partially_resolved | The target is now 'top quarter WITHIN the song's genre' (pop_rank), and the family table is labelled 'confounded by how the collector sampled genres'. Duplicate handling is deferred to 3.3 and not shown. There are no CIs or permutation p-values here (claimed to be in 6.1). Family is no longer a condition, and no within-family run is shown. |
| R1-3 | yes | partially_resolved | The popularity-0 rationale is deferred to 3.3; the code comment says only 'songs with popularity > 0'. Thresholds have one-line reasons ('common defaults… at least halves the uncertainty', '300 songs ≈ 0.4%'). Support 3% ≈ 2,400 is now consistent with the 76k base. There is no sensitivity check for the subgroup or lift thresholds. The only check is the tercile cut for rules. |
| R1-4 | yes | partially_resolved | Pruning is implemented (42 rules, 4 cross rules) and the cross rules are listed separately. But the author claims 6.2 names the non-obvious findings, and that is not in this section. The 4 cross rules are all about valence=low and are still the known danceability–valence link. The 'high valence/long tracks under-represented' finding appears in the table without comment. |
| R1-5 | yes | resolved | H1: 'NMI around 0.5'; H2: 'more than half the rules'; H3: 'no subgroup with a lift above 1.5'. All are testable. NMI is never computed in this section, although it is imported (as is ARI). |
| R1-6 | yes | resolved | A scatter on PC1/PC2 coloured by cluster, with labelled genres (LABEL) and the title 'The same map coloured by data-driven cluster'. |
| R1-7 | yes | partially_resolved | Clusters are named by their top features, and the dendrogram and map have takeaway-style titles ('genres that join low down sound alike'). Rule and subgroup tables have no takeaway sentences in this section; the author defers them to 6.2. The dendrogram is still 114 labels at font size 7. |
| R1-8 | yes | resolved | Rule is now the index and printed in full. The comment says 'mean of its genres' scaled profiles'. The unused `table` argument is gone from subgroups(). |

## New problems introduced by the revision

- Duplicate cluster names: C9 and C10 are both 'high acousticness & low energy'. C2 and C3, and C1 and C3, are nearly identical names. The names do not distinguish the clusters.
- Singleton clusters are reported as '1 genres' (C5 grindcore, C11 comedy). Black-metal moved into the 34-genre C4, so the earlier 2-genre cluster is gone. K=11 includes two singleton clusters, which supports the weak-structure concern.
- The code prints silhouette 0.22–0.27 and the 5.2 text says 'Coarser cuts score about the same'. K=5 (0.268) actually scores slightly higher than the chosen K=11 (0.267). The choice rests on the range restriction, which is now stated only as 'the resolution of G2'.
- The text says the human map has '10 style families', while the old text said 11 and the author's table says 11 clusters / 11 families. The family table shows 13 families including non-style ones. The count is inconsistent.
- H1 (NMI ~0.5), H2 (more than half the rules are intensity) and H3 (lift > 1.5) are not evaluated anywhere in this section. H2 can be checked here: intensity rules are 38 of 42, so H2 is clearly true, but this is not stated. H3 holds (max lift 1.24), also unstated.
- Subgroups no longer include family. Findings are now weak (max lift 1.24, WRAcc 0.004), and there is no CI, so the effects may be noise or small. The text under 'Least often popular' has no interpretation.
- The tercile robustness check says 3 of 4 cross rules survive, but it does not say which rule failed.
- The rules table no longer reports the 26-rule count for the non-intensity-conclusion list. The 'cross' definition changed to no intensity item on either side, which leaves only 4 rules and shrinks G3 coverage.
