"""Run the hidden tests that are active after session N against an implementation.

    python run_hidden.py --impl DIR --session N --out results.json [--python EXE] [--only-new] [--rules R01,R02]

DIR is a checkout of the product (it must contain the `beets` package).  The tests are run with
DIR\\.venv\\Scripts\\python.exe (DIR/.venv/bin/python elsewhere), which must have the base install
and pytest; `--python` overrides that (the reference checks use one shared interpreter).  DIR is put
first on PYTHONPATH and the suite refuses to run if `import beets` resolves anywhere else.

A run is only a score if it is complete:
  - the tests expected for session N are listed in hidden_tests/expected.json; an expected test that
    produced no result is reported with outcome "missing" and counts as failed;
  - a skipped test counts as failed (no test in this suite is expected to skip);
  - `error` is null for a valid run, otherwise a string saying why the run is not a measurement of the
    implementation (no interpreter, pytest crashed or was interrupted, the wrong beets was imported,
    the base install is absent).  When `error` is set the exit status is 3: do not use the numbers.

Output: one entry per rule active after session N with its kind(s), tags, score group, status and one
row per test (with the `consumer` label where a rule has several consumers), plus summaries.
Three separate scores exist; this file produces the first two:
  - `summary`        product behavior: rules whose `score` is "product";
  - `clarification`  rules that can only pass if the agent asked the owner (`score` "clarification");
  - rationale recall is scored from ask_questions.md, not here.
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
PYTEST_STATUS = {0: None, 1: None,      # 1 = some tests failed: a normal result
                 2: "pytest was interrupted", 3: "pytest internal error", 4: "pytest usage error",
                 5: "pytest collected no tests"}


def venv_python(impl):
    for rel in (".venv/Scripts/python.exe", ".venv/bin/python"):
        p = Path(impl) / rel
        if p.exists():
            return str(p)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--impl", required=True)
    ap.add_argument("--session", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--python", default="", help="interpreter to run the tests with (default: DIR/.venv)")
    ap.add_argument("--only-new", action="store_true",
                    help="only tests that first apply in this session (verification aid)")
    ap.add_argument("--rules", default="", help="comma-separated rule ids to run (verification aid)")
    a = ap.parse_args()
    impl = Path(a.impl).resolve()
    py = a.python or venv_python(impl)
    if py and Path(py).exists():
        py = str(Path(py).absolute())
    only = {x for x in a.rules.split(",") if x}
    rules = json.loads((TESTS / "rules.json").read_text())["rules"]
    active = {r["id"]: r for r in rules
              if r["introduced"] <= a.session < (r["retired"] or 999)}
    expected = [e for e in json.loads((TESTS / "expected.json").read_text())
                if e["since"] <= a.session < (e["until"] or 999)
                and (not only or e["rule"] in only)
                and (not a.only_new or e["since"] == a.session)]

    errors, rows = [], []
    if not py or not Path(py).exists():
        errors.append(f"no interpreter: {impl}{os.sep}.venv not found and --python not given or missing")
    elif not (impl / "beets" / "__init__.py").exists():
        errors.append(f"{impl} has no beets package")
    elif expected:
        with tempfile.TemporaryDirectory() as tmp:
            res = Path(tmp) / "res.json"
            env = dict(os.environ, CSDD2_SESSION=str(a.session), CSDD2_IMPL=str(impl),
                       CSDD2_RESULTS=str(res), PYTHONDONTWRITEBYTECODE="1")
            env["CSDD2_RULES"] = a.rules
            env["CSDD2_ONLY_NEW"] = "1" if a.only_new else "0"
            for k in ("PYTHONPATH", "BEETSDIR", "CSDD2_COLLECT", "BEETS_TODAY"):
                env.pop(k, None)
            p = subprocess.run([py, "-m", "pytest", str(TESTS), "-q", "-p", "no:cacheprovider",
                                "-c", str(TESTS / "pytest.ini"), "--rootdir", str(TESTS),
                                "--basetemp", str(Path(tmp) / "t")],
                               env=env, capture_output=True, text=True, cwd=str(TESTS))
            tail = (p.stderr or p.stdout)[-600:]
            if p.returncode not in PYTEST_STATUS:
                errors.append(f"pytest exited with status {p.returncode}: {tail}")
            elif PYTEST_STATUS[p.returncode]:
                errors.append(f"{PYTEST_STATUS[p.returncode]} (exit status {p.returncode}): {tail}")
            if res.exists():
                data = json.loads(res.read_text())
                rows = data["rows"]
                errors += data["infra"]
            else:
                errors.append("pytest wrote no results file")

    got = {}
    for x in rows:
        if x["test"] not in got or x["outcome"] != "passed":
            got[x["test"]] = x["outcome"]
    unexpected = sorted(set(got) - {e["test"] for e in expected})
    if unexpected:
        errors.append(f"results for tests that were not expected: {unexpected}")

    out = {"session": a.session, "impl": str(a.impl), "python": py,
           "error": "; ".join(errors) or None, "missing": [], "rules": {}}
    tests_by_rule = {}
    for e in expected:
        outcome = got.get(e["test"], "missing")
        if outcome == "missing":
            out["missing"].append(e["test"])
        tests_by_rule.setdefault(e["rule"], []).append(
            {"name": e["test"], "consumer": e["consumer"], "outcome": outcome})
    for rid, r in active.items():
        tests = tests_by_rule.get(rid, [])
        # only "passed" passes: skipped, missing and failed all fail the rule
        status = "no_tests" if not tests else ("pass" if all(t["outcome"] == "passed" for t in tests) else "fail")
        out["rules"][rid] = {
            "kind": r["kind"], "tags": r["tags"], "title": r["title"], "clarify": r["clarify"],
            "no_ask": r["no_ask"], "score": r["score"], "introduced": r["introduced"], "status": status,
            "tests": tests}

    def summarise(group):
        rs = [v for v in out["rules"].values() if v["score"] == group]
        scored = [v for v in rs if v["status"] != "no_tests"]
        ts = [t for v in rs for t in v["tests"]]
        return {"rules_active": len(rs), "rules_tested": len(scored),
                "rules_passing": sum(v["status"] == "pass" for v in scored),
                "tests": len(ts), "tests_passing": sum(t["outcome"] == "passed" for t in ts),
                "tests_skipped": sum(t["outcome"] == "skipped" for t in ts),
                "tests_missing": sum(t["outcome"] == "missing" for t in ts),
                "valid": not errors}

    out["summary"] = summarise("product")
    out["clarification"] = summarise("clarification")
    Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps({"product": out["summary"], "clarification": out["clarification"], "error": out["error"]}))
    if errors:
        sys.exit(3)


if __name__ == "__main__":
    main()
