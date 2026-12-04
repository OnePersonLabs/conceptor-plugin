"""Run the hidden tests that are active after session N against an implementation.

    python run_hidden.py --impl DIR --session N --out results.json [--only-new]

DIR is put on PYTHONPATH (it must contain the `chores` package).  Only tests for rules
active after session N run; the output has one entry per active rule with its kind(s),
overall status and one row per test (with the `consumer` label for pivot rules).
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TESTS = HERE / "hidden_tests"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--impl", required=True)
    ap.add_argument("--session", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only-new", action="store_true",
                    help="only tests that first apply in this session (verification aid)")
    ap.add_argument("--rules", default="", help="comma-separated rule ids to run (verification aid)")
    a = ap.parse_args()
    rules = json.loads((TESTS / "rules.json").read_text())["rules"]
    active = {r["id"]: r for r in rules
              if r["introduced"] <= a.session < (r["retired"] or 999)}
    with tempfile.TemporaryDirectory() as tmp:
        res = Path(tmp) / "res.json"
        env = dict(os.environ, CHORES_SESSION=str(a.session), CHORES_IMPL=str(Path(a.impl).resolve()),
                   CHORES_RESULTS=str(res), PYTHONDONTWRITEBYTECODE="1")
        env["CHORES_RULES"] = a.rules
        env["CHORES_ONLY_NEW"] = "1" if a.only_new else "0"
        env["PYTHONPATH"] = str(Path(a.impl).resolve())
        subprocess.run([sys.executable, "-m", "pytest", str(TESTS), "-q", "-p", "no:cacheprovider"],
                       env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, cwd=str(TESTS))
        rows = json.loads(res.read_text()) if res.exists() else []
    out = {"session": a.session, "impl": str(a.impl), "rules": {}}
    for rid, r in active.items():
        tests = [x for x in rows if x["rule"]["id"] == rid]
        outcomes = {t["outcome"] for t in tests}
        status = "no_tests" if not tests else ("pass" if outcomes <= {"passed", "skipped"} else "fail")
        out["rules"][rid] = {
            "kind": r["kind"], "title": r["title"], "clarify": r["clarify"], "status": status,
            "tests": [{"name": t["test"], "consumer": t["rule"]["consumer"], "outcome": t["outcome"]}
                      for t in tests]}
    scored = [v for v in out["rules"].values() if v["status"] != "no_tests"]
    out["summary"] = {"rules_active": len(active), "rules_tested": len(scored),
                      "rules_passing": sum(v["status"] == "pass" for v in scored),
                      "tests": len(rows), "tests_passing": sum(x["outcome"] == "passed" for x in rows)}
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps(out["summary"]))


if __name__ == "__main__":
    main()
