# Verification: KDD · 7. Using the Discovered Knowledge, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 09:26 UTC · cost $0.05 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are fixed, notably R2-3, R2-4, R2-5, R2-6, R2-9 and R2-10. R2-1, R2-2, R2-7 and R2-8 are only partial. The notes on the cluster change and the five missing held-out checks are thin, some jargon is still unglossed, and Path.cwd() isn't guaranteed to be the notebook folder. The revision also adds some inconsistencies, such as the printed subgroup table not matching the 'consistent markers' claim.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | partially_resolved | Now 11 clusters, NMI 0.40 with note 'some differ slightly from earlier drafts because the families were corrected (6.2, loop-backs)'. But the earlier version said NMI 0.39 and the critic's concern was 12 vs 11 and 0.42. The note explains drift, but the author's table says 'NMI 0.40' while the OLD text had 0.39; the 12→11 change is not explicitly explained. Match to 5.3/6.1 can't be verified here. |
| R2-2 | yes | partially_resolved | Held-out lift shown (2.30, 1.79) and the rule table printed. But the 7.2/7.1 text doesn't say why 5 of 42 rules lack a held-out check; it only prints '37 of 42'. The explanation is deferred to 6.1 (not visible). |
| R2-3 | yes | resolved | '80% of low-danceability tracks are low in valence ... so are 63% of instrumental tracks'; 7.1: '63% of instrumental tracks are low in valence'. Shares given, 'mostly' dropped. |
| R2-4 | yes | resolved | 'energetic instrumentals, energetic long tracks and live recordings...' and 'These are associations within genre, not recipes for popularity.' Minor: 'long tracks' and 'live recordings' added, and explicit is dropped from the curator bullet. |
| R2-5 | yes | resolved | '92% of its variation lies within genres (4.2), and octave errors, which are rare (1.2%), don't explain that.' |
| R2-6 | yes | resolved | 'emo stays with its cluster-mates in 16% of resamples, ska and party in 31% (6.1)'; 'H1 (... NMI about 0.5) was wrong: NMI is 0.40.' |
| R2-7 | yes | partially_resolved | Held-out artists glossed; 'lift 1 = the 22% base rate' and '30% more often' given; examples sleep and swedish added. Still not glossed: 'different cut points' and the 'chance test' (the latter was removed and replaced by 'can't be tested with three neighbours', which is itself unexplained). 'Single-genre surprises' is also unglossed. |
| R2-8 | yes | partially_resolved | OUT = KDD_DIR / 'app' with KDD_DIR = Path.cwd(). But Path.cwd() is not guaranteed to be the notebook folder; the comment just asserts it. The run command now says 'from the repository root', which is consistent. |
| R2-9 | yes | resolved | Link [`app/explorer.py`](app/explorer.py) added; rule and subgroup page tables printed. Author honestly says no new screenshots and the printed output substitutes. Anime lookup is still absent. |
| R2-10 | yes | resolved | 'merges across rock, metal and much of electronic dance (drum and bass, dubstep, hardstyle, trance)... EDM and house sit with the danceable genres.' Lead-in reworded to 'The section with the evidence is given in brackets.' |

## New problems introduced by the revision

- Subgroup table printed in 7.1 shows 'likely electric AND loud' and 'loud' with holds=False, and the top-by-WRAcc rows are positive-lift subgroups. The 7.2 summary doesn't mention these, and says the consistent markers are all negative, which is a mismatch with what the page lists first.
- Text says 'Both hold on held-out artists and under different cut points' was narrowed to 'The instrumental rule and the two-condition versions also hold with different cut points', which implies the danceability rule does not. No explanation is given.
- Popularity lift range 0.63–0.82 on held-out artists is given with no per-subgroup figures. The earlier 0.78–0.81 was in-sample. The change is unexplained.
- Limit 'Single-genre surprises can't be tested with three neighbours' is new jargon with no explanation (replaces the 'chance test' bullet).
- Explicit lyrics: 7.1 curator bullet drops it, and 7.2 says lift 1.30 (held out) while the printed table shows in-sample 1.227. Both are labelled differently but the 22% base rate vs the table's 'rate %' of about 22.1 is not shown.
- 'KDD_DIR = Path.cwd()' is described as the notebook's folder, but the earlier run command from repository root plus cwd=kdd/ assumptions can still conflict if the notebook is run from the root.
