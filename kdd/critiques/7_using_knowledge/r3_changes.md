# Changes after round 3 critique: KDD · 7. Using the Discovered Knowledge

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | The explorer's popularity page now shows only groups confirmed on held-out artists by default, sorted by lift, with the negative subgroups listed; 7.1 prints exactly that table and adds a takeaway. | app/explorer.py; 7.1 code + text |
| R3-2 | major | Fixed | The 7.1 table shows these subgroups with rate, CI, lift and held-out lift, and 7.2 cites each held-out lift and points to 6.1's table. 'Long tracks' and 'energetic long tracks' both stay because both pass with different lifts (0.82, 0.74). | 7.1 code; 7.2 text |
| R3-3 | minor | Fixed | 7.2 now says the single-condition danceability rule fails the cut-point check and gives the robust form of the finding. | 7.2 text |
| R3-4 | minor | Fixed | Added the reason the base rate is 22%: popular songs listed under several genres count once. | 7.2 text |
| R3-5 | minor | Fixed | 7.2 says the cluster count changed (12 to 11) because duration became log-minutes, which changed the profiles; the family correction changed only the agreement figures. | 7.2 text |
| R3-6 | minor | Fixed | KDD_DIR is found by looking for the notebook in the working folder or in kdd/, not assumed. | 7.1 code + text |
| R3-7 | major | Fixed | Column names are now 'held-out lift' and 'holds on held-out artists' in the notebook, the exported files and the app; the app explains lift and WRAcc; cut points and the surprises limit are reworded in plain words; both tables have takeaways. | 7.1, 7.2; app/explorer.py |
| R3-8 | minor | Fixed | The limit now gives the share (18% of track IDs) and the consequence (blurred profiles, overlapping genres pulled together). | 7.2 text |
