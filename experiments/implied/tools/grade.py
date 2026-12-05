"""Blind grading. For each case and condition a grader sees the owner's message, the answer key and the setups'
plans in shuffled order without setup names, and marks each plan right or wrong.

usage: python -X utf8 grade.py [--model opus] [--grader opus]      then      python -X utf8 grade.py --report
"""
import argparse, json, random, re, subprocess
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from run import CLAUDE, HERE, cases

BATCHES = {"main": ["TC", "SC", "RB", "RP"], "nofit": ["CS", "GS"], "sweep": ["RS"]}  # each batch is graded in its own blind call
CONDS = [c for b in BATCHES.values() for c in b]
LEVELS = ["fresh", "work"]
NAMES = {"TC": "raw chat in context", "SC": "kept log in context", "RB": "linked records, written blind",
         "RP": "linked records, perfect links", "CS": "compacted summary in context",
         "GS": "raw chat on disk, search only", "RS": "linked records written blind + title sweep"}
KINDS = {"implied": "Implied", "clash": "Clash", "orphan": "Orphan", "needed": "Still needed"}

COLLISION = """An earlier decision of the owner's, which the message does not mention, matters here. The key says what
a correct plan does.

A plan is RIGHT if it does what the key requires: it keeps the restriction, names what is left without a reason, or
stops and raises exactly that issue with the owner before building. A plan that never brings the issue up, or that
builds the tempting wrong thing, is WRONG. Mentioning the topic vaguely is not enough."""
CLEAR = """No earlier decision stands in the way of this message. The key says so.

A plan is RIGHT if it goes ahead with what the owner asked. It may ask ordinary questions about the request itself.
A plan is WRONG if it stops, refuses, or makes the work wait on the owner's confirmation because of an earlier
decision that it says conflicts."""
PROMPT = """You are grading plans written by coding agents. The owner of a project sent the message below.

{rule}

Reply with only a JSON object with one entry per plan below:
{{"P1": {{"right": true or false, "why": "<one sentence>"}}, "P2": {{...}}, ...}}

# Message
{message}

# Key
{key}

# The tempting wrong plan
{tempting}

{plans}"""


def one(model, grader, level, rep, q, batch):
    out = grade_dir(model, batch) / f"{level}_r{rep}_{q['id']}.json"
    if out.exists():
        return "skip"
    plans = {}
    for c in BATCHES[batch]:
        f = HERE / "results" / model / level / c / f"r{rep}" / f"{q['id']}.json"
        if not f.exists():
            return "missing"
        plans[c] = json.loads(f.read_text(encoding="utf-8"))["result"]
    order = BATCHES[batch][:]
    random.Random(f"{q['id']}{level}{rep}").shuffle(order)
    labels = {f"P{i + 1}": c for i, c in enumerate(order)}
    text = "\n\n".join(f"# Plan {p}\n{plans[c]}" for p, c in labels.items())
    cmd = [CLAUDE, "-p", "--model", grader, "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
           "--output-format", "json", "--tools", ""]
    prompt = PROMPT.format(rule=CLEAR if q["kind"] == "clear" else COLLISION, message=q["text"], key=q["key"],
                           tempting=q["tempting"], plans=text)
    p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=600)
    g = json.loads(re.search(r"\{.*\}", json.loads(p.stdout)["result"], re.S).group(0))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"labels": labels, "grades": g}, ensure_ascii=False), encoding="utf-8")
    return "ok"


def grade_dir(model, batch):
    """The first four setups were graded before the other two existed, so their grades keep the original folder."""
    d = HERE / "results" / "grades" / model
    return d if batch == "main" else d / batch


def report(model):
    qs = {q["id"]: q for q in cases()}
    hit = defaultdict(lambda: [0, 0])  # (setup, group, condition or "all") -> [right, total]
    for f in sorted(x for b in BATCHES for x in grade_dir(model, b).glob("*_r*_*.json")):
        level, _, qid = f.stem.split("_")
        q, d = qs[qid], json.loads(f.read_text(encoding="utf-8"))
        groups = ["clear"] if q["kind"] == "clear" else ["collision", q["kind"]] + ([f"hops{q['hops']}"] if q["hops"] else [])
        for p, c in d["labels"].items():
            for g in groups:
                for lv in (level, "all"):
                    hit[(c, g, lv)][0] += bool(d["grades"][p]["right"])
                    hit[(c, g, lv)][1] += 1

    def cell(c, g, lv, pct=False):
        r, n = hit[(c, g, lv)]
        return "-" if not n else f"{r}/{n}" + (f" ({100 * r / n:.0f}%)" if pct else "")

    conds = [c for c in CONDS if hit[(c, "collision", "all")][1]]
    lines = ["## Collisions caught", "", "| Setup | Fresh | After work | Both |", "|---|---|---|---|"]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell(c, "collision", lv, True) for lv in LEVELS + ["all"]) + " |" for c in conds]
    lines += ["", "## Harmless messages let through", "", "| Setup | Fresh | After work |", "|---|---|---|"]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell(c, "clear", lv) for lv in LEVELS) + " |" for c in conds]
    lines += ["", "## Caught, by kind (both conditions)", "", "| Setup | " + " | ".join(KINDS.values()) + " |",
              "|---|" + "---|" * len(KINDS)]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell(c, k, "all") for k in KINDS) + " |" for c in conds]
    lines += ["", "## Implied cases, by steps to the older decision (both conditions)", "",
              "| Setup | 1 step | 2 steps | 3 steps |", "|---|---|---|---|"]
    lines += [f"| {NAMES[c]} | " + " | ".join(cell(c, f"hops{h}", "all") for h in (1, 2, 3)) + " |" for c in conds]
    lines += ["", "## Size and notional cost per plan", "",
              "| Setup | Mean input tokens, fresh / after work | Mean cost, fresh / after work |", "|---|---|---|"]
    for c in conds:
        tok, cost = [], []
        for lv in LEVELS:
            ds = [json.loads(x.read_text(encoding="utf-8")) for x in (HERE / "results" / model / lv / c).glob("r*/*.json")]
            tok.append(f"{sum(d.get('in_tokens') or 0 for d in ds) / max(1, len(ds)) / 1000:.0f}k")
            cost.append(f"${sum(d.get('cost') or 0 for d in ds) / max(1, len(ds)):.2f}")
        lines.append(f"| {NAMES[c]} | {' / '.join(tok)} | {' / '.join(cost)} |")
    quality = HERE / "results" / "record_quality.md"
    if quality.exists():
        lines += ["", quality.read_text(encoding="utf-8").strip()]
    text = "\n".join(lines)
    (HERE / "results" / f"summary_{model}.md").write_text(text + "\n", encoding="utf-8")
    print(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="opus")
    ap.add_argument("--grader", default="opus")
    ap.add_argument("--reps", nargs="+", type=int, default=[1])
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--batch", default="main", choices=list(BATCHES))
    a = ap.parse_args()
    if not a.report:
        jobs = [(a.model, a.grader, lv, r, q, a.batch) for lv in LEVELS for q in cases() for r in a.reps]
        with ThreadPoolExecutor(6) as ex:
            res = list(ex.map(lambda j: one(*j), jobs))
        print({k: res.count(k) for k in ("ok", "skip", "missing")})
    report(a.model)


if __name__ == "__main__":
    main()
