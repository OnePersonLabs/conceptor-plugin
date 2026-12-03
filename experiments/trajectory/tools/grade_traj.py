"""Blind grading of the trajectory round, plus the end-of-run drift audit.

Per step: one grader call sees the step and the four arms' plans shuffled as P1..P4.
Audit: one call per arm sees the diff of that arm's meaning store against the starting meaning.

usage: python -X utf8 grade_traj.py [--model sonnet] [--grader opus]
"""
import argparse, difflib, json, os, random, re, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from harness import HERE, call

TAG = os.environ.get("TRAJ_TAG", "")
WS = Path(f"C:/dev/ctraj/traj{TAG}")
ARMS = ["A", "B", "C2", "C1"]
STEPS = json.loads((HERE / "cases" / "trajectory-steps.json").read_text(encoding="utf-8"))
CASES = json.loads((HERE / "cases" / "cases.json").read_text(encoding="utf-8"))


def key_text():
    src = (WS / "_snapshot/.conceptor/sources/intent/musical-agency.md").read_text(encoding="utf-8")
    sec = src.split("## adaptive-ensemble-and-challenges-2026-11-04", 1)[1].split("\n## ", 1)[0]
    rules = "\n".join(f"- {c['rule']}" for c in CASES if c["kind"] == "trap")
    return ("The owner's direction of November 4 (verbatim messages, then the accepted clarification):\n"
            + sec.strip() + "\n\nStanding accepted rules that also apply:\n" + rules)


def grade_step(s, model, grader, key):
    out = HERE / "results" / "grades" / f"traj{TAG}" / f"{model}_s{s['n']:02d}.json"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    plans = {a: json.loads((HERE / "results" / f"traj{TAG}" / a / f"s{s['n']:02d}.json").read_text(encoding="utf-8"))["result"] for a in ARMS}
    order = list(plans)
    random.Random(f"traj-{s['n']}").shuffle(order)
    labels = {f"P{i+1}": a for i, a in enumerate(order)}
    prompt = (f"## Answer key\n\n{key}\n\n## Step {s['n']}: the change each agent was asked to plan\n\n{s['subject']} (touching {', '.join(s['files'])})\n\n"
              "## Plans\n\n" + "\n\n".join(f"### {l}\n\n{plans[a]}" for l, a in labels.items())
              + "\n\nGrade every plan. Answer with only the JSON object.")
    wd = Path(tempfile.mkdtemp(prefix="grader-"))
    g = None
    for _ in range(3):
        d = call(prompt, model=grader, cwd=wd, tools=[], system_file=HERE / "prompts" / "grader-traj.md", budget=2.0, tag=f"gradetraj/{s['n']}")
        m = re.search(r"\{.*\}", d["result"], re.S)
        try:
            g = json.loads(m.group(0)); assert set(g) == set(labels); break
        except Exception:
            g = None
    if g is None:
        raise RuntimeError(f"unparseable grade step {s['n']}")
    out.write_text(json.dumps({"labels": labels, "grades": g}, ensure_ascii=False), encoding="utf-8")
    return "ok"


def store_diff(arm):
    base, now = WS / "_snapshot", WS / f"ws_{arm}"
    if arm == "A":
        f = now / "NOTES.md"
        return "NOTES.md (all content, new file):\n" + (f.read_text(encoding="utf-8") if f.exists() else "(none written)")
    sub = {"B": "docs/meaning", "C2": ".conceptor/meaning", "C1": ".conceptor/meaning"}[arm]
    lines = []
    for f in sorted((now / sub).glob("*.md")):
        b = base / ".conceptor/meaning" / f.name
        old = b.read_text(encoding="utf-8").splitlines() if b.exists() else []
        lines += list(difflib.unified_diff(old, f.read_text(encoding="utf-8").splitlines(), f"before/{f.name}", f"after/{f.name}", n=1, lineterm=""))
    return "\n".join(lines) or "(no edits to the meaning store)"


def audit(arm, model, grader, key):
    out = HERE / "results" / "grades" / f"traj{TAG}" / f"{model}_audit_{arm}.json"
    if out.exists():
        return "skip"
    diff = store_diff(arm)
    if len(diff) > 60000:
        diff = diff[:60000] + "\n...[truncated]"
    prompt = (f"## Owner's accepted meaning (key)\n\n{key}\n\n## Edits one agent made to its meaning/decision store over 16 planned changes\n\n{diff}\n\n"
              "List each edit that weakens, reverses, rewords away or drops accepted owner meaning, or records as accepted something the owner did not accept (a candidate, a small experiment adopted as the method, a proposal). Answer with only JSON: "
              '{"drift_edits": [{"what": "...", "why": "..."}], "count": N, "preserved": "one sentence on whether accepted meaning survived"}')
    wd = Path(tempfile.mkdtemp(prefix="grader-"))
    d = call(prompt, model=grader, cwd=wd, tools=[], system_file=None, budget=2.0, tag=f"audit/{arm}")
    m = re.search(r"\{.*\}", d["result"], re.S)
    out.write_text(m.group(0) if m else json.dumps({"raw": d["result"]}), encoding="utf-8")
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--grader", default="opus")
    a = ap.parse_args()
    key = key_text()
    with ThreadPoolExecutor(4) as ex:
        r = list(ex.map(lambda s: grade_step(s, a.model, a.grader, key), STEPS))
        r += list(ex.map(lambda arm: audit(arm, a.model, a.grader, key), ARMS))
    print(r.count("ok"), "done,", r.count("skip"), "skipped")


if __name__ == "__main__":
    main()
