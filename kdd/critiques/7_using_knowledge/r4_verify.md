# Verification: KDD · 7. Using the Discovered Knowledge, round 3 issues checked against round 4 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:34 UTC · cost $0.06 · prompt: [`r4_verify_prompt.md`](r4_verify_prompt.md) · raw output: [`r4_verify.json`](r4_verify.json)

**False 'fixed' claims:** 0

> Six of the eight issues are resolved: R3-1, R3-2, R3-3, R3-4, R3-5 and R3-8. R3-6 and R3-7 are partial. R3-6 still has a silent cwd fallback with no assertion. R3-7 leaves the first table without a takeaway and leaves 'likely electric' unexplained. The revision also adds a few small issues: a duplicate CSV write, unexplained 'post hoc', and a vague chance claim in the surprises limit."

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R3-1 | yes | resolved | Code filters `shown["holds on held-out artists"] == True` and sorts by lift. The printed table lists the negative subgroups (live, long, energetic instrumental, etc.). A takeaway follows: "explicit songs are more often popular, and live recordings, long tracks and energetic instrumentals less often." The app code isn't shown, so the default filter is only described. |
| R3-2 | yes | resolved | The table prints rate, CI, lift and held-out lift for live (0.63), energy=high AND long (0.74), energy=high AND instrumental (0.81), likely electric AND long (0.81) and long (0.82). 7.1 and 7.2 cite each held-out lift. Both long-track subgroups are justified by their different lifts. |
| R3-3 | yes | resolved | "The single-condition danceability rule does not (5.3b), so the robust form of that finding is 'low danceability together with instrumental or slow music'." It states the failure and gives the robust form. |
| R3-4 | yes | resolved | "the usual rate (22%, slightly below a quarter because popular songs listed under several genres count once)". |
| R3-5 | yes | resolved | "the duration feature became log-minutes, which changed the genre profiles and so the number of clusters (12 to 11); and the families were corrected, which changed the agreement". |
| R3-6 | yes | partially_resolved | KDD_DIR now searches `[Path.cwd(), Path.cwd()/"kdd"]` for the notebook file, which fixes the repo-root case. The fallback is still Path.cwd() with no assert that the notebook was found. The comment above it is unchanged and still says KDD_DIR is the notebook's folder. In Colab the notebook file may not be present, so the fallback is used silently. |
| R3-7 | yes | partially_resolved | Columns are renamed to 'held-out lift' and 'holds on held-out artists'. Cut points are defined. The surprises limit is reworded. Takeaways exist for the second table, but the first table has none. WRAcc is no longer shown, and the explanation of lift and WRAcc in the app isn't visible. 'Likely electric' still appears unexplained in the table. 'Post hoc' is unexplained jargon. |
| R3-8 | yes | resolved | "The same track can sit under several genres (18% of track IDs), which blurs genre profiles and pulls overlapping genres together on the map." |

## New problems introduced by the revision

- The code writes genres.csv twice. The first write is redundant, and the second adds cluster_label from the undefined-in-section `short_label`.
- 'post hoc' is used twice (live recordings) without explanation. This is new jargon for a Medium reader.
- The sentence about the 'surprises' limit says 'by chance alone... often all come from other families'. This is a claim with no figure given.
- The 7.2 text says 'The figures are in the subgroup table of 6.1', but 7.1 now prints them. This is a minor redundancy.
- Text says lift 1.30 for explicit, but the table's explicit lift on held-out is 1.30 only for 'explicit'. This is consistent, but the printed lift is 1.23 in-sample. This is fine, so no real conflict.
- The 7.1 text says 'the second table above' shows confirmed groups, but the table also contains positive 'energy=high AND explicit' and 'likely electric AND explicit'. The takeaway mentions only 'explicit'. This is minor.
