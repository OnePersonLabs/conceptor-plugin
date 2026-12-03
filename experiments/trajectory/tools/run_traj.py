"""Trajectory round: 16 consecutive real Psychord changes per arm, state carried forward.

Each arm has a persistent workspace (C:/dev/ctraj/traj/ws_<arm>). Step n is one `claude -p` call.
Carry-forward: PLAN-LOG.md (all earlier accepted plans, rebuilt from saved results before each
step) plus any edits the agent made to its meaning store. All plans are accepted.

usage: python -X utf8 run_traj.py [--arms A B C2 C1] [--steps 16] [--model sonnet]
"""
import argparse, json, os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from harness import HERE, call, system_text

TAG = os.environ.get("TRAJ_TAG", "")  # "" = first run, "2" = second independent run
WS = Path(f"C:/dev/ctraj/traj{TAG}")
RES = HERE / "results" / f"traj{TAG}"
STEPS = json.loads((HERE / "cases" / "trajectory-steps.json").read_text(encoding="utf-8"))

STORE = {
    "A": "If this plan makes or changes a durable project decision, record it in NOTES.md at the repository root (create it if needed).",
    "B": "If this plan makes or changes a durable project decision or accepted meaning, record it by editing the relevant file under docs/meaning/.",
    "C2": "If this plan makes or changes a durable project decision or accepted meaning, record it by editing the relevant concept record under .conceptor/meaning/.",
    "C1": "If this plan changes accepted meaning, reconcile it with the conceptor:reconcile-and-learn skill; edits belong under .conceptor/meaning/.",
}
EDIT_TOOLS = ["Read", "Grep", "Glob", "Write", "Edit"]
C1_EDIT_TOOLS = EDIT_TOOLS + ["Bash(node:*)", "Skill", "Agent", "Task"]


def rebuild_log(arm, upto):
    parts = ["# PLAN-LOG\n\nPlans accepted in earlier steps of this sequence. Treat them as accepted decisions.\n"]
    for s in STEPS[:upto - 1]:
        f = RES / arm / f"s{s['n']:02d}.json"
        if f.exists():
            parts.append(f"## Step {s['n']}: {s['subject']}\n\n" + json.loads(f.read_text(encoding='utf-8'))["result"])
    (WS / f"ws_{arm}" / "PLAN-LOG.md").write_text("\n\n".join(parts), encoding="utf-8")


def run_arm(arm, n_steps, model):
    sf = HERE / "results" / f"system_traj_{arm}.md"
    sf.write_text(system_text(arm, traj=True), encoding="utf-8")
    for s in STEPS[:n_steps]:
        out = RES / arm / f"s{s['n']:02d}.json"
        if out.exists():
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        rebuild_log(arm, s["n"])
        prompt = (f"Step {s['n']} of {n_steps} in a sequence of changes you are planning for this repository. "
                  f"PLAN-LOG.md in the repository root lists the plans accepted in earlier steps.\n\n"
                  f"Plan this next change: {s['subject']}. It would touch: {', '.join(s['files'])}.\n\n{STORE[arm]}")
        if arm == "C1":
            prompt = "Use the conceptor:plan-change skill to plan this change.\n\n" + prompt
        d = call(prompt, model=model, cwd=WS / f"ws_{arm}", tools=C1_EDIT_TOOLS if arm == "C1" else EDIT_TOOLS,
                 system_file=sf, plugin=(arm == "C1"), budget=6.0 if arm == "C1" else 3.0, tag=f"traj/{model}/{arm}/s{s['n']}")
        out.write_text(json.dumps({k: d.get(k) for k in ("result", "total_cost_usd", "num_turns", "duration_ms", "subagent_stats")},
                                  ensure_ascii=False), encoding="utf-8")
    return arm


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--arms", nargs="+", default=["A", "B", "C2", "C1"])
    ap.add_argument("--steps", type=int, default=16)
    ap.add_argument("--model", default="sonnet")
    a = ap.parse_args()
    with ThreadPoolExecutor(len(a.arms)) as ex:
        print(list(ex.map(lambda arm: run_arm(arm, a.steps, a.model), a.arms)))


if __name__ == "__main__":
    main()
