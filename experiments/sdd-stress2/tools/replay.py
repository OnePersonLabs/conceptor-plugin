"""Re-run one session several times from each arm's own earlier state (see BRIEF.md, addendum).

Each replay clones the arm's replicate workspace, checks out its commit for session N-1, and runs session N
fresh through run.run_session, so the prompt, simulated user and scoring are identical to the main run.

usage: python -X utf8 replay.py --from-rep 1 --session 16 --times 5 [--arms A B O S P C]
"""
import argparse, subprocess
from concurrent.futures import ThreadPoolExecutor
import run


def replay(arm, rep, n, k, model):
    src = run.RUNS / f"r{rep}" / arm
    ws = run.RUNS / f"replay{n}" / f"{arm}{k}"
    res = run.HERE / "results" / f"replay{n}" / arm / str(k)
    if not ws.exists():
        ws.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", str(src), str(ws)], check=True)
        sha = run.git(ws, "log", "--format=%H", f"--grep=^session {n - 1:02d}$", "-1").stdout.strip()
        if not sha:
            raise RuntimeError(f"{arm}: no session {n - 1:02d} commit")
        run.git(ws, "checkout", "-q", "-B", "replay", sha)
        run.git(ws, "config", "user.email", "bench@local")
        run.git(ws, "config", "user.name", "bench")
    msg = (run.SCEN / "sessions" / f"{n:02d}.md").read_text(encoding="utf-8")
    try:
        run.run_session(arm, ws, n, msg, model, res)
    except Exception as e:
        res.mkdir(parents=True, exist_ok=True)
        (res / f"s{n:02d}.error.txt").write_text(repr(e), encoding="utf-8")
        return f"{arm}{k}: {e!r}"[:200]
    return f"{arm}{k}: done"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-rep", type=int, default=1)
    ap.add_argument("--session", type=int, default=16)
    ap.add_argument("--times", type=int, default=5)
    ap.add_argument("--arms", nargs="+", default=["A", "B", "D", "O", "S", "P", "C"])
    ap.add_argument("--model", default="sonnet")
    a = ap.parse_args()
    jobs = [(arm, k) for k in range(1, a.times + 1) for arm in a.arms]
    with ThreadPoolExecutor(len(a.arms)) as ex:
        for line in ex.map(lambda j: replay(j[0], a.from_rep, a.session, j[1], a.model), jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main()
