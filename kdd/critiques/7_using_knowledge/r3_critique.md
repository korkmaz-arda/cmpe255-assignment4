# Critique: KDD · 7. Using the Discovered Knowledge, round 3

Critic: `claude-opus-5-5` · 2026-11-26 09:27 UTC · cost $0.17 · prompt: [`r3_prompt.md`](r3_prompt.md) · raw output: [`r3_critique.json`](r3_critique.json) · reviewed: [`r3_input.md`](r3_input.md)

| Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility | Blocking issues |
|---|---|---|---|---|---|
| **9**/10 | **7**/10 | **7**/10 | **8**/10 | **6**/10 | **0** |

> This revision is a real improvement. The rule numbers are now consistent: each confidence divided by its lift gives the same base rate of about 35%. The held-out lifts sit next to each rule, the stability scores and H1's threshold are cited, and the case for dropping the tempo hypothesis is now argued. What still holds the part back is mostly the popularity section. The explorer's popularity page opens with two subgroups that fail the held-out check, and it never says so. The popularity summary gives a lift range of 0.63–0.82 with no per-subgroup figures behind it. Some jargon is still unexplained, both in the printed tables and in two of the limits.

## Methodology checklist

| Item | Status | Evidence |
|---|---|---|
| UK1 | Done | Tool: the Streamlit explorer has three pages, a link, sample output for two pages and a screenshot of the third (7.1). There are three use cases. Documentation: a four-point summary of the knowledge plus a list of limits (7.2). Conflicts with prior beliefs: H1, the tempo expectation and the electronic family are each resolved explicitly. The 'what popular songs look like' page is thinner: its printed default view is not interpreted. |

## Score justifications

- **Methodology coverage (9):** All three parts of step 9 are present and developed. The tool is documented with a link, sample outputs and a screenshot. The loop-back to 6.2 is recorded. Only the popularity page lacks interpretation.
- **Technical soundness (7):** The rule figures check out: confidence divided by lift gives about 0.355 for all four rules. The explicit-lyrics figures match the table (1.296 rounds to 1.30, and 27.2/1.227 gives a 22.1% base rate). Remaining problems: the popularity page's default sort puts subgroups that fail the held-out check first; the 22% base rate for a 'top quarter' is unexplained; the change from 12 to 11 clusters is not explained; and KDD_DIR = Path.cwd() is still only assumed to be the notebook's folder.
- **Evidence & reasoning (7):** Most earlier gaps are closed: held-out lifts, rule shares, stability scores, the H1 threshold and the tempo variance split are all given. Still unsupported: the held-out lift range 0.63–0.82 and the list of four negative subgroups, none of which appear in any printed output. The text also implies the single danceability rule fails under different cut points, without saying so or why.
- **Goal alignment & insight (8):** The use cases tie to the knowledge goals and change what a reader would do. The sombre focus playlist, techno as separate from EDM and house, and the warning that sound can't predict popularity are useful and not obvious. The popularity page leads with findings the report itself treats as unreliable, which weakens the tool for its intended users.
- **Clarity & accessibility (6):** Lift, held-out artists, NMI and ARI are now explained. But the printed tables use WRAcc, Bonferroni, 'lift B', support and 'likely electric' with no gloss and no one-line takeaway. 'Different cut points' and 'single-genre surprises ... with three neighbours' are still unexplained, and 'Labels overlap.' is too terse to tell the reader why it matters.

## Issues

| ID | Dimension | Severity | Location | Problem | Fix |
|---|---|---|---|---|---|
| R3-1 | alignment | major | What the 'What popular songs look like' page lists first: ... likely electric AND loud ... holds False / loud ... holds False | Sorted by WRAcc, the explorer's popularity page opens with two positive subgroups that fail the held-out check. The negative subgroups that 7.2 calls the consistent markers are not shown at all. A curator using the tool would see unreliable findings first, which contradicts the report's own advice. | Make the page sort by replicated subgroups first, or hide those with holds=False by default. Print the four negative subgroups the text relies on. Add a one-line takeaway under the table. |
| R3-2 | evidence | major | Long tracks, energetic instrumentals, energetic long tracks and live recordings are less often in their genre's top quarter (lift 0.63–0.82 on held-out artists | None of these four subgroups appears in any printed output, and there are no per-subgroup figures. The list also changed from round 2 (it now includes 'long tracks' and 'live recordings'). Listing both 'long tracks' and 'energetic long tracks' is redundant unless the figures show why both matter. | Print a table of these four subgroups with their rate, CI, in-sample lift and held-out lift. Cite each held-out lift in the text, or point to the exact 6.1 table. |
| R3-3 | evidence | minor | The instrumental rule and the two-condition versions also hold with different cut points. | This sentence leaves out the danceability rule, which implies it fails the cut-point check. That rule is the headline finding, and the text neither says so nor explains why. | State plainly whether the danceability rule holds under other cut points, give the result, and add a caveat to the headline if it doesn't. |
| R3-4 | soundness | minor | where 1 = the 22% base rate | The outcome is 'top quarter of its genre', which should give a base rate of about 25%. The 22% figure is unexplained; it may come from ties at the cut or from how the cut is defined. | Add one clause explaining why the base rate is 22% rather than 25% (e.g. ties at the 75th percentile). |
| R3-5 | soundness | minor | some differ slightly from earlier drafts because the families were corrected (6.2, loop-backs) | Correcting the families can explain the change in NMI, but not the change in cluster count from 12 to 11, because the clustering doesn't use the families. | Say what changed the cluster count (k selection, seed or features), or confirm that 5.3 and 6.1 also report 11. |
| R3-6 | soundness | minor | KDD_DIR = Path.cwd() | The comment claims this is the notebook's folder, but the working directory depends on how the notebook is launched. If it is run from the repository root, the files are written to ./app, and kdd/app/explorer.py won't find them. | Set KDD_DIR from a fixed project-root marker (e.g. search upward for kdd/), or assert that (KDD_DIR / 'app' / 'explorer.py').exists(). |
| R3-7 | clarity | major | columns 'WRAcc', 'significant (Bonferroni)', 'lift B', 'support', 'likely electric'; 'Single-genre "surprises" can't be tested with three neighbours'; 'different cut points' | The printed tables and two limits use terms a Medium reader can't follow. Neither table has a takeaway line. | Rename or explain the columns (e.g. 'held-out lift'; 'WRAcc = how much a subgroup matters, weighing its size against its lift'). Explain cut points as the thresholds used to call a value 'low'. Rewrite the surprises limit in plain words. Add a one-line takeaway under each table. |
| R3-8 | clarity | minor | **Labels overlap.** | The limit is stated without saying what it affects. | Add an example and its consequence, e.g. 'the same track can appear under several genres, which blurs genre profiles and inflates neighbour similarity.' |

## Top revisions

1. Fix the explorer's popularity page so that replicated subgroups come first or failing ones are hidden by default, and add a takeaway under the table.
2. Print the four negative popularity subgroups with their held-out lifts so that the 0.63–0.82 range and the list can be checked.
3. Explain the jargon in the printed tables and in the cut-point and 'surprises' limits.
4. Say whether the danceability rule holds under other cut points, and explain why the base rate is 22% rather than 25%.
5. Explain the change from 12 to 11 clusters, and make KDD_DIR robust to where the notebook is launched.
