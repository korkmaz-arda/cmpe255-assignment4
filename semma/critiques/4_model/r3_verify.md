# Verification: SEMMA · 4. Model, round 2 issues checked against round 3 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 08:38 UTC · cost $0.12 · prompt: [`r3_verify_prompt.md`](r3_verify_prompt.md) · raw output: [`r3_verify.json`](r3_verify.json)

**False 'fixed' claims:** 0

> Most issues are resolved. R2-6 is only partly fixed: the tree depth and leaf count are printed, but depth 15 is still chosen. R2-8 is partly fixed: nowcasting is defined, but the target window is not restated. New problems: the persistence misclassification figure is inconsistent (22.7% vs a hardcoded 22.8%), the champion naming is muddled because the deployed model is now the morning one, and the champion now sits at the grid edge (127 leaves) with no bracketing check. The odds-ratio discussion was also trimmed.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R2-1 | yes | resolved | "They carry real signal where they are recorded. This test doesn't show whether the *flags* add anything on top of the imputation, so we don't claim that." |
| R2-2 | yes | resolved | Morning vs persistence +0.190 (0.177–0.202) labelled 'the like-for-like comparison'; full vs persistence +0.248 in table; 'The deployed model: the morning model'. Minor: the +0.248 isn't restated in the prose next to +0.190, and the 'carry into step 5' claim can't be checked here. |
| R2-3 | yes | resolved | "How much of the 0.058 is the day developing, and how much is rain already falling, isn't tested here." |
| R2-4 | yes | resolved | Headline is printed from results[CHAMPION]['AUC'] at 4 decimals; text says 0.9021 and the output shows 0.9021. |
| R2-5 | yes | resolved | 4.5 code comment and bullet: 'Boosting... is deterministic'. 4.6: network mean 0.8975, 'so its first run (0.8984) was a lucky draw'. The seed-rerun code still includes boosting, but that is harmless. |
| R2-6 | yes | partially_resolved | The tree's actual depth and leaves are printed (15, 350), and an explicit rule is stated. But the rule picks depth 15, not the shallower plateau (10 or 12) the critic suggested. The text also says 'All of them are within noise', which sits awkwardly with picking by a 0.0005 margin. The claim that the 200-day minimum limits growth is no longer stated, and min_samples_leaf is still untuned. |
| R2-7 | yes | resolved | The table now lists all eight leaves, 'all eight leaves'. |
| R2-8 | yes | partially_resolved | Nowcasting is defined: '*nowcasting* (describing rain that has already begun)'. But 'gust_filled' is only glossed as 'The "filled" gust flag... marking stations without gust instruments'. The target window (9 am today to 9 am tomorrow) is not restated; the text only says 'before the window starts' and cites (1.1). |
| R2-9 | yes | resolved | "At the 0.5 cutoff, the full model gets 13.2% of validation days wrong, against 22.8% for persistence and 21.2% for 'always dry'." |
| R2-10 | yes | resolved | "The learning rate is fixed at 0.05, so 'best' holds at that rate. The top settings differ by less than 0.002, which is noise." The bracketing claim was dropped. |

## New problems introduced by the revision

- Persistence misclassification is inconsistent: 4.1 now shows 22.7% (AUC 0.654), but the 4.6 code string and text hardcode 'persistence 22.8%'.
- The champion changed to 127 leaves/300 trees, the largest grid value and at the grid edge. This contradicts the removed 'bracketed' claim and invites the same question for leaves. The text also says 127 beats 63 by 0.0015 while calling it noise, yet the champion is chosen on it.
- Champion label is inconsistent. 4.6 calls it 'The full-model champion', but the deployed model is the morning model. The 'Champion family:' print and the 'champion minus ...' bootstrap rows refer to the reference full model, which is confusing.
- Code leftover: champ_spec = BOOSTS.get(CHAMPION, (63, 300)) is used for the reduced-inputs test, but the stated champion is 127/300 (fine). The 'with inputs minus without' test compares val_pred[top_boost] (127 leaves) against p_red, so that is consistent. The morning grid does not include 127 leaves, so it is not searched like the full model.
- The logistic model now uses imputed_inputs(linear=True) and the network does too. These are new, undefined-here options (3.5). The odds ratios were changed from 10 listed items to a vague sentence, and the earlier discussion of the pressure sign flip and the humidity ×3.83 jump was dropped without comment.
- Network seed text: the chosen network is now 50 epochs, but the 4.4 statement 'All four settings land at AUC 0.896–0.898' sits next to the phrase 'depends on random seed', and the rerun range (0.8964–0.8982) overlaps the other settings. The network-vs-boosting lower bound of 0.000 is described as 'ahead, but only just', which is a fair reading.
