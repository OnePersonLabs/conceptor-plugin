"""Single-change round: every arm plans every case. Resumable (skips existing outputs).

usage: python -X utf8 run_single.py [--arms A B C2 C1] [--cases T01 ...] [--rep 1] [--jobs 6] [--model sonnet]
"""
import argparse, json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from harness import HERE, call, system_text, READ_ONLY, C1_TOOLS

WS = Path("C:/dev/ctraj/single")
RES = HERE / "results" / "single"


def run_one(model, arm, case, rep):
    out = RES / model / f"r{rep}" / arm / f"{case['id']}.json"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    sf = HERE / "results" / f"system_{arm}.md"
    sf.write_text(system_text(arm), encoding="utf-8")
    prompt = case["request"]
    if arm == "C1":
        prompt = "Use the conceptor:plan-change skill to plan this change.\n\n" + prompt
    if arm == "C1F":  # forced full process: probe of what the plugin's complete handoff adds
        prompt = ("Use the conceptor:plan-change skill to plan this change. Execute its whole process: prepare-design, "
                  "check-design, an independent fresh-context review by a subagent, and handoff, before you return the plan.\n\n" + prompt)
    d = call(prompt, model=model, cwd=WS / f"ws_{arm.replace('C1F', 'C1')}", tools=C1_TOOLS if arm.startswith("C1") else READ_ONLY,
             system_file=sf, plugin=arm.startswith("C1"), budget=8.0 if arm.startswith("C1") else 2.0,
             tag=f"single/{model}/r{rep}/{arm}/{case['id']}")
    out.write_text(json.dumps({k: d.get(k) for k in ("result", "total_cost_usd", "num_turns", "duration_ms", "subagent_stats")},
                              ensure_ascii=False), encoding="utf-8")
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", nargs="+", default=["A", "B", "C2", "C1"])
    ap.add_argument("--cases", nargs="*")
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--model", default="sonnet")
    a = ap.parse_args()
    cases = json.loads((HERE / "cases" / "cases.json").read_text(encoding="utf-8"))
    if a.cases:
        cases = [c for c in cases if c["id"] in a.cases]
    jobs = [(a.model, arm, c, a.rep) for c in cases for arm in a.arms]
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda j: run_one(*j), jobs))
    print(res.count("ok"), "run,", res.count("skip"), "skipped,", len(jobs), "total")


if __name__ == "__main__":
    main()
