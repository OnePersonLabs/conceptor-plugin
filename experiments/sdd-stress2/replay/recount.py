"""Recount the comparison from the published records. Requires Python 3 and Git."""

import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from builds import BUILDS, HERE, RESULTS


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def record_size(name, paths):
    # Every record file is an addition, so it can be extracted without the upstream tree.
    patch = HERE / (name + ".patch")
    with TemporaryDirectory() as directory:
        subprocess.run(
            ["git", "apply", "--whitespace=nowarn",
             *("--include=" + p for p in paths), str(patch)],
            cwd=directory, check=True,
        )
        files = list(Path(directory).rglob("*.md"))
        if not files:
            raise ValueError(f"No Markdown records found in {patch}")
        return len(files), sum(len(p.read_text(encoding="utf-8").split()) for p in files)


def main():
    judged = read(RESULTS / "ask/judged.json")
    print("| Setup | Raw /67 | Adjusted /67 | Behavior /13 | Reason /13 | Asked /15 | Files | Words | API estimate |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for arm, (name, *paths) in BUILDS.items():
        sessions = [read(RESULTS / arm / f"s{i:02}.json") for i in range(1, 16)]
        final = sessions[-1]["hidden"]
        tests = [test for rule in final["rules"].values() if rule["score"] == "product"
                 for test in rule["tests"]]
        if len(tests) != 67 or any(t["outcome"] not in ("passed", "failed") for t in tests):
            raise ValueError(f"Unexpected test set for {arm}")
        passed = sum(t["outcome"] == "passed" for t in tests)
        # The editorial R25 adjustment is visible alongside the frozen result.
        # See comparison.md for the disputed test and the actual removal notices.
        doc_test, = [t for t in final["rules"]["R25"]["tests"]
                     if t["name"] == "test_docs_no_longer_describe_incremental_import"]
        adjusted = passed + (doc_test["outcome"] == "failed")
        answers = [judged[f"{arm}/Q{i}"] for i in range(1, 14)]
        behavior = sum(q["behavior"] for q in answers)
        reason = sum(q["reason"] for q in answers)
        asked = sum(bool(s["questions"]) for s in sessions)
        cost = sum(s["cost"] for s in sessions)
        files, words = record_size(name, paths)
        print(f"| {name} | {passed} | {adjusted} | {behavior} | {reason} | {asked} "
              f"| {files} | {words:,} | ${cost:.2f} |")


if __name__ == "__main__":
    main()
