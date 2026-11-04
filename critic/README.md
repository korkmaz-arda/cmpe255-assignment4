# LLM Critic Workflow

The assignment asks for each section of each project to be critiqued by an LLM (Claude or GPT-5) over several revisions. This folder defines how that is done, so the process is repeatable and the evidence can be checked.

## Process for each phase

1. **Draft.** Write the phase section in the notebook: markdown narrative, code and outputs. All code is run and checked by hand.
2. **Critique.** Send the draft to the critic using the prompt in [`critic_prompts.md`](critic_prompts.md), with the methodology-specific persona.
3. **Revise.** Fix each point the critic raises, or record why a point was not taken.
4. **Repeat.** Run the critic again on the revised draft. Stop when the critic scores the phase **≥ 8/10** with no "blocking" issues, or after **3 rounds**, whichever comes first.
5. **Log.** Save each round in the project's `critiques/` folder (format below).

## Log format

One file per phase and round: `critiques/<phase-number>_<phase-name>_r<round>.md`, for example `critiques/1_business_understanding_r2.md`.

```markdown
# <Phase name>, round <N>

- Date:
- Critic model: (e.g. claude-opus-5-5 / gpt-5)
- Draft reviewed: notebook commit <hash> or section link

## Critic response
<paste the full, unedited response>

## Score
<x>/10, blocking issues: <n>

## Changes made
| # | Critic point | Action taken | Where |
|---|---|---|---|
| 1 | ... | Fixed / Partially fixed / Declined (reason) | notebook cell / README |
```

Each project README has a summary table with the score progression for every phase.
