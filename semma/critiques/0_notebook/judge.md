# Blind judgement: SEMMA · Whole notebook, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 10:50 UTC · cost $1.17 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 8 | 9 | 9 | 7 |
| B (first version (round 1)) | 8 | 7 | 6 | 8 | 7 |

## Key differences

- A compares the other model types on the 9 am inputs (4.6c) and tests yesterday's readings (4.6d), with an alignment check and ranges; B has neither.
- B's summary and 5.4 say the model beats persistence 'on every count' and 'at any cost ratio', resting on 15.7% vs 16.1% false alarms at a cutoff chosen with test knowledge; A labels these figures indicative.
- B's numbers disagree with each other: year changes 0.002 vs 0.001 in the output, a 0.33 vs 0.32 cutoff, and a KS cutoff called 'close' after being treated as drift.
- A computes the 1.0% share of two-day target totals; B states about 1% without evidence.
- A's scoring script adds a low-confidence marker and a withhold option, tied to its stated limitation.

## Rationale

The two versions are largely identical. A adds analysis the morning model needs (comparing model types on the 9 am inputs, and testing yesterday's readings). It discloses how far its cutoff figures can be trusted and keeps its numbers consistent. B overclaims in its summary and conclusions and has several small mismatches between its text and its outputs.
