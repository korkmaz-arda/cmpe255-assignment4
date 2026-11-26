# Verification: SEMMA · 5. Assess, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:44 UTC · cost $0.13 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 1

> 10 of 12 issues are resolved: R1-1, R1-2, R1-3, R1-4, R1-5, R1-6, R1-8, R1-9, R1-10 and R1-12. R1-11 is partial, because the raw-output and markdown tables are still duplicated. R1-7 is not resolved in this section: there is no boosting-vs-network range or tie statement, and the ordering sentence now omits KS, where the network is ahead. The revision also adds unrequested morning-model material and a few loosely supported claims."}

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | "At the KS cutoff of 0.16 it catches almost twice as much rain (85%), but at the cost of more false alarms (24% against 16%)." A same-volume row (cutoff 0.37: 67.0% caught, 9.4% false alarms vs persistence 44.3% and 16.1%) was added. |
| R1-2 | yes | resolved | "equal weight to the two error *rates*... treats one missed rainy day as costly as about **3.7 false alarms**"; the printed line gives 3.7. 5.5 is now consistent. |
| R1-3 | yes | resolved | Each model now has its own KS cutoff and a "days flagged %" column. Text: "Climatology, at its cutoff of 0.19, flags 56% of days". The old claim that it flags nearly every day is gone. |
| R1-4 | yes | resolved | The station table has a "rainy days" column and week-resampled 95% ranges (AliceSprings 19 rainy days, 0.903–0.991). The coastal explanation is now "A *hypothesis*... It is not tested here." No coastal/inland grouping was added, but the fix allowed either option. |
| R1-5 | yes | resolved | A dot plot of all 48 stations with persistence is added, with predicted % and actual % columns. The code prints the lists of under- and over-predicted stations. The text says "21 stations are predicted more than 2 points too low... Penrith (−9.8)... Only 2 ... too high"; the printed list does have 21 names. |
| R1-6 | yes | resolved | An "always dry" row is in the test tables (22.9%). Text: "Persistence misclassifies more days (25.2%) than 'always dry' (22.9%)... misclassification flatters doing nothing." |
| R1-7 | yes | not_resolved | This section has no boosting-minus-network range and no tie statement. The author points to 4.6, which can't be checked here. The text now says the order is the same "on AUC, Gini and Brier", which quietly drops KS, where the network (0.633) is above boosting (0.630). The champion choice is still not shown as effectively tied. |
| R1-8 | yes | resolved | The outputs print "Melbourne: 5" and "Validation: mean predicted 0.196 vs actual 0.212; rainy days caught at cutoff 0.16: 83%, at 0.5: 55%". |
| R1-9 | yes | resolved | Both charts get "axes[0].scatter(... label='persistence (one yes/no rule)')" and the same for axes[1]. The text compares it with the champion's top 20% (46% vs 65%). |
| R1-10 | yes | resolved | "The cutoff (0.16) was chosen on the earlier fit's validation scores. The test calibration below shows the refit didn't shift the probabilities, so the cutoff carries over." The mean prediction (22.5% vs 22.9%) is printed. |
| R1-11 | yes | partially_resolved | A glossary was added (AUC, Gini, KS, Brier, misclassification, lift). The duplication remains: 5.4 still has the raw test table and a markdown version, and the raw cutoff table and a markdown version. 5.1 and 5.2 also have raw output plus summary text. The claim "kept only short summary tables" isn't borne out. |
| R1-12 | yes | resolved | "**By station** (48 stations with at least 100 validation days; Melbourne has only 5..." |

## New problems introduced by the revision

- Scope creep: a "morning model" (p_morning, morning_final), a nowcast limitation, a by-year AUC split and an El Niño claim were added. None were requested. The morning model's inputs come from other sections, so it can't be checked here.
- "each model flags about a third of all days" is loose. Persistence flags 21%, the tree 37% and the morning model 41%.
- "One validation year, an El Niño year with a dry spring" is asserted with no evidence in the section.
- "Stations with few rainy days, like Mildura (32), have wide ranges" is weakly supported. Mildura's range (0.879–0.957) is not wider than most. Uluru (15) and Alice Springs (19) are the clear wide cases.
- Model names and numbers changed from the earlier version (trees=600, network (32,), tree depth=15, AUC 0.901 vs 0.902). That is probably a rerun, but it is unexplained here.
- 5.1 cites "As 4.1 showed" for the misclassification point. This can't be verified in this section.
