#!/usr/bin/env python3
"""Critique / revision loop for the three methodology notebooks.

Each review is a fresh, isolated headless Claude Code run (`claude -p`): no tools,
no project settings, no MCP servers, no session history, empty working directory.

    python critic/run_critique.py extract  <project> <phase> [--round K]
    python critic/run_critique.py critique <project> <phase> [--round K]
    python critic/run_critique.py changes  <project> <phase> [--round K]   # changes-table template
    python critic/run_critique.py verify   <project> <phase> [--round K]
    python critic/run_critique.py judge    <project> <phase>
    python critic/run_critique.py status   [<project>]

<project> is crisp-dm, semma or kdd. <phase> is a phase number (e.g. 1) or "notebook"
for the whole-notebook review. Run from anywhere; paths are resolved from the repo root.
"""
import argparse
import datetime as dt
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import jsonschema
import nbformat

REPO = Path(__file__).resolve().parent.parent
CRITIC = REPO / "critic"
RUBRICS = json.loads((CRITIC / "rubrics.json").read_text())

MODELS = {"critique": "opus", "verify": "sonnet", "judge": "opus"}
PASS_SCORE = 8          # every dimension must reach this
MIN_ROUNDS = 2          # the assignment asks for multiple revisions
MAX_ROUNDS = 3
DIMENSIONS = ("coverage", "soundness", "evidence", "alignment", "clarity")
DIM_LABELS = {"coverage": "Methodology coverage", "soundness": "Technical soundness",
              "evidence": "Evidence & reasoning", "alignment": "Goal alignment & insight",
              "clarity": "Clarity & accessibility"}
DIM_SHORT = "Cov/Sound/Evid/Align/Clar"


def score_string(scores):
    return "/".join(str(scores[d]["score"] if isinstance(scores[d], dict) else scores[d]) for d in DIMENSIONS)
OUTPUT_CHAR_LIMIT = 6000
HEADING = re.compile(r"^##\s+(\d+)\.\s")


# --------------------------------------------------------------------------- helpers
def project_cfg(project):
    if project not in ("crisp-dm", "semma", "kdd"):
        sys.exit(f"Unknown project {project!r}; use crisp-dm, semma or kdd.")
    return RUBRICS[project]


def phase_cfg(project, phase):
    if phase == "notebook":
        return RUBRICS["notebook_review"]
    phases = project_cfg(project)["phases"]
    if phase not in phases:
        sys.exit(f"Unknown phase {phase!r} for {project}; choose from {', '.join(phases)} or 'notebook'.")
    return phases[phase]


def phase_dir(project, phase):
    cfg = phase_cfg(project, phase)
    number = "0" if phase == "notebook" else phase
    d = REPO / project / "critiques" / f"{number}_{cfg['slug']}"
    d.mkdir(parents=True, exist_ok=True)
    return d


def rounds_done(d, kind="critique"):
    return sorted(int(m.group(1)) for p in d.glob(f"r*_{kind}.json")
                  if (m := re.match(rf"r(\d+)_{kind}\.json$", p.name)))


def cell(text):
    """Make text safe for a one-line markdown table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def now_utc():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


# --------------------------------------------------------------------------- extraction
def _output_text(out):
    if out.output_type == "stream":
        return out.text
    if out.output_type == "error":
        return f"[Error: {out.ename}: {out.evalue}]"
    data = out.get("data", {})
    parts = []
    if any(k.startswith("image/") for k in data):
        parts.append("[Figure output: the image itself is not shown to the reviewer]")
    if "text/markdown" in data:
        parts.append(data["text/markdown"])
    elif "text/plain" in data:
        parts.append(data["text/plain"])
    return "\n".join(parts)


def _render_cells(cells):
    chunks = []
    for c in cells:
        if c.cell_type == "markdown":
            chunks.append(c.source.strip())
        elif c.cell_type == "code":
            if not c.source.strip():
                continue
            chunks.append(f"```python\n{c.source.strip()}\n```")
            if c.get("execution_count") is None and not c.get("outputs"):
                chunks.append("_[cell not executed]_")
            for out in c.get("outputs", []):
                text = _output_text(out).rstrip()
                if not text:
                    continue
                if len(text) > OUTPUT_CHAR_LIMIT:
                    text = text[:OUTPUT_CHAR_LIMIT] + f"\n... [output truncated: {len(text) - OUTPUT_CHAR_LIMIT} more characters]"
                chunks.append(f"Output:\n```text\n{text}\n```")
    return "\n\n".join(chunks) + "\n"


def extract(project, phase):
    nb = nbformat.read(REPO / project_cfg(project)["notebook"], as_version=4)
    if phase == "notebook":
        return _render_cells(nb.cells)
    start = end = None
    for i, c in enumerate(nb.cells):
        m = HEADING.match(c.source) if c.cell_type == "markdown" else None
        if m and start is None and m.group(1) == phase:
            start = i
        elif m and start is not None:
            end = i
            break
    if start is None:
        sys.exit(f"No '## {phase}. ...' heading found in {project_cfg(project)['notebook']}.")
    return _render_cells(nb.cells[start:end])


# --------------------------------------------------------------------------- claude call
def call_claude(system_prompt, user_prompt, schema_name, model):
    schema = json.loads((CRITIC / "schemas" / f"{schema_name}.schema.json").read_text())
    base = os.environ.get("CRITIC_TMPDIR") or None
    workdir = tempfile.mkdtemp(prefix="critic-", dir=base)  # empty dir: no CLAUDE.md, no project memory
    cmd = ["claude", "-p", "--model", model, "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--no-session-persistence",
           "--system-prompt", system_prompt, "--json-schema", json.dumps(schema),
           "--output-format", "json"]
    try:
        for attempt in (1, 2):
            proc = subprocess.run(cmd, input=user_prompt, capture_output=True, text=True,
                                  cwd=workdir, timeout=1800)
            try:
                raw = json.loads(proc.stdout)
                out = raw.get("structured_output")
                if raw.get("is_error") or out is None:
                    raise ValueError(raw.get("result") or "no structured_output")
                jsonschema.validate(out, schema)
                break
            except (ValueError, json.JSONDecodeError, jsonschema.ValidationError) as e:
                if attempt == 2:
                    sys.exit(f"claude call failed: {e}\nstderr: {proc.stderr[-2000:]}")
                print(f"  retrying after error: {str(e)[:200]}")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)
    version = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    meta = {
        "timestamp": now_utc(),
        "model_requested": model,
        "models_used": sorted((raw.get("modelUsage") or {}).keys()),
        "claude_code_version": version,
        "session_id": raw.get("session_id"),
        "duration_ms": raw.get("duration_ms"),
        "cost_usd": raw.get("total_cost_usd"),
        "isolation": "claude -p, no tools, no setting sources, no MCP, no session persistence, empty cwd",
    }
    return out, meta


def save_prompt(path, system_prompt, user_prompt):
    path.write_text(f"# System prompt\n\n{system_prompt}\n\n---\n\n# User prompt\n\n{user_prompt}")


def reviewer_system_prompt(persona_file):
    parts = [(CRITIC / "personas" / persona_file).read_text().strip(),
             (CRITIC / "personas" / "review_rules.md").read_text().strip(),
             (CRITIC / "rubric_scales.md").read_text().strip()]
    return "\n\n".join(parts)


def checklist_text(cfg):
    lines = []
    for it in cfg["items"]:
        extra = f" (SAS Enterprise Miner: {it['sas_nodes']})" if it.get("sas_nodes") else ""
        lines.append(f"- **{it['id']}** {it['task']}: {it['outputs']}{extra}")
    return "\n".join(lines)


# --------------------------------------------------------------------------- rendering
def render_critique(out, meta, title, k):
    s = out["scores"]
    blocking = sum(i["severity"] == "blocking" for i in out["issues"])
    lines = [f"# Critique: {title}, round {k}", "",
             f"Critic: `{', '.join(meta['models_used']) or meta['model_requested']}` · {meta['timestamp']} · "
             f"cost ${meta['cost_usd'] or 0:.2f} · prompt: [`r{k}_prompt.md`](r{k}_prompt.md) · "
             f"raw output: [`r{k}_critique.json`](r{k}_critique.json) · reviewed: [`r{k}_input.md`](r{k}_input.md)", "",
             "| " + " | ".join(DIM_LABELS[d] for d in DIMENSIONS) + " | Blocking issues |",
             "|" + "---|" * (len(DIMENSIONS) + 1),
             "| " + " | ".join(f"**{s[d]['score']}**/10" for d in DIMENSIONS) + f" | **{blocking}** |", "",
             f"> {out['summary']}", "", "## Methodology checklist", "",
             "| Item | Status | Evidence |", "|---|---|---|"]
    lines += [f"| {c['item_id']} | {c['status']} | {cell(c['evidence'])} |" for c in out["checklist"]]
    lines += ["", "## Score justifications", ""]
    lines += [f"- **{DIM_LABELS[d]} ({s[d]['score']}):** {s[d]['justification']}" for d in DIMENSIONS]
    lines += ["", "## Issues", "", "| ID | Dimension | Severity | Location | Problem | Fix |", "|---|---|---|---|---|---|"]
    lines += [f"| {i['id']} | {i['dimension']} | {i['severity']} | {cell(i['location'])} | {cell(i['problem'])} | {cell(i['fix'])} |"
              for i in out["issues"]]
    lines += ["", "## Top revisions", ""] + [f"{n}. {r}" for n, r in enumerate(out["top_revisions"], 1)]
    return "\n".join(lines) + "\n"


def render_verify(out, meta, title, k):
    false_claims = [r for r in out["results"] if r["claimed_fixed"] and r["verdict"] == "not_resolved"]
    lines = [f"# Verification: {title}, round {k - 1} issues checked against round {k} version", "",
             f"Verifier: `{', '.join(meta['models_used']) or meta['model_requested']}` · {meta['timestamp']} · "
             f"cost ${meta['cost_usd'] or 0:.2f} · prompt: [`r{k}_verify_prompt.md`](r{k}_verify_prompt.md) · "
             f"raw output: [`r{k}_verify.json`](r{k}_verify.json)", "",
             f"**False 'fixed' claims:** {len(false_claims)}", "", f"> {out['summary']}", "",
             "| Issue | Claimed fixed | Verdict | Evidence |", "|---|---|---|---|"]
    lines += [f"| {r['issue_id']} | {'yes' if r['claimed_fixed'] else 'no'} | {r['verdict']} | {cell(r['evidence'])} |"
              for r in out["results"]]
    lines += ["", "## New problems introduced by the revision", ""]
    lines += [f"- {p}" for p in out["new_problems"]] or ["- None reported."]
    return "\n".join(lines) + "\n"


def render_judge(out, meta, title, mapping):
    sa, sb = out["scores"]["A"], out["scores"]["B"]
    lines = [f"# Blind judgement: {title}, first version vs final version", "",
             f"Judge: `{', '.join(meta['models_used']) or meta['model_requested']}` · {meta['timestamp']} · "
             f"cost ${meta['cost_usd'] or 0:.2f} · prompt: [`judge_prompt.md`](judge_prompt.md) · raw output: [`judge.json`](judge.json)", "",
             f"The judge saw two unlabeled versions in random order: **A = {mapping['A']}**, **B = {mapping['B']}** "
             f"(revealed only after judging).", "",
             f"**Preferred:** {out['preferred']} ({mapping.get(out['preferred'], 'tie')})", "",
             "| Version | " + " | ".join(DIM_LABELS[d] for d in DIMENSIONS) + " |",
             "|" + "---|" * (len(DIMENSIONS) + 1),
             f"| A ({mapping['A']}) | " + " | ".join(str(sa[d]) for d in DIMENSIONS) + " |",
             f"| B ({mapping['B']}) | " + " | ".join(str(sb[d]) for d in DIMENSIONS) + " |", "",
             "## Key differences", ""] + [f"- {d}" for d in out["key_differences"]] + ["", "## Rationale", "", out["rationale"]]
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- commands
def title_of(project, phase):
    cfg = phase_cfg(project, phase)
    label = "Whole notebook" if phase == "notebook" else f"{phase}. {cfg['name']}"
    return f"{project_cfg(project)['methodology']} · {label}"


def resolve_round(d, k, kind="critique"):
    return k if k else (max(rounds_done(d, kind), default=0) + 1)


def cmd_extract(a):
    d = phase_dir(a.project, a.phase)
    k = resolve_round(d, a.round)
    path = d / f"r{k}_input.md"
    path.write_text(extract(a.project, a.phase))
    print(f"wrote {path.relative_to(REPO)}")
    return k


def cmd_critique(a):
    d = phase_dir(a.project, a.phase)
    k = resolve_round(d, a.round)
    if (d / f"r{k}_critique.json").exists() and not a.force:
        sys.exit(f"Round {k} already critiqued; use --force to redo it.")
    if k > MAX_ROUNDS and not a.force:
        sys.exit(f"Maximum of {MAX_ROUNDS} rounds reached; use --force to go beyond.")
    if k > 1 and not (d / f"r{k - 1}_changes.md").exists():
        sys.exit(f"Write r{k - 1}_changes.md first (template: `changes {a.project} {a.phase}`).")
    (d / f"r{k}_input.md").write_text(extract(a.project, a.phase))
    if k > 1 and not (d / f"r{k}_verify.json").exists():
        cmd_verify(argparse.Namespace(project=a.project, phase=a.phase, round=k))

    proj, cfg = project_cfg(a.project), phase_cfg(a.project, a.phase)
    system_prompt = reviewer_system_prompt(f"{proj['persona']}.md")
    parts = [f"# Review request: {title_of(a.project, a.phase)}", "",
             f"**Project brief:** {proj['brief']}", "",
             f"**Part under review:** {'the whole notebook' if a.phase == 'notebook' else 'phase ' + a.phase + ', ' + cfg['name']}. "
             f"Number your issues R{k}-1, R{k}-2, ...", "",
             "## Methodology checklist (required tasks and outputs)", "", checklist_text(cfg), ""]
    if k > 1:
        prev = json.loads((d / f"r{k - 1}_critique.json").read_text())["output"]
        parts += ["## Your previous review (round " + str(k - 1) + ")", "", "```json",
                  json.dumps({kk: prev[kk] for kk in ("scores", "issues")}, indent=1), "```", "",
                  "## The author's changes table", "", (d / f"r{k - 1}_changes.md").read_text().strip(), "",
                  "## Independent verifier's report on those changes", "", (d / f"r{k}_verify.md").read_text().strip(), "",
                  "Re-review the revised content below from scratch with the same standards. Credit real fixes, "
                  "and keep or re-raise issues that are not really fixed.", ""]
    parts += ["## Content under review (extracted from the executed notebook)", "",
              "<<<CONTENT", (d / f"r{k}_input.md").read_text().strip(), "CONTENT>>>"]
    user_prompt = "\n".join(parts) + "\n"
    save_prompt(d / f"r{k}_prompt.md", system_prompt, user_prompt)

    print(f"critic round {k}: {title_of(a.project, a.phase)} ...")
    out, meta = call_claude(system_prompt, user_prompt, "critique", a.model or MODELS["critique"])
    (d / f"r{k}_critique.json").write_text(json.dumps({"meta": meta, "output": out}, indent=2))
    (d / f"r{k}_critique.md").write_text(render_critique(out, meta, title_of(a.project, a.phase), k))
    print(f"  scores {DIM_SHORT} = {score_string(out['scores'])}, "
          f"issues = {len(out['issues'])}, cost ${meta['cost_usd'] or 0:.2f}")
    print(f"  → {(d / f'r{k}_critique.md').relative_to(REPO)}")
    update_status(a.project)


def cmd_changes(a):
    d = phase_dir(a.project, a.phase)
    k = a.round or max(rounds_done(d), default=0)
    src = d / f"r{k}_critique.json"
    if not src.exists():
        sys.exit(f"No round {k} critique yet.")
    dest = d / f"r{k}_changes.md"
    if dest.exists() and not a.force:
        sys.exit(f"{dest.relative_to(REPO)} exists; use --force to overwrite.")
    issues = json.loads(src.read_text())["output"]["issues"]
    lines = [f"# Changes after round {k} critique: {title_of(a.project, a.phase)}", "",
             "Action is one of: Fixed · Partially fixed · Declined (with reason).", "",
             "| Issue | Severity | Action | What changed / reason | Where |", "|---|---|---|---|---|"]
    lines += [f"| {i['id']} | {i['severity']} | | | |" for i in issues]
    dest.write_text("\n".join(lines) + "\n")
    print(f"wrote template {dest.relative_to(REPO)}")


def cmd_verify(a):
    d = phase_dir(a.project, a.phase)
    k = a.round or (max(rounds_done(d), default=0) + 1)
    if k < 2:
        sys.exit("Verification starts at round 2 (it checks round 1 issues against the revised version).")
    prev_path, changes = d / f"r{k - 1}_critique.json", d / f"r{k - 1}_changes.md"
    if not prev_path.exists() or not changes.exists():
        sys.exit(f"Need r{k - 1}_critique.json and r{k - 1}_changes.md first.")
    new_input = d / f"r{k}_input.md"
    new_input.write_text(extract(a.project, a.phase))
    issues = json.loads(prev_path.read_text())["output"]["issues"]
    system_prompt = (CRITIC / "personas" / "verifier.md").read_text().strip()
    user_prompt = "\n".join([
        f"# Verification request: {title_of(a.project, a.phase)}", "",
        "## Issues raised by the critic on the previous version", "", "```json", json.dumps(issues, indent=1), "```", "",
        "## The author's changes table", "", changes.read_text().strip(), "",
        "## Previous version (for reference)", "", "<<<OLD", (d / f"r{k - 1}_input.md").read_text().strip(), "OLD>>>", "",
        "## New version (check this one)", "", "<<<NEW", new_input.read_text().strip(), "NEW>>>", ""])
    save_prompt(d / f"r{k}_verify_prompt.md", system_prompt, user_prompt)
    print(f"verifier round {k}: {title_of(a.project, a.phase)} ...")
    out, meta = call_claude(system_prompt, user_prompt, "verify", MODELS["verify"])
    (d / f"r{k}_verify.json").write_text(json.dumps({"meta": meta, "output": out}, indent=2))
    (d / f"r{k}_verify.md").write_text(render_verify(out, meta, title_of(a.project, a.phase), k))
    false_claims = sum(r["claimed_fixed"] and r["verdict"] == "not_resolved" for r in out["results"])
    print(f"  false 'fixed' claims = {false_claims}, new problems = {len(out['new_problems'])}")


def cmd_judge(a):
    d = phase_dir(a.project, a.phase)
    done = rounds_done(d)
    if len(done) < 2:
        sys.exit("Judging needs at least two critiqued rounds.")
    # final = the newest extract, which may be a post-pass version checked only by the verifier
    last = max(int(m.group(1)) for p in d.glob("r*_input.md") if (m := re.match(r"r(\d+)_input\.md$", p.name)))
    first, final = d / "r1_input.md", d / f"r{last}_input.md"
    versions = [("first version (round 1)", first.read_text().strip()),
                (f"final version (r{last}_input.md)", final.read_text().strip())]
    random.SystemRandom().shuffle(versions)
    mapping = {"A": versions[0][0], "B": versions[1][0]}
    cfg = phase_cfg(a.project, a.phase)
    system_prompt = "\n\n".join([(CRITIC / "personas" / "judge.md").read_text().strip(),
                                 (CRITIC / "rubric_scales.md").read_text().strip()])
    user_prompt = "\n".join([
        f"# Judging request: {title_of(a.project, a.phase)}", "",
        f"**Project brief:** {project_cfg(a.project)['brief']}", "",
        "## Methodology checklist (required tasks and outputs)", "", checklist_text(cfg), "",
        "## Version A", "", "<<<A", versions[0][1], "A>>>", "", "## Version B", "", "<<<B", versions[1][1], "B>>>", ""])
    save_prompt(d / "judge_prompt.md", system_prompt, user_prompt)
    print(f"blind judge: {title_of(a.project, a.phase)} ...")
    out, meta = call_claude(system_prompt, user_prompt, "judge", MODELS["judge"])
    meta["blind_mapping"] = mapping
    (d / "judge.json").write_text(json.dumps({"meta": meta, "output": out}, indent=2))
    (d / "judge.md").write_text(render_judge(out, meta, title_of(a.project, a.phase), mapping))
    print(f"  preferred: {out['preferred']} = {mapping.get(out['preferred'], 'tie')}")
    update_status(a.project)


# --------------------------------------------------------------------------- status
def phase_status(d):
    rows, state = [], "not started"
    for k in rounds_done(d):
        out = json.loads((d / f"r{k}_critique.json").read_text())["output"]
        sc = {dim: out["scores"][dim]["score"] for dim in DIMENSIONS}
        blocking = sum(i["severity"] == "blocking" for i in out["issues"])
        false_claims = 0
        if (d / f"r{k}_verify.json").exists():
            v = json.loads((d / f"r{k}_verify.json").read_text())["output"]
            false_claims = sum(r["claimed_fixed"] and r["verdict"] == "not_resolved" for r in v["results"])
        ok = min(sc.values()) >= PASS_SCORE and blocking == 0 and false_claims == 0
        rows.append({"round": k, **sc, "blocking": blocking, "false_claims": false_claims, "ok": ok})
    if rows:
        last = rows[-1]
        if last["ok"] and last["round"] >= MIN_ROUNDS:
            state = f"passed (round {last['round']})"
        elif last["round"] >= MAX_ROUNDS:
            state = f"stopped after {MAX_ROUNDS} rounds, open issues"
        else:
            state = "in progress"
    judge = None
    if (d / "judge.json").exists():
        j = json.loads((d / "judge.json").read_text())
        judge = j["meta"]["blind_mapping"].get(j["output"]["preferred"], "tie")
    return rows, state, judge


def status_table(project, link_prefix):
    cfg = project_cfg(project)
    lines = ["| Phase | Round 1 | Round 2 | Round 3 | Status | Blind judge prefers |", "|---|---|---|---|---|---|"]
    entries = [(n, p) for n, p in cfg["phases"].items()] + [("notebook", RUBRICS["notebook_review"])]
    for n, p in entries:
        number = "0" if n == "notebook" else n
        d = REPO / project / "critiques" / f"{number}_{p['slug']}"
        rows, state, judge = phase_status(d) if d.exists() else ([], "not started", None)
        cells = []
        for r in range(1, MAX_ROUNDS + 1):
            row = next((x for x in rows if x["round"] == r), None)
            cells.append("/".join(str(row[dim]) for dim in DIMENSIONS)
                         + (f" · {row['blocking']} blocking" if row["blocking"] else "") if row else "")
        name = "Whole notebook" if n == "notebook" else f"{n}. {p['name']}"
        if rows:
            name = f"[{name}]({link_prefix}{d.name}/)"
        lines.append(f"| {name} | {' | '.join(cells)} | {state} | {judge or ''} |")
    lines += ["", "Scores are " + " / ".join(DIM_LABELS[d].lower() for d in DIMENSIONS) + ", each out of 10 "
              f"(rubric: [`critic/rubric_scales.md`]({'../../' if link_prefix == '' else '../'}critic/rubric_scales.md)). "
              f"A phase passes when all five are ≥ {PASS_SCORE}, there are no blocking issues, the verifier finds no false \"fixed\" claims, and at least "
              f"{MIN_ROUNDS} rounds were run (maximum {MAX_ROUNDS})."]
    return "\n".join(lines)


def update_status(project):
    crit = REPO / project / "critiques"
    crit.mkdir(exist_ok=True)
    (crit / "README.md").write_text(
        f"# Critique rounds: {project_cfg(project)['methodology']}\n\n"
        "Generated by `critic/run_critique.py status`. Each phase folder holds, per round: the reviewed extract "
        "(`rK_input.md`), the exact prompt (`rK_prompt.md`), the critic's raw output (`rK_critique.json`) and a readable "
        "version (`rK_critique.md`), the author's changes table (`rK_changes.md`) and, from round 2, the independent "
        "verifier's report (`rK_verify.*`). `judge.*` is the blind first-vs-final comparison. The process is described "
        "in [`critic/README.md`](../../critic/README.md).\n\n" + status_table(project, "") + "\n")
    readme = REPO / project_cfg(project)["readme"]
    text = readme.read_text()
    start, end = "<!-- critique-status:start -->", "<!-- critique-status:end -->"
    if start in text and end in text:
        new = text.split(start)[0] + start + "\n" + status_table(project, "critiques/") + "\n" + end + text.split(end)[1]
        readme.write_text(new)


def cmd_status(a):
    for p in ([a.project] if a.project else ["crisp-dm", "semma", "kdd"]):
        update_status(p)
        print(f"== {p}\n{status_table(p, '')}\n")


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("extract", "critique", "changes", "verify", "judge"):
        s = sub.add_parser(name)
        s.add_argument("project")
        s.add_argument("phase")
        if name != "judge":
            s.add_argument("--round", type=int)
        if name in ("critique", "changes"):
            s.add_argument("--force", action="store_true")
        if name == "critique":
            s.add_argument("--model", help="override the critic model (default: opus)")
    s = sub.add_parser("status")
    s.add_argument("project", nargs="?")
    a = ap.parse_args()
    {"extract": cmd_extract, "critique": cmd_critique, "changes": cmd_changes,
     "verify": cmd_verify, "judge": cmd_judge, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
