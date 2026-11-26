# Verification: SEMMA · 4. Model, round 1 issues checked against round 2 version

Verifier: `claude-sonnet-5-5` · 2026-11-26 06:44 UTC · cost $0.12 · prompt: [`r2_verify_prompt.md`](r2_verify_prompt.md) · raw output: [`r2_verify.json`](r2_verify.json)

**False 'fixed' claims:** 0

> Eight of ten issues are resolved. R1-3 is partial: the \"imputing and flagging helps\" overclaim remains. R1-9 is partial: 4.6 never states the champion's misclassification against persistence's. The revision adds an unrequested morning-model block and a 0.901/0.902 rounding mismatch.

| Issue | Claimed fixed | Verdict | Evidence |
|---|---|---|---|
| R1-1 | yes | resolved | Text now says "More trees help a little at 31 leaves (0.9000 → 0.9008) and at 63 leaves (0.9013 → 0.9015)". It adds 127 leaves: "127 adds nothing (0.9014 against 0.9013)". Learning rate is still fixed at 0.05, and the champion has 600 trees, the top of the trees grid. "Gains from trees have flattened" is therefore only lightly supported. |
| R1-2 | yes | resolved | The code prints fit times from `results`. The text says "Both take about 5–6 seconds to fit", which matches the 5.9 s boosting and 4.6 s network figures in the output. |
| R1-3 | yes | partially_resolved | The drop test now runs on logistic regression too, and both gaps have block-bootstrap intervals (+0.0046 and +0.0104). But the conclusion still reads "imputing and flagging them helps the models that need complete inputs". The test only shows the inputs carry signal. It never compares imputed-and-flagged against imputed alone. |
| R1-4 | yes | resolved | The grid is extended to depths 12, 15 and None, and AUC plateaus at about 0.854. The text says "plateaus from depth 10 to unlimited depth". min_samples_leaf was not tuned, but the plateau is reported. |
| R1-5 | yes | resolved | Three extra seeds were run: "network: mean 0.8988, range 0.8984-0.8995; boosting: mean 0.9015". The champion is picked on the seed means and the text reports both. |
| R1-6 | yes | resolved | The over-fitting claim is gone. The text now says "More epochs (50) gave no gain." |
| R1-7 | yes | resolved | The output prints "training AUC 0.8773 vs validation AUC 0.8766". The text says "regularisation makes little difference with this much data". |
| R1-8 | yes | resolved | Temp9am is no longer in the top ten. The collection flags are explained, and the text adds "As 2.3 warned, coefficients of correlated inputs shouldn't be read one by one as causes." |
| R1-9 | yes | partially_resolved | An 'always dry' row is added (21.2% against persistence's 22.8%), and the text says persistence "misclassifies *more* days than doing nothing". Section 4.6 still never states the champion's yes/no error (about 13%) against persistence's 22.8%. It only compares AUC. The 5.4 mention is outside this section. |
| R1-10 | yes | resolved | Rules now show merged ranges and "Rainfall <= 2.7 mm". There are one-line glosses for odds ratio, C, depth, leaves and epochs. A plain-language rules table is added. The 3.5 reference is restated in a clause. |

## New problems introduced by the revision

- New unrequested "nowcasting" morning-model block (sp.MORNING) is scope creep. "Nowcasting" is new jargon. The claim that part of the 0.06 AUC gain is "rain already under way inside the target window" is speculation with no test.
- Rounding inconsistency: the code output prints "champion 0.901", but the text says "0.902 for the afternoon champion" and "validation AUC 0.902" in the heading.
- The champion (63 leaves, 600 trees) sits at the top of the trees grid, and the learning rate is still fixed. The text's "grid brackets the best setting" is limited to the leaves axis.
- The simplified rules table in 4.3 drops 3 of the 8 leaves (21%, 39%, 53%) without saying so.
