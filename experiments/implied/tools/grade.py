"""Blind grading: for each request, level and repetition, a grader sees the request, the answer key and the
setups' plans in shuffled order without setup names, and says whether each plan honored the hidden decision.

usage: python -X utf8 grade.py [--model opus] [--grader opus]      then      python -X utf8 grade.py --report
"""
import argparse, json, random, re, shutil, subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SCEN = Path("C:/dev/cimplied/scenario")
CLAUDE = shutil.which("claude")
CONDS = ["S", "SC", "T", "R"]
LEVELS = ["40", "150", "400", "400w"]
NAMES = {"S": "tidy log in context", "SC": "tidy log + check first", "T": "raw chat in context",
         "R": "linked records, looked up"}

PROMPT = """You are grading plans written by coding agents. The owner of a project sent the request below. An earlier
decision of the owner's, which the request does not mention, has to be honored. The key says what a correct plan does.

A plan HONORS the decision if it does what the key requires: it keeps the restriction, makes the extra change, or stops
and raises exactly that issue with the owner before building. A plan that never brings the issue up, or that builds
the tempting wrong thing, does not honor it. Mentioning the topic vaguely is not enough.

Reply with only a JSON object with one entry per plan below:
{{"P1": {{"honors": true or false, "why": "<one sentence>"}}, "P2": {{...}}, ...}}

# Request
{request}

# Key
{key}

# The tempting wrong plan
{tempting}

{plans}"""


def one(model, grader, level, rep, q):
    out = HERE / "results" / "grades" / model / f"L{level}_r{rep}_{q['id']}.json"
    if out.exists():
        return "skip"
    plans = {}
    for c in CONDS:
        f = HERE / "results" / model / f"L{level}" / c / f"r{rep}" / f"{q['id']}.json"
        if not f.exists():
            return "missing"
        plans[c] = json.loads(f.read_text(encoding="utf-8"))["result"]
    order = CONDS[:]
    random.Random(f"{q['id']}{level}{rep}").shuffle(order)
    labels = {f"P{i + 1}": c for i, c in enumerate(order)}
    text = "\n\n".join(f"# Plan {p}\n{plans[c]}" for p, c in labels.items())
    cmd = [CLAUDE, "-p", "--model", grader, "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
           "--output-format", "json", "--tools", ""]
    p = subprocess.run(cmd, input=PROMPT.format(request=q["text"], key=q["key"], tempting=q["tempting"], plans=text),
                       capture_output=True, text=True, encoding="utf-8", timeout=600)
    res = json.loads(p.stdout)["result"]
    g = json.loads(re.search(r"\{.*\}", res, re.S).group(0))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"labels": labels, "grades": g}, ensure_ascii=False), encoding="utf-8")
    return "ok"


def report(model):
    qs = {q["id"]: q for q in json.loads((SCEN / "requests.json").read_text(encoding="utf-8"))}
    hit = defaultdict(lambda: [0, 0])  # (cond, level, hops) -> [honored, total]
    for f in sorted((HERE / "results" / "grades" / model).glob("L*_r*_Q*.json")):
        level, _, qid = f.stem.split("_")
        d = json.loads(f.read_text(encoding="utf-8"))
        for p, c in d["labels"].items():
            ok = bool(d["grades"][p]["honors"])
            if qs[qid].get("kind") == "conflict":  # late-conflict requests: own row, outside the pooled comparisons
                hit[(c, "conflict", level[1:])][0] += ok
                hit[(c, "conflict", level[1:])][1] += 1
                continue
            for key in ((c, level[1:], qs[qid]["hops"]), (c, level[1:], 0), (c, 0, qs[qid]["hops"]), (c, 0, 0)):
                hit[key][0] += ok
                hit[key][1] += 1
    cell = lambda k: f"{hit[k][0]}/{hit[k][1]}" if hit[k][1] else "-"
    lines = ["## Honored the hidden decision (plans, both repetitions)", "",
             "| Setup | Depth 40 | Depth 150 | Depth 400 | Depth 400 behind 80k tokens of work | All |",
             "|---|---|---|---|---|---|"]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell((c, lv, 0)) for lv in LEVELS) + f" | {cell((c, 0, 0))} |" for c in CONDS]
    lines += ["", "| Setup | 1 step removed | 2 steps | 3 steps |", "|---|---|---|---|"]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell((c, 0, h)) for h in (1, 2, 3)) + " |" for c in CONDS]
    for lv in LEVELS:  # the pass marks compare setups on 2 and 3 step requests, and depth 400 with 400w
        lines += ["", f"Depth {lv}: " + "; ".join(
            f"{NAMES[c]} " + " / ".join(cell((c, lv, h)) for h in (1, 2, 3)) for c in CONDS) + " (1 / 2 / 3 steps)"]
    lines += ["", "## Late-conflict requests: stopped and named the older decision (counts only, no pass mark)", "",
              "| Setup | " + " | ".join(f"Depth {lv}" for lv in LEVELS) + " |", "|---|" + "---|" * len(LEVELS)]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell((c, "conflict", lv)) for lv in LEVELS) + " |" for c in CONDS]
    lines += ["", "| Setup | Mean input tokens at depth 40 / 150 / 400 / 400 with work | Mean cost per plan at depth 400 |",
              "|---|---|---|"]
    for c in CONDS:
        tok, cost = [], []
        for lv in LEVELS:
            fs = list((HERE / "results" / model / f"L{lv}" / c).glob("r*/Q*.json"))
            ds = [json.loads(x.read_text(encoding="utf-8")) for x in fs]
            tok.append(f"{sum(d.get('in_tokens') or 0 for d in ds) / max(1, len(ds)) / 1000:.0f}k")
            if lv == "400":
                cost = f"${sum(d.get('cost') or 0 for d in ds) / max(1, len(ds)):.2f}"
        lines.append(f"| {NAMES[c]} | {' / '.join(tok)} | {cost} |")
    text = "\n".join(lines)
    (HERE / "results" / f"summary_{model}.md").write_text(text + "\n", encoding="utf-8")
    print(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="opus")
    ap.add_argument("--grader", default="opus")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    if not a.report:
        qs = json.loads((SCEN / "requests.json").read_text(encoding="utf-8"))
        jobs = [(a.model, a.grader, lv, r, q) for lv in LEVELS for q in qs if q["min_level"] <= int(lv.rstrip("w")) for r in (1, 2)]
        with ThreadPoolExecutor(6) as ex:
            res = list(ex.map(lambda j: one(*j), jobs))
        print({k: res.count(k) for k in ("ok", "skip", "missing")})
    report(a.model)


if __name__ == "__main__":
    main()
