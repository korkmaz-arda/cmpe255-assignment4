# Verification: SEMMA · 5. Assess, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 08:38 UTC · cost $0.16 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are fixed. Remaining gaps: the boosting-vs-network tie-break is missing; the wide-range example misstates Uluru's width and 'widest' (Cobar, Townsville and Brisbane are wider); the El Niño claim is not evidenced here; there is no rerun note; and the test tables are still shown twice in 5.4. The revision also introduced a count error (23 vs 21 stations too low) and a stale persistence figure in 5.2 (46% vs 44.8%), and it left the analysis in 5.2–5.3 on the full model rather than the deployed morning model.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | The morning model is the deployed model. The 5.4 cutoff table has its KS cutoff (0.165), 0.33 and 0.50 rows next to persistence. 5.1 says it is 'a true forecast'. Caveats: its lead over persistence is not stated in one sentence (the table shows 0.837 vs 0.639), and 0.33 flags 25.9% of test days against persistence's 22.1%, so 'about persistence's volume' is loose. |
| R2-2 | yes | partially_resolved | 5.1 says 'Boosting and the network are effectively tied... ahead by +0.004 (0.000 to 0.008), and the network has a similar KS (0.631 against 0.633)'. No tie-break is stated, although the author's table says one is. The KS comparison is stated but is reversed from the critic's framing (boosting is now ahead on KS). |
| R2-3 | yes | resolved | 'a mix of the arid interior and the south-west (Perth, Pearce RAAF), plus Darwin. So "coastal" alone doesn't explain the weak ones... remains an untested hypothesis.' The coastal/inland median comparison was not added, but it was only optional ('better'). |
| R2-4 | yes | partially_resolved | The text now uses Uluru (15) and Alice Springs (19), but says they 'have the widest ranges, about 0.09 wide'. From the table, Uluru is 0.931–1.000 (0.069), which is not 0.09. Alice Springs is 0.087. Cobar (0.107), Townsville (0.112) and Brisbane (0.107) are wider, so 'widest' is false. |
| R2-5 | yes | resolved | 'the full models 31–39%, the morning model 39%, and climatology 56%'. This matches the table (31.2–38.8; 39.4; 56.0). |
| R2-6 | yes | partially_resolved | 5.5 only says 'a strong El Niño and a dry spring'. This section has no citation and no validation-vs-training rain rate. The author says the support is in 1.3, which I can't check here. |
| R2-7 | yes | resolved | The 5.4 code checks the test period: 'off in the same direction on the test period too: 4 ['NorfolkIsland','Dartmoor','SalmonGums','Perth']'. 5.3 limits the adjustment to those four. The test-period predicted/actual rates are not shown per station, only the flagged list. |
| R2-8 | yes | resolved | SAME_VOLUME is computed on validation (np.quantile(p_morning, 1 - persistence.mean())) and applied to the test period. The row label reads 'persistence's volume, set on validation'. |
| R2-9 | yes | partially_resolved | The share flagged is compared (39.4% vs 46.8%) and the drift is partly attributed to the wetter test period. The one-line note that the notebook was rerun with changed settings is missing. The model names and numbers changed again (leaves=127 trees=300, network epochs=50) with no note. |
| R2-10 | yes | partially_resolved | The raw display(test_table) and display(cut) outputs remain. The markdown tables repeat 4 of 5 and 4 of 6 rows with the same numbers, so only the extra rows and columns were dropped. The author's claim that 'no table is duplicated in full' is technically true, but the duplication persists. |
| R2-11 | yes | resolved | 5.1: 'The morning model uses only what is known by 9 am, so it is a true forecast (1.1). It is the deployed model.' 5.5 explains the full model's window overlap. |
| R2-12 | yes | resolved | The glossary now defines ROC curve, Gini ('AUC rescaled so that 0 is random and 1 is perfect') and Captured response. |

## New problems introduced by the revision

- 5.3 says '23 stations are predicted more than 2 points too low in validation, and 2 too high'. The output lists 21 too low and 2 too high (23 in total, as 5.4 says), so the text contradicts itself.
- 5.2 text still says persistence 'catches 46% of rainy days'. The rerun output says 44.8%. The other stale 5.2 numbers are close but were not rechecked.
- Calibration, lift and station analysis (5.2, 5.3) are on the full model, but the deployed model is the morning model. The station-bias check compares the full model's validation gaps with the full model's test gaps (p_test), yet the limitation is presented as a property of the deployed system.
- The 'beats persistence on every count' claim for the morning model rests on a 0.8-point false-alarm gap (15.0% vs 15.8%). The model issues more warnings than persistence (25.9% vs 22.1%), so this is not an equal-volume comparison.
- The deployed model's KS cutoff misses badly on the test period: 46.8% flagged and 30.8% misclassified, with a drifting cutoff. The text only flags the drift, and it does not say that the headline 5.1 KS cutoff is unreliable for the deployed model.
- The text refers to '(5.4 table)' from inside 5.4 and to '6.2', which this section cannot support. The dropped decile and calibration numbers in 5.3 leave only qualitative text.
