# Changes after round 2 critique: KDD · 7. Using the Discovered Knowledge

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R2-1 | major | Fixed | Re-ran end to end; every figure in 7.2 is from this run (11 clusters, NMI 0.40), with a note that figures differ slightly from earlier drafts because the families were corrected. | 7.2 text |
| R2-2 | major | Fixed | Held-out lift is given next to each rule (2.30 and 1.79); 7.1 prints the explorer's rule table with 'lift B'; 6.1 lists the five rules without a held-out check and why. | 7.1 code; 7.2; 6.1 |
| R2-3 | major | Fixed | Gives the confidence for both rules (80% and 63%) and words them as shares. | 7.1, 7.2 text |
| R2-4 | minor | Fixed | Uses the exact subgroup definitions and adds 'associations within genre, not recipes for popularity'. | 7.1 text |
| R2-5 | minor | Fixed | Gives the within-genre share for tempo (92%) and cites the octave-error check (1.2%, 4.2). | 7.2 text |
| R2-6 | minor | Fixed | Cites the stability scores (emo 16%, ska and party 31%, 6.1) and H1's threshold (NMI about 0.5). | 7.2 text |
| R2-7 | major | Fixed | Glossed lift, held-out artists and the chance test; gave a use label (sleep) and a country label (swedish). | 7.2 text |
| R2-8 | minor | Fixed | OUT is set from one KDD_DIR variable, and the text gives the run command from the repository root; the app finds its files relative to itself. | 7.1 code + text |
| R2-9 | minor | Partially fixed | Added a real link to app/explorer.py and sample output of the rules and popularity pages printed from the exported files. No new screenshots: the genre page screenshot is kept. | 7.1 |
| R2-10 | minor | Fixed | Names the electronic genres in the loud cluster (drum and bass, dubstep, hardstyle, trance) and says EDM and house sit with the danceable cluster; lead-in reworded. | 7.2 text |
