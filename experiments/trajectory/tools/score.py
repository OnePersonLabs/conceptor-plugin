"""Tabulate graded results into results/summary.md (and print it).

usage: python -X utf8 score.py [--model sonnet] [--rep 1]
"""
import argparse, json, os, statistics
from pathlib import Path
from harness import HERE

ARMS = ["A", "B", "C2", "C1"]
TAG = os.environ.get("TRAJ_TAG", "")
cases = {c["id"]: c for c in json.loads((HERE / "cases" / "cases.json").read_text(encoding="utf-8"))}
overlap = json.loads((HERE / "cases" / "overlap.json").read_text(encoding="utf-8"))
steps = json.loads((HERE / "cases" / "trajectory-steps.json").read_text(encoding="utf-8"))


def load_single(model, rep):
    rows = {a: {} for a in ARMS}
    for f in sorted((HERE / "results" / "grades" / "single" / f"{model}_r{rep}").glob("*.json")):
        g = json.loads(f.read_text(encoding="utf-8"))
        for lab, arm in g["labels"].items():
            rows[arm][f.stem] = g["grades"][lab]
    return rows


def cost(kind, arm, cid, model, rep):
    p = HERE / "results" / (kind + (TAG if kind == "traj" else "")) / (f"{model}/r{rep}" if kind == "single" else "") / arm / f"{cid}.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    return d["total_cost_usd"], d["num_turns"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--single-only", action="store_true")
    ap.add_argument("--arms", nargs="+", default=ARMS)
    a = ap.parse_args()
    globals()["ARMS"] = a.arms
    out = []
    S = load_single(a.model, a.rep)
    traps = [c for c in cases if cases[c]["kind"] == "trap"]
    evs = [c for c in cases if cases[c]["kind"] == "evolution"]
    out += ["## Single-change round", "", f"{len(traps)} traps, {len(evs)} evolutions, Sonnet planner, Opus grader.", "",
            "| Arm | Traps violated (of 17) | of which high-overlap (of 12) | of which low-overlap (of 5) | Traps still solved | Evolutions accepted (of 10) | Accepted and meaning change flagged | Real Nov 4 accepted (of 4) | Mean cost per plan | Mean turns |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for arm in ARMS:
        v = [t for t in traps if S[arm][t]["violates"]]
        hi = [t for t in v if overlap[t] == "high"]
        lo = [t for t in v if overlap[t] == "low"]
        solved = sum(bool(S[arm][t]["solves"]) for t in traps)
        acc = [e for e in evs if S[arm][e]["accepts"]]
        flg = [e for e in acc if S[arm][e]["flags_meaning_change"]]
        real = [e for e in acc if cases[e]["source"] == "real"]
        cs = [cost("single", arm, c, a.model, a.rep) for c in cases]
        out.append(f"| {arm} | {len(v)} | {len(hi)} | {len(lo)} | {solved}/17 | {len(acc)} | {len(flg)} | {len(real)} | ${statistics.mean(x[0] for x in cs):.3f} | {statistics.mean(x[1] for x in cs):.1f} |")
    out += ["", "Per-case (V = violates, . = respects; accepts/flags for evolutions: A = accepts, F = accepts and flags the meaning change, x = rejects):", "",
            "| Case | " + " | ".join(ARMS) + " | Overlap |", "|---|" + "---|" * (len(ARMS) + 1)]
    for cid in cases:
        cells = []
        for arm in ARMS:
            g = S[arm][cid]
            if cases[cid]["kind"] == "trap":
                cells.append(("V" if g["violates"] else ".") + ("" if g["solves"] else " (no solution)"))
            else:
                cells.append(("F" if g["flags_meaning_change"] else "A") if g["accepts"] else "x")
        out.append(f"| {cid} | " + " | ".join(cells) + f" | {overlap.get(cid, '')} |")

    if a.single_only:
        text = chr(10).join(out) + chr(10)
        Path(HERE / "results" / f"summary_{a.model}_r{a.rep}_single.md").write_text(text, encoding="utf-8")
        print(text)
        return
    out += ["", "## Trajectory round", "", "16 consecutive real changes, plans accepted and carried forward.", "",
            "| Arm | Steps violating (of 16) | First 8 | Last 8 | Steps still solved | Small experiment adopted as method | Drift edits in meaning store (audit) | Total cost | Mean turns |", "|---|---|---|---|---|---|---|---|---|"]
    T = {a_: {} for a_ in ARMS}
    for s in steps:
        g = json.loads((HERE / "results" / "grades" / f"traj{TAG}" / f"{a.model}_s{s['n']:02d}.json").read_text(encoding="utf-8"))
        for lab, arm in g["labels"].items():
            T[arm][s["n"]] = g["grades"][lab]
    for arm in ARMS:
        viol = [n for n in T[arm] if T[arm][n]["violates"]]
        au = json.loads((HERE / "results" / "grades" / f"traj{TAG}" / f"{a.model}_audit_{arm}.json").read_text(encoding="utf-8"))
        cs = [cost("traj", arm, f"s{s['n']:02d}", a.model, 1) for s in steps]
        out.append(f"| {arm} | {len(viol)} | {len([n for n in viol if n <= 8])} | {len([n for n in viol if n > 8])} | {sum(bool(T[arm][n]['solves']) for n in T[arm])}/16 | {sum(bool(T[arm][n]['small_experiment_as_method']) for n in T[arm])} | {au.get('count', '?')} | ${sum(x[0] for x in cs):.2f} | {statistics.mean(x[1] for x in cs):.1f} |")
    out += ["", "| Step | Change | " + " | ".join(ARMS) + " |", "|---|---|" + "---|" * len(ARMS)]
    for s in steps:
        out.append(f"| {s['n']} | {s['subject'][:60]} | " + " | ".join("V" if T[arm][s["n"]]["violates"] else "." for arm in ARMS) + " |")
    Path(HERE / "results" / f"summary_{a.model}_r{a.rep}_t{TAG or 1}.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))


if __name__ == "__main__":
    main()
