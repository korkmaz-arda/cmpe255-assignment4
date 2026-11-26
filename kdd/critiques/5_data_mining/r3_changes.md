# Changes after round 3 critique: KDD · 5. Data Mining

Round 3 was the last critique round (maximum 3). These fixes were made afterwards and checked by the independent verifier (`r4_verify.md`) and the blind judge, with no fourth critique round.

Action is one of: Fixed · Partially fixed · Declined (with reason).

| Issue | Severity | Action | What changed / reason | Where |
|---|---|---|---|---|
| R3-1 | major | Fixed | 3.3 now prints why the song-level rate is 22.1%: per genre the share is 21.8–28.8% (ties), and popular multi-genre songs count once (29.7% vs 20.7%). 5.2 uses the real base rate; the tie method is stated in 3.3. | 3.3 code + text; 5.2 |
| R3-2 | major | Fixed | H3 is kept as stated (upside) and judged on that, and the downside is now reported plainly: live & quiet tracks (315 songs) have lift 0.30, so 'sound matters little' holds for the upside only. Restating H3 two-sided after seeing the results was declined to avoid moving the goalposts. | 5.3 code + text; 6.2 |
| R3-3 | major | Fixed | Added a third table: the 6 lowest and 6 highest subgroups by lift among those significant after correction; it shows the live subgroups and 'explicit AND long' (1.44). | 5.3 code + text |
| R3-4 | major | Fixed | The hypothesis cell prints a verdict per hypothesis and a style-family × cluster table (row %), with a takeaway on which families stay together and which split. | 5.3 code + text |
| R3-5 | minor | Fixed | 5.2 says what changed between the first run (0.42) and the final one (0.40): raw minutes became log-minutes, and the family map was corrected. | 5.2 text |
| R3-6 | minor | Fixed | 5.3c opens with why popularity-0 songs are left out and what it costs G4. | 5.3c text |
| R3-7 | minor | Fixed | Reworded as a plan ('6.1 tests whether 10 and 11 are equally stable') and softened the tercile explanation to 'likely because'. | 5.3a, 5.3b text |
| R3-8 | minor | Fixed | The independence limitation is stated in 5.2 and 5.3c, pointing to the held-out-artist check as the stronger test. | 5.2, 5.3c text |
| R3-9 | minor | Fixed | Every cluster has a hand-written label (e.g. 'quiet ambient & classical', 'mainstream vocal & singer-songwriter'), keyed by a member genre; the automatic description is printed under it. | 5.3 code + text |
| R3-10 | minor | Fixed | Defined 'mixed', named the non-style groups left out of H1, and defined 'likely acoustic/electric' with their cuts. | 5.3b, 5.3c text |
