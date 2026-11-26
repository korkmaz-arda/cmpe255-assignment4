# Blind judgement: CRISP-DM · Whole notebook, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 10:53 UTC · cost $1.42 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 8 | 9 | 9 | 7 |
| B (first version (round 1)) | 8 | 6 | 7 | 7 | 7 |

## Key differences

- A adds a fairer per-night flat baseline and argues why the per-booking rate is biased low on test nights. Its quoted savings fall to 31–36% (logistic) and 19–25% (boosting). B reports only the flattering 35–49% figures.
- B's reminder power calculation ignores that 93% of the top-risk decile are blocks, Non Refund or groups. A computes a design effect of about 19 and redesigns the test around individual guests.
- A adds a separate, agent-randomised test of release terms for tour-operator blocks, a non-obvious action tied to objective 3.
- B is inconsistent on scoring time: 1.1 and 1.3 say 'the moment a booking is made', but 3.3 says end of day. A records the scope change in Phase 1.
- A's business alarm fires for the city hotel against the fairer baseline, showing a real weakness. B's never fires.
- A's executive summary is bulleted, states the caveats, and puts the scorecard first. B's summary is one dense paragraph, though B is more concise overall.

## Rationale

The two notebooks are identical through Phase 4. In Phase 5–6, A fixes a real soundness flaw in B: B's reminder test is sized as if the top-risk bookings were independent, but they are mostly blocks that cancel together. A also adds a fairer baseline that honestly shrinks the headline savings, and keeps the scoring-time scope change consistent across the notebook. A is longer, but the extra content changes the conclusions and the pilot design, so A is better overall.
