# LLM Critic Workflow

The assignment asks for every section of each project to be critiqued by an LLM over several revisions, with the critic cast as a world-renowned authority on the methodology. This folder holds the tooling and prompts that do that. It is set up so the evidence can be checked: every prompt and every raw response is saved.

## How a phase is reviewed

```
draft phase in notebook ─▶ CRITIC (round 1) ─▶ revise + changes table
        ▲                                            │
        │                                            ▼
        └──── CRITIC (round k) ◀── VERIFIER checks each claimed fix
                     │
        stop rule met? ──▶ BLIND JUDGE: first version vs final version
```

1. **Critic.** An isolated Claude Opus run scores the phase on five dimensions and lists numbered issues. Each issue gets a severity and the exact quote it refers to. The critic uses the methodology persona in [`personas/`](personas/), the shared rules, the [rubric](rubric_scales.md), and the phase's required tasks from [`rubrics.json`](rubrics.json).
2. **Revise.** The author fixes the notebook and fills in a changes table: for each issue, *Fixed*, *Partially fixed* or *Declined*, with a reason.
3. **Verifier.** A separate Claude Sonnet run checks each issue against the new text. It does not trust the changes table. It also flags any new problems the revision introduced.
4. **Next round.** The critic re-reviews the revised phase. It sees its previous review, the changes table and the verifier's report.
5. **Stop rule.** A phase passes when all five scores are ≥ 8, there are no blocking issues, the verifier finds no false "fixed" claims, and at least 2 rounds have run. The maximum is 3 rounds. Minor issues left after the pass may still be fixed. Those fixes are checked by the verifier, not by another critique round, and are logged as such.
6. **Blind judge.** An isolated Claude Opus run sees the first and final versions in random order, labelled only A and B. It picks the better one and scores both. The mapping is revealed only in the saved result.

The whole notebook gets the same treatment at the end of each project.

## Rubric

Five independent dimensions, each 0–10, with anchored descriptions in [`rubric_scales.md`](rubric_scales.md):

| Dimension | The question it answers |
|---|---|
| Methodology coverage | Is every task and output the methodology requires here present? |
| Technical soundness | Is what's there correct: methods, leakage, validation, metrics, numbers, reproducibility? |
| Evidence & reasoning | Is every claim supported and every decision justified, with assumptions and limits stated? |
| Goal alignment & insight | Does it serve the project's goal and say something useful? |
| Clarity & accessibility | Can a non-specialist follow it? |

Each issue is assigned to exactly one dimension, so no problem is counted twice.

## Independence

Every review is a fresh, headless Claude Code run (`claude -p`) with no tools, no project settings or memory, no MCP servers, no saved session, and an empty working directory. The critic sees only what is in its prompt. It never sees the authoring conversation, other phases or earlier drafts, except its own previous review from round 2 on.

## Files

| Path | What it is |
|---|---|
| [`run_critique.py`](run_critique.py) | Runs every step (see below) |
| [`rubrics.json`](rubrics.json) | Project briefs and the required tasks/outputs for each phase |
| [`rubric_scales.md`](rubric_scales.md) | The five-dimension scoring rubric |
| [`personas/`](personas/) | System prompts: one persona per methodology, shared review rules, verifier, judge |
| [`schemas/`](schemas/) | JSON schemas the critic, verifier and judge must answer in |

Each project's `critiques/<n>_<phase>/` folder holds, for round K:

| File | Contents |
|---|---|
| `rK_input.md` | What was reviewed |
| `rK_prompt.md` | The exact prompt |
| `rK_critique.json` / `.md` | The raw result and a readable version |
| `rK_changes.md` | The author's response to each issue |
| `rK_verify*` | The verifier's check (from round 2 on) |
| `judge*` | The blind comparison |

The status tables in each project README are generated from these files.

## Commands

```bash
python critic/run_critique.py critique crisp-dm 1    # next critique round (runs the verifier first from round 2)
python critic/run_critique.py changes  crisp-dm 1    # create the changes-table template for the latest round
python critic/run_critique.py verify   crisp-dm 1    # verifier only (e.g. for fixes made after the phase passed)
python critic/run_critique.py judge    crisp-dm 1    # blind first-vs-final comparison
python critic/run_critique.py status                 # rebuild the status tables
```

Requires the Claude Code CLI (`claude`) and `pip install nbformat jsonschema`. The phase argument is a number, or `notebook` for the whole-notebook review.

**Limitation:** reviewers see each figure as a placeholder, not the image itself. Figures are judged from the code that draws them and the text around them.
