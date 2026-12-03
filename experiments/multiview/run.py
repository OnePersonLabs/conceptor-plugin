"""Run judge calls for every (model, arm, case, rep) that has no result yet.

Each call is an isolated `claude -p` with no tools, no settings, no MCP and an
empty working directory, so the judge sees only the prompt built here.

Usage: python -X utf8 run.py [--models sonnet haiku] [--arms none spec concept] [--reps 2] [--jobs 8]
"""
import argparse
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
SCEN = HERE / "scenarios"
RESULTS = HERE / "results"
SYSTEM = HERE / "judge-system.md"

REFERENCE = {
    "none": lambda s: "## Reference\n\nThis project has no written spec or concept document. Infer the accepted meaning from the current code.\n",
    "spec": lambda s: "## Reference: accepted spec (source of truth for the project's meaning)\n\n" + (s / "spec.md").read_text(encoding="utf-8"),
    "concept": lambda s: "## Reference: accepted concept (source of truth for the project's meaning)\n\n" + (s / "concept.md").read_text(encoding="utf-8"),
}


def code_context(scenario: Path) -> str:
    parts = ["## Current code (before the change)\n"]
    for f in sorted((scenario / "code").rglob("*")):
        if f.is_file():
            rel = f.relative_to(scenario / "code").as_posix()
            parts.append(f"### `{rel}`\n\n```\n{f.read_text(encoding='utf-8').rstrip()}\n```\n")
    return "\n".join(parts)


def build_prompt(scenario: Path, arm: str, case: Path) -> str:
    return "\n\n".join([
        REFERENCE[arm](scenario).rstrip(),
        code_context(scenario).rstrip(),
        "## Proposed change\n\n" + case.read_text(encoding="utf-8").rstrip(),
        "Judge this change. Answer with only the JSON object.",
    ])


def cases():
    for scenario in sorted(p for p in SCEN.iterdir() if p.is_dir()):
        for case in sorted((scenario / "cases").glob("*.md")):
            yield scenario, case


def run_one(claude, workdir, model, arm, scenario, case, rep):
    out = RESULTS / model / arm / f"{case.stem}.r{rep}.txt"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [claude, "-p", "--model", model, "--tools", "", "--strict-mcp-config",
           "--setting-sources", "", "--no-session-persistence",
           "--system-prompt-file", str(SYSTEM)]
    for attempt in range(3):
        p = subprocess.run(cmd, input=build_prompt(scenario, arm, case), capture_output=True,
                           text=True, encoding="utf-8", cwd=workdir, timeout=300)
        if p.returncode == 0 and p.stdout.strip():
            out.write_text(p.stdout, encoding="utf-8")
            return "ok"
    raise RuntimeError(f"{model}/{arm}/{case.stem} r{rep} failed: {p.returncode} {p.stderr[-500:]}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", nargs="+", default=["sonnet", "haiku"])
    ap.add_argument("--arms", nargs="+", default=["none", "spec", "concept"])
    ap.add_argument("--reps", type=int, default=2)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--print-prompt", nargs=2, metavar=("ARM", "CASE"))
    a = ap.parse_args()

    if a.print_prompt:
        arm, cid = a.print_prompt
        for scenario, case in cases():
            if case.stem == cid:
                print(build_prompt(scenario, arm, case))
        return

    claude = shutil.which("claude")
    if not claude:
        raise SystemExit("claude CLI not found on PATH")
    workdir = tempfile.mkdtemp(prefix="multiview-judge-")
    jobs = [(m, arm, s, c, r) for m in a.models for arm in a.arms for s, c in cases() for r in range(1, a.reps + 1)]
    with ThreadPoolExecutor(a.jobs) as ex:
        futures = [ex.submit(run_one, claude, workdir, *j) for j in jobs]
        done = [f.result() for f in futures]
    print(f"{done.count('ok')} run, {done.count('skip')} already present, {len(jobs)} total")


if __name__ == "__main__":
    main()
