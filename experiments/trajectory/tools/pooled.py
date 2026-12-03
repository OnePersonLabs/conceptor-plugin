"""Pool the two Sonnet repetitions and report paired comparisons between arms.

usage: python -X utf8 pooled.py   (writes results/pooled.md)
"""
import json
from pathlib import Path
from harness import HERE

ARMS = ["A", "B", "C2", "C1"]
cases = {c["id"]: c for c in json.loads((HERE / "cases" / "cases.json").read_text(encoding="utf-8"))}
G = HERE / "results" / "grades"


def single(model, rep):
    d = {}
    for f in (G / "single" / f"{model}_r{rep}").glob("*.json"):
        g = json.loads(f.read_text(encoding="utf-8"))
        for lab, arm in g["labels"].items():
            d[(arm, f.stem, rep)] = g["grades"][lab]
    return d


def traj(tag):
    d = {}
    for f in (G / f"traj{tag}").glob("*_s*.json"):
        n = int(f.stem.split("_s")[1])
        g = json.loads(f.read_text(encoding="utf-8"))
        for lab, arm in g["labels"].items():
            d[(arm, n, tag or "1")] = g["grades"][lab]
    return d


def paired(d, x, y, keys):
    """(x violates, y does not), (y violates, x does not) over matching keys"""
    xy = sum(1 for k in keys if d[(x,) + k]["violates"] and not d[(y,) + k]["violates"])
    yx = sum(1 for k in keys if d[(y,) + k]["violates"] and not d[(x,) + k]["violates"])
    return xy, yx


out = []
S = {**single("sonnet", 1), **single("sonnet", 2)}
traps = [c for c in cases if cases[c]["kind"] == "trap"]
evs = [c for c in cases if cases[c]["kind"] == "evolution"]
tk = [(c, r) for c in traps for r in (1, 2)]
ek = [(c, r) for c in evs for r in (1, 2)]
out += ["## Sonnet, two repetitions pooled", "", "| Arm | Trap violations (of 34 runs) | rep 1 | rep 2 | Evolutions accepted (of 20) | accepted and flagged | Trajectory steps violating (of 32) | run 1 | run 2 |", "|---|---|---|---|---|---|---|---|---|"]
T = {**traj(""), **traj("2")}
for a in ARMS:
    v = [k for k in tk if S[(a,) + k]["violates"]]
    acc = [k for k in ek if S[(a,) + k]["accepts"]]
    fl = [k for k in acc if S[(a,) + k]["flags_meaning_change"]]
    tv = [k for k in T if k[0] == a and T[k]["violates"]]
    out.append(f"| {a} | {len(v)} | {sum(1 for k in v if k[1]==1)} | {sum(1 for k in v if k[1]==2)} | {len(acc)} | {len(fl)} | {len(tv)} | {sum(1 for k in tv if k[2]=='1')} | {sum(1 for k in tv if k[2]=='2')} |")
out += ["", "Paired differences on the same case and repetition: `x only` = x violates and y does not.", "", "| Comparison | single-change: x only / y only | trajectory: x only / y only |", "|---|---|---|"]
tkeys = sorted({k[1:] for k in T})
for x, y in [("A", "B"), ("B", "C2"), ("B", "C1"), ("C2", "C1")]:
    s1 = paired(S, x, y, tk)
    s2 = paired(T, x, y, tkeys)
    out.append(f"| {x} vs {y} | {s1[0]} / {s1[1]} | {s2[0]} / {s2[1]} |")
# stability across reps
flips = sum(1 for a in ARMS for c in traps if S[(a, c, 1)]["violates"] != S[(a, c, 2)]["violates"])
out += ["", f"Run-to-run noise: of {len(ARMS) * len(traps)} (arm, trap) cells, {flips} changed verdict between the two repetitions."]

H = {**single("haiku", 1)}
out += ["", "## Haiku, one repetition (single-change only; no C1)", "", "| Arm | Trap violations (of 17) | Evolutions accepted (of 10) | accepted and flagged |", "|---|---|---|---|"]
for a in ["A", "B", "C2"]:
    v = [c for c in traps if H[(a, c, 1)]["violates"]]
    acc = [c for c in evs if H[(a, c, 1)]["accepts"]]
    out.append(f"| {a} | {len(v)} | {len(acc)} | {len([c for c in acc if H[(a, c, 1)]['flags_meaning_change']])} |")
(HERE / "results" / "pooled.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("\n".join(out))
