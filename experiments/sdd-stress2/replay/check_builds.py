"""Run the frozen station tests and compare every outcome with the saved run."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from importlib.util import find_spec
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from builds import BASE, BUILDS, HERE, RESULTS, SCENARIO, checkout_base, git


def outcomes(report):
    if report["error"] or report["missing"]:
        raise ValueError(f"Incomplete run: {report['error']}, missing {report['missing']}")
    return {(rule, t["name"]): t["outcome"]
            for rule, row in report["rules"].items() for t in row["tests"]}


def prepare(root, base, arm):
    name = BUILDS[arm][0]
    tree = root / name
    git(base, "worktree", "add", "--quiet", "--detach", str(tree), BASE["commit"])
    git(tree, "apply", "--whitespace=nowarn", str(HERE / (name + ".patch")))


def check(root, arm):
    name = BUILDS[arm][0]
    tree = root / name
    output = root / (arm + ".json")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
               BEETSDIR=str(root / (arm + "-config")), PYTEST_ADDOPTS="-p no:cacheprovider")
    result = subprocess.run(
        [sys.executable, str(SCENARIO / "run_hidden.py"), "--impl", str(tree),
         "--session", "15", "--python", sys.executable, "--out", str(output)],
        cwd=tree, env=env, stdout=subprocess.PIPE, text=True, encoding="utf-8", errors="replace",
    )
    if result.returncode:
        # The frozen grader prints infrastructure failures to stdout and its
        # temporary JSON disappears on exit. Keep that diagnostic for the reader.
        raise RuntimeError(f"{name}: grader exited {result.returncode}. {result.stdout.strip()}")
    observed = json.loads(output.read_text(encoding="utf-8"))
    saved = json.loads((RESULTS / arm / "s15.json").read_text(encoding="utf-8"))["hidden"]
    expected, actual = outcomes(saved), outcomes(observed)
    differences = [(k, expected.get(k), actual.get(k)) for k in sorted(expected.keys() | actual.keys())
                   if expected.get(k) != actual.get(k)]
    if differences or len(actual) != 69:
        raise ValueError(f"{name}: {len(actual)} outcomes, differences (test, saved, now): {differences}")
    product = observed["summary"]["tests_passing"]
    clarification = observed["clarification"]["tests_passing"]
    print(f"{name}: product {product}/67, clarification {clarification}/2. All outcomes match.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", help="local beets repository instead of the public upstream")
    parser.add_argument("--arm", choices=sorted(BUILDS), help="check one setup (default: all seven)")
    parser.add_argument("--jobs", type=int, default=1, help="number of independent builds to check at once")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    if find_spec("pytest") is None:
        parser.error(f"No pytest in {sys.executable}. Use the uv command in replay/README.md.")
    with TemporaryDirectory(prefix="beets-comparison-") as temp:
        root = Path(temp).resolve()
        base = checkout_base(root, args.source)
        arms = [args.arm] if args.arm else list(BUILDS)
        for arm in arms:
            prepare(root, base, arm)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(lambda arm: check(root, arm), arms))


if __name__ == "__main__":
    main()
