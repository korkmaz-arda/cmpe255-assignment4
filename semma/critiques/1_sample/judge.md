# Blind judgement: SEMMA · 1. Sample, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 09:17 UTC · cost $0.18 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 9 | 9 | 9 | 7 |
| B (first version (round 1)) | 7 | 5 | 5 | 6 | 8 |

## Key differences

- A works out when each input is known (3 pm readings, Sunshine/Gust and MaxTemp fall inside the target window) and defines a 9 am-only deployed model. B keeps all inputs while framing the use as a decision the evening before, which is an unchecked timing-leakage risk.
- B wrongly says rows without a target are the last day before a gap. A shows 3,251 of 3,267 are a missing next-day rain reading, and finds Melbourne's target missing for nearly all of 2015.
- A flags that days after a missing rain reading show rain 47% of the time (likely multi-day totals). B misses this.
- A adds a station-mix reweighting check across partitions and a persistence baseline on every partition, showing the rule is less accurate than always predicting 'dry'.
- A verifies the MD5 fingerprint on the bytes it analyses and flags cloud code 9 as 'sky obscured'. B only cites the hash and lists cloud as 0-9 without comment.
- B explicitly states the rejected role (none). A leaves it implicit. B is shorter and easier to scan.

## Rationale

A covers every required task in depth and adds a correct analysis of when each input is known, which is central to an honest forecast. It explains the missing targets with evidence, checks station mix and puts a baseline on every partition. Its only gap is that the rejected role is not stated explicitly. B is readable but has a factual mistake about why targets are missing. It also has an unaddressed hindsight-leakage problem (MaxTemp and the 3 pm data used for a forecast made the evening before), and its representativeness checks are thinner. A is dense but still well structured, so its clarity score is only slightly lower than B's.
