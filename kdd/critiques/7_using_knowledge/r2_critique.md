# Critique: KDD · 7. Using the Discovered Knowledge, round 2

Critic: `claude-opus-5-5` · 2026-11-26 06:52 UTC · cost $0.15 · prompt: [`r2_prompt.md`](r2_prompt.md) · raw output: [`r2_critique.json`](r2_critique.json) · reviewed: [`r2_input.md`](r2_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **8**/10 | **6**/10 | **6**/10 | **8**/10 | **6**/10 | **0** |

> Phase 7 now covers all of Fayyad step 9: a working export with a join check, a screenshot of the explorer, three use cases for specific readers, a summary with numbers, conflicts with prior beliefs reframed as the author's own hypotheses, and limits. Real fixes: R1-3, R1-4, R1-7 and R1-8. The main weaknesses are these. The headline numbers changed without explanation (11 vs 12 clusters, NMI 0.39 vs 0.42). The rules are said to hold on held-out artists, but no held-out figures are shown. Some use-case wording goes beyond the figures ('mostly carry low valence', dropping 'energetic'). The revised text also adds jargon that a Medium reader can't follow.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| UK1 | Done | Tool: 7.1 export code with output, the explorer's three pages described, one screenshot. Documentation: 7.2 summary and limits. Conflicts with prior beliefs: three resolved conflicts (H1, the tempo assumption, the electronic family). Still thin: the explorer code isn't shown or linked, and only one of its three pages is shown. |

## Score justifications

- **Methodology coverage (8):** All three parts of step 9 are present and developed. The tool is still thinner than it should be: no link to the code, and only one page shown.
- **Technical soundness (6):** The rules join is now correct and checked. But the headline figures (11 clusters, NMI 0.39) differ from round 1 with no explanation, so they may not match earlier sections. The use-case text misstates the subgroups by dropping 'energetic'. The output paths are still relative to the working directory.
- **Evidence & reasoning (6):** Most findings now carry a figure, which is a clear improvement. Still unsupported: the rules 'hold on held-out artists' (no held-out lift shown), 'mostly carry low valence', 'estimation errors don't explain that', the list of unstable genres, and why H1 counts as wrong at NMI 0.39.
- **Goal alignment & insight (8):** Each use case ties to a knowledge goal and says what to do differently. The 'focus playlists will sound sombre' point and the warning that popularity can't be predicted within a genre are useful and not obvious.
- **Clarity & accessibility (6):** NMI and ARI are now glossed. Lift, held-out, cut points, 'chance test', 'single-genre surprise' and 'use labels' are not, and the examples that made these points concrete were dropped. The summary's lead-in sentence is garbled.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R2-1 | soundness | major | it groups the 114 labels into 11 clusters ... (NMI 0.39 ...) | Round 1 reported 12 clusters and NMI 0.42. The changes table doesn't mention or explain the change, so these numbers may not match sections 5.3 and 6.1. | Re-run the notebook end to end and check that every figure in 7.2 matches the cited section's output. Add a note explaining the change (e.g. a new seed or a changed k). |
| R2-2 | evidence | major | Both hold on held-out artists and under different cut points. | No held-out lift or confidence is shown, even though the export computes 'lift B'. Five of the 42 rules got no held-out check, and the text doesn't say why. | Give the held-out lift next to each rule (e.g. 'lift 2.3, held-out 2.1'). Explain why 5 rules have no held-out value. |
| R2-3 | evidence | major | Tracks that aren't danceable, or are instrumental, mostly carry low valence | 'Mostly' is backed by an 80% confidence for low danceability only. No confidence is given for instrumentals, just lift 1.8. A lift above 1 does not mean a majority. | Report the confidence for the instrumental rule. Then either say 'are more likely to carry low valence' or give the actual share. |
| R2-4 | soundness | minor | The only consistent markers are small, such as explicit lyrics and shorter, non-instrumental tracks. | The summary's subgroups are 'energetic instrumentals and energetic long tracks'. The use case drops 'energetic', which turns a narrow subgroup into a general rule. It also gives no caveat that these are associations, not causes (R1-6 is only partly fixed). | Keep the exact subgroup definitions. Add: 'These are associations within genre, not recipes for popularity.' |
| R2-5 | evidence | minor | It varies more within genres than between them, and estimation errors don't explain that. | The claim about estimation errors has no figure or reference. | Give the within- vs between-genre variance ratio and cite the check that rules out estimation error, or drop the clause. |
| R2-6 | evidence | minor | Unstable genres (emo, ska, party) / Our hypothesis H1 (moderate agreement ...) was wrong. | The list of unstable genres changed from round 1 (emo, folk, Indian) with no stability figures or section reference. The verdict on H1 doesn't say what NMI threshold H1 set for 'moderate'. | Cite each unstable genre's stability score from 6.1. State H1's threshold (e.g. 'NMI ≥ 0.5') so 'wrong' can be checked. |
| R2-7 | clarity | major | No single-genre "surprise" passed the chance test. / under different cut points / lift 1.25 / held-out artists / Use and country labels | Lift, held-out artists, cut points, 'chance test', 'single-genre surprise' and 'use labels' are not explained. The examples (anime, children's music) that made these points concrete were removed. | Add a short plain gloss for each, e.g. 'lift 1.25 = 25% more often than the 25% base rate' and 'held-out artists = artists not used to find the rule'. Bring back one example of a use label and one of a country label. |
| R2-8 | soundness | minor | OUT = Path("app") ... `streamlit run kdd/app/explorer.py` | The notebook still writes to a path relative to the working directory, while the run command assumes a kdd/ root. The comment says 'next to this notebook', which isn't guaranteed. | Set OUT from a single project-root variable and make the run command consistent with it. |
| R2-9 | evidence | minor | The app code is in kdd/app/explorer.py (linked). | The text names the file but doesn't link to it. Only one of the three pages has a screenshot, and the anime lookup was dropped. | Add a real link to explorer.py, plus a screenshot or a sample output for the rules and popularity pages. |
| R2-10 | clarity | minor | Loud, electric music merges across rock, metal, dance and pop. / section of the evidence in brackets | 'Dance' doesn't say which electronic genres join the loud cluster, so the tension with techno remains. The lead-in phrase is garbled. | Name the specific genres that join the loud cluster (e.g. edm, house). Reword to 'The section with the evidence is given in brackets.' |

## Top revisions

1. Reconcile 11 clusters and NMI 0.39 with the outputs of sections 5.3 and 6.1, and explain the change from round 1.
2. Show held-out lift for each rule and explain the 5 rules that have no held-out check.
3. Match the use-case wording to the evidence: replace 'mostly' with the real confidence, keep 'energetic' in the subgroups, and state that these are associations, not causes.
4. Gloss lift, held-out, cut points and the chance test in plain words, and bring back one concrete example of a label that describes a use or country rather than a sound.
5. Link explorer.py, show the other two pages, and set the export path from a single project root.
