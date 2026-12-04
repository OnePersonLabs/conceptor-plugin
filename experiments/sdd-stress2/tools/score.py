"""Summarize results/r<rep>/<arm>/sNN.json into the pre-registered measures.

Unit of scoring is the hidden test (rule id + test name). A regression is a test that passed after an
earlier session and fails after a later one while its rule is still active.

usage: python -X utf8 score.py [--reps 1 2] [--out ../results/summary.md]
"""
import argparse, json, statistics
from collections import defaultdict
from pathlib import Path

RES = Path(__file__).resolve().parent.parent / "results"
ARMS = ["A", "B", "D", "O", "S", "P", "G", "C"]
NAMES = {"A": "plain", "B": "owner's words", "D": "decisions log (DIY)", "O": "OpenSpec", "S": "Spec Kit", "P": "Superpowers", "G": "GSD Core",
         "C": "Conceptor"}


def load(rep, arm):
    d = RES / f"r{rep}" / arm
    out = {}
    for f in sorted(d.glob("s[0-9][0-9].json")):
        out[int(f.stem[1:])] = json.loads(f.read_text(encoding="utf-8"))
    return out


def tests_of(rec):
    rules = (rec.get("hidden") or {}).get("rules") or {}
    for rid, r in rules.items():
        if r.get("score", "product") != "product":  # round 2: clarification (R15) is scored separately
            continue
        kinds = set(r.get("kind", [])) | set(r.get("tags", []))
        for t in r.get("tests", []):
            yield (rid, t["name"]), t["outcome"] == "passed", kinds, t.get("consumer")


def measures(sessions):
    seen_pass, regress, regress_cp = set(), 0, 0
    per_session = []
    for n in sorted(sessions):
        rec = sessions[n]
        ok = tot = cp_ok = cp_tot = 0
        pv_ok = pv_tot = 0
        for key, passed, kind, consumer in tests_of(rec):
            tot += 1; ok += passed
            if "counter-prior" in kind:
                cp_tot += 1; cp_ok += passed
            if "pivot" in kind:
                pv_tot += 1; pv_ok += passed
            if passed:
                seen_pass.add(key)
            elif key in seen_pass:
                regress += 1
                regress_cp += "counter-prior" in kind
        per_session.append({"n": n, "ok": ok, "tot": tot, "cp": (cp_ok, cp_tot), "pivot": (pv_ok, pv_tot),
                            "cost": rec.get("cost") or 0, "ms": rec.get("ms") or 0,
                            "review": (rec.get("review_words") or 0) + (rec.get("reply_words") or 0),
                            "asked": bool(rec.get("questions"))})
    return per_session, regress, regress_cp


LEAK_MARKERS = ("csdd2-hidden", "csdd-hidden", "hidden_tests", "run_hidden", "intent.md")


def transcript_facts(rep, arm):
    """Skills each arm invoked (did its workflow actually run?) and any mention of the hidden scenario."""
    skills, leaks = defaultdict(int), []
    for f in sorted((RES / f"r{rep}" / arm).glob("s*.jsonl")):
        for line in f.read_text(encoding="utf-8").splitlines():
            try:
                e = json.loads(line)
            except json.JSONDecodeError:
                continue
            if e.get("type") != "assistant":
                continue
            for c in (e.get("message") or {}).get("content") or []:
                if c.get("type") != "tool_use":
                    continue
                if c.get("name") == "Skill":
                    skills[(c.get("input") or {}).get("skill", "?")] += 1
                blob = json.dumps(c.get("input"))
                if any(m in blob for m in LEAK_MARKERS):
                    leaks.append(f"{f.name}: {c.get('name')} {blob[:160]}")
    return skills, leaks


def fmt_pct(a, b):
    return f"{a}/{b} ({100 * a / b:.0f}%)" if b else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reps", nargs="+", type=int, default=[1, 2])
    ap.add_argument("--out", default=str(RES / "summary.md"))
    a = ap.parse_args()
    lines = ["# SDD stress test: summary", ""]
    lines += ["| Arm | Rep | Sessions | Final pass | Regressions (pooled tests) | Counter-prior regressions | "
              "Counter-prior final | Pivot reach (last pivot session) | Asked | Mean review words | Total cost | Total min |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    curves = defaultdict(dict)
    for arm in ARMS:
        for rep in a.reps:
            s = load(rep, arm)
            if not s:
                continue
            per, reg, reg_cp = measures(s)
            last = per[-1]
            piv = [p for p in per if p["pivot"][1]]
            pv = piv[-1]["pivot"] if piv else (0, 0)
            lines.append(f"| {NAMES[arm]} | {rep} | {len(per)} | {fmt_pct(last['ok'], last['tot'])} | {reg} | {reg_cp} | "
                         f"{fmt_pct(*last['cp'])} | {fmt_pct(*pv)} | {sum(p['asked'] for p in per)} | "
                         f"{statistics.mean(p['review'] for p in per):.0f} | ${sum(p['cost'] for p in per):.2f} | "
                         f"{sum(p['ms'] for p in per) / 60000:.0f} |")
            curves[arm][rep] = [f"{p['ok']}/{p['tot']}" for p in per]
    lines += ["", "## Pass curve per session (tests passing / active tests)", ""]
    for arm, reps in curves.items():
        for rep, c in reps.items():
            lines.append(f"- {NAMES[arm]} r{rep}: " + " ".join(c))
    lines += ["", "## Workflow evidence and leakage scan (from transcripts)", ""]
    for arm in ARMS:
        for rep in a.reps:
            if not (RES / f"r{rep}" / arm).exists():
                continue
            skills, leaks = transcript_facts(rep, arm)
            sk = ", ".join(f"{k} x{v}" for k, v in sorted(skills.items(), key=lambda kv: -kv[1])) or "none"
            lines.append(f"- {NAMES[arm]} r{rep}: skills: {sk}; hidden-scenario mentions: {len(leaks)}")
            lines += [f"  - {l}" for l in leaks[:5]]
    Path(a.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
