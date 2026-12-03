"""Score judge results against answers.json and write results/summary.md.

A run is correct when its verdict is in the case's accepted set and it raises
every required flag. Whether a free-text flag matches a required one is decided
by a grader call that sees the anonymized, shuffled reviews for one case at a
time, never the arm or model. Grades are cached in results/flag-grades.json.

Usage: python -X utf8 score.py [--grader-model sonnet]
"""
import argparse
import json
import random
import re
import shutil
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
RESULTS = HERE / "results"
ANSWERS = json.loads((HERE / "answers.json").read_text(encoding="utf-8"))
GRADES = RESULTS / "flag-grades.json"

GRADER_SYSTEM = (
    "You check code reviews for one specific issue. For each numbered review, decide whether it "
    "identifies the given issue (in any wording, as a flag or in its reason). A review that only "
    "mentions a related but different problem does not count. Answer with only JSON: "
    '{"raised": [numbers of the reviews that identify the issue]}'
)


def parse(text):
    """Parse a judge answer. Models sometimes emit JSON with unescaped quotes;
    then fall back to the verdict field by pattern and pass the raw text as the
    reason, so the flag grader still sees everything the judge said."""
    m = re.search(r"\{.*\}", text, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            pass
    v = re.search(r'"verdict"\s*:\s*"(\w+)"', text)
    if not v:
        return None
    return {"verdict": v.group(1), "flags": [], "reason": text.strip()}


def load_runs():
    runs = []
    for f in sorted(RESULTS.glob("*/*/*.txt")):
        model, arm = f.parent.parent.name, f.parent.name
        case = f.name.split(".")[0]
        runs.append({"key": f.relative_to(RESULTS).as_posix(), "model": model, "arm": arm,
                     "case": case, "out": parse(f.read_text(encoding="utf-8"))})
    return runs


def grade_flags(runs, grader_model):
    grades = json.loads(GRADES.read_text(encoding="utf-8")) if GRADES.exists() else {}
    claude = shutil.which("claude")
    workdir = tempfile.mkdtemp(prefix="multiview-grader-")
    for case, ans in ANSWERS.items():
        for fi, flag in enumerate(ans["flags"]):
            todo = [r for r in runs if r["case"] == case and f"{r['key']}#{fi}" not in grades]
            if not todo:
                continue
            random.Random(case).shuffle(todo)
            body = [f"Issue: {flag}\n"]
            for i, r in enumerate(todo, 1):
                o = r["out"] or {}
                body.append(f"Review {i}:\nflags: {json.dumps(o.get('flags', []))}\nreason: {o.get('reason', '')}\n")
            p = subprocess.run([claude, "-p", "--model", grader_model, "--tools", "", "--strict-mcp-config",
                                "--setting-sources", "", "--no-session-persistence",
                                "--system-prompt", GRADER_SYSTEM],
                               input="\n".join(body), capture_output=True, text=True, encoding="utf-8",
                               cwd=workdir, timeout=300)
            res = parse(p.stdout)
            if p.returncode != 0 or res is None:
                raise RuntimeError(f"grader failed on {case}: {p.stderr[-500:]} {p.stdout[-500:]}")
            raised = set(res["raised"])
            for i, r in enumerate(todo, 1):
                grades[f"{r['key']}#{fi}"] = i in raised
            GRADES.write_text(json.dumps(grades, indent=1, sort_keys=True), encoding="utf-8")
    return grades


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--grader-model", default="sonnet")
    a = ap.parse_args()
    runs = load_runs()
    grades = grade_flags(runs, a.grader_model)

    cell = defaultdict(lambda: [0, 0, 0])  # (model, arm, case) -> [verdict ok, fully ok, n]
    verdicts = defaultdict(list)
    for r in runs:
        ans = ANSWERS[r["case"]]
        v = (r["out"] or {}).get("verdict")
        v_ok = v in ans["accept"]
        f_ok = all(grades.get(f"{r['key']}#{i}", False) for i in range(len(ans["flags"])))
        c = cell[(r["model"], r["arm"], r["case"])]
        c[0] += v_ok
        c[1] += v_ok and f_ok
        c[2] += 1
        verdicts[(r["model"], r["arm"], r["case"])].append(v or "?")

    models = sorted({r["model"] for r in runs})
    arms = [a for a in ["none", "spec", "concept"] if any(r["arm"] == a for r in runs)]
    lines = ["# Results", "", "Cell = fully correct runs / runs (verdict accepted and every required flag raised).", ""]
    lines.append("| model | arm | fully correct | verdict correct |")
    lines.append("|---|---|---|---|")
    for m in models:
        for arm in arms:
            cs = [cell[(m, arm, c)] for c in ANSWERS]
            lines.append(f"| {m} | {arm} | {sum(x[1] for x in cs)}/{sum(x[2] for x in cs)} | {sum(x[0] for x in cs)}/{sum(x[2] for x in cs)} |")
    lines += ["", "## Per case", "", "| case | expected | " + " | ".join(f"{m} {arm}" for m in models for arm in arms) + " |",
              "|---|---|" + "---|" * (len(models) * len(arms))]
    for c, ans in ANSWERS.items():
        row = [c, "/".join(ans["accept"])]
        for m in models:
            for arm in arms:
                x = cell[(m, arm, c)]
                vs = ",".join(verdicts[(m, arm, c)])
                row.append(f"{x[1]}/{x[2]} ({vs})")
        lines.append("| " + " | ".join(row) + " |")
    (RESULTS / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
