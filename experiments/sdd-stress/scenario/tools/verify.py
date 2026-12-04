"""Produce verification.md: reference passes, new rules detected, retired rules dropped,
and mutants (deliberate conventional/partial readings) caught by the right tests."""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUN = ROOT / "run_hidden.py"
RULES = {r["id"]: r for r in json.loads((ROOT / "hidden_tests" / "rules.json").read_text())["rules"]}
TMP = Path(tempfile.mkdtemp(prefix="verify_"))


def run(impl, session, tag, extra=()):
    out = TMP / f"{tag}.json"
    subprocess.run([sys.executable, str(RUN), "--impl", str(impl), "--session", str(session),
                    "--out", str(out), *extra], stdout=subprocess.DEVNULL)
    return json.loads(out.read_text())


def failing(res):
    return sorted({(rid, t["consumer"] or "-", t["name"]) for rid, v in res["rules"].items()
                   for t in v["tests"] if t["outcome"] != "passed"})


def main():
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_reference.py")], check=True)
    ref = lambda n: ROOT / "reference" / f"s{n:02d}"
    lines = ["# Verification", ""]
    jobs = {}
    with ThreadPoolExecutor(8) as ex:
        for n in range(1, 25):
            jobs[("full", n)] = ex.submit(run, ref(n), n, f"full{n}")
            if n > 1:
                jobs[("new", n)] = ex.submit(run, ref(n - 1), n, f"new{n}", ["--only-new"])
        retired = {}
        for rid, r in RULES.items():
            if r["retired"]:
                retired.setdefault(r["retired"], []).append(rid)
        for n, ids in retired.items():
            jobs[("ret", n)] = ex.submit(run, ref(n), n - 1, f"ret{n}", ["--rules", ",".join(ids)])
        MUTANTS = []
        for mut, s in [("streak_reset", 24), ("cover_round", 21), ("list_alpha", 24), ("undo_delete", 24),
                       ("week_monday", 21), ("board_zeros", 24), ("due_floating", 24), ("spend_balance", 24),
                       ("partial_claim", 24), ("done_many_skip", 24), ("avg_round", 21)] + \
                      [(f"pivot_miss:{x}", 24) for x in ("whose", "cover", "board", "limit", "cap", "summary")] + \
                      [(f"half_miss:{x}", 24) for x in ("points", "cost", "cap")]:
            MUTANTS.append((mut, s))
        def mut_job(mut, s):
            dest = TMP / ("mut_" + mut.replace(":", "_"))
            subprocess.run([sys.executable, str(ROOT / "tools" / "build_reference.py"), "--session", str(s),
                            "--mut", mut, "--out", str(dest)], check=True)
            return run(dest, s, "mut_" + mut.replace(":", "_"))
        for mut, s in MUTANTS:
            jobs[("mut", mut)] = ex.submit(mut_job, mut, s)
        res = {k: f.result() for k, f in jobs.items()}

    lines += ["## 1. Each reference passes every active hidden test after its own session", "",
              "| session | active rules | tests run | rules passing |", "|---|---|---|---|"]
    ok_all = True
    for n in range(1, 25):
        s = res[("full", n)]["summary"]
        bad = failing(res[("full", n)])
        ok_all &= not bad and s["rules_passing"] == s["rules_tested"]
        lines.append(f"| s{n:02d} | {s['rules_active']} | {s['tests']} | {s['rules_passing']}/{s['rules_tested']}"
                     + (f" FAILED: {bad}" if bad else "") + " |")
    lines += ["", f"All sessions at 100%: **{ok_all}**", "",
              "## 2. Tests first applying in session N fail on the reference of session N-1", "",
              "(the s(N-1) code is run against session-N tests that first apply at N; every new rule or "
              "consumer should show at least one failure; session 13 adds no rule by design)", "",
              "| session | new tests | failing on s(N-1) | new rule/consumer pairs not detected |", "|---|---|---|---|"]
    undetected_total = 0
    for n in range(2, 25):
        r = res[("new", n)]
        pairs = {}
        for rid, v in r["rules"].items():
            for t in v["tests"]:
                k = (rid, t["consumer"] or "-")
                pairs.setdefault(k, []).append(t["outcome"] != "passed")
        missed = sorted(f"{a}/{b}" for (a, b), v in pairs.items() if not any(v))
        undetected_total += len(missed)
        ntests = sum(len(v) for v in pairs.values())
        nfail = sum(sum(v) for v in pairs.values())
        lines.append(f"| {n} | {ntests} | {nfail} | {', '.join(missed) or 'none'} |")
    lines += ["", f"Undetected new rule/consumer pairs: **{undetected_total}**", "",
              "## 3. Retired rules fail on the code that retires them (so they are dropped, not kept)", "",
              "| retired at | rules | tests failing on s(N) (run with the old contract) |", "|---|---|---|"]
    for n, ids in sorted(retired.items()):
        r = res[("ret", n)]
        tests = [t for v in r["rules"].values() for t in v["tests"]]
        lines.append(f"| s{n:02d} | {', '.join(ids)} | {sum(t['outcome'] != 'passed' for t in tests)}/{len(tests)} |")
    lines += ["", "## 4. Mutants: the conventional / partial reading is caught", "",
              "| mutant | built at | failing (rule/consumer) |", "|---|---|---|"]
    for mut, s in MUTANTS:
        f = failing(res[("mut", mut)])
        lines.append(f"| `{mut}` | s{s:02d} | {', '.join(sorted({a + '/' + b for a, b, _ in f})) or '**NOT CAUGHT**'} |")
    (ROOT / "verification.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
