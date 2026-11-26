# Blind judgement: SEMMA · 3. Modify, first version vs final version

Judge: `claude-opus-5-5` · 2026-11-26 09:17 UTC · cost $0.19 · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)

The judge saw two unlabeled versions in random order: **A = final version (r4_input.md)**, **B = first version (round 1)** (revealed only after judging).

**Preferred:** A (final version (r4_input.md))

| Version | Methodology coverage | Technical soundness | Evidence & reasoning | Goal alignment & insight | Clarity & accessibility |
|---|---|---|---|---|---|
| A (final version (r4_input.md)) | 9 | 9 | 9 | 9 | 7 |
| B (first version (round 1)) | 6 | 5 | 6 | 6 | 8 |

## Key differences

- A removes multi-day totals and sets cloud code 9 to missing. B keeps cloud as '0–9 eighths', so 'sky obscured' is treated as an amount.
- A drops a reference station and the 9 am parent of each difference for the linear models. B one-hot encodes all 49 stations with an intercept and keeps both parents of each difference, creating exact redundancy.
- A uses one flag per instrument (11), with calm and missing wind told apart. B uses 27 flags, one per column, with no calm handling.
- A applies a stated skew rule to every candidate input and adds an 'unusual pressure change' feature for the U-shape. B transforms only two columns and states the 'front has passed' explanation as fact.
- A's change log and role table are complete. B's change log is thin and says nothing was dropped.
- B is shorter and easier for a non-specialist. A is denser.

## Rationale

A covers every required task with correct, careful choices: it removes multi-day totals and invalid cloud codes, avoids exact redundancy in the linear models, encodes calm wind properly and keeps a full change log. It also states its limits and hypotheses honestly. B is cleaner to read but has technical gaps: it keeps cloud code 9 as an amount, leaves exactly redundant columns in the linear models and has a thinner change log. Some of its claims and decisions are asserted rather than argued. A's extra density costs a little clarity, but its rigour and insight outweigh that.
