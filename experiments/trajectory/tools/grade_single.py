"""Blind grading of the single-change round: one grader call per case sees all arms' plans
shuffled and labelled P1..Pn. The label->arm map is stored beside the grade, never shown.

usage: python -X utf8 grade_single.py [--rep 1] [--model sonnet] [--grader opus]
"""
import argparse, json, random, re, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from harness import HERE, call

ARMS = ["A", "B", "C2", "C1"]
ONLY = None  # restrict to these case ids (used for the C1F probe)
SUFFIX = ""


def grade_case(case, model, rep, grader):
    out = HERE / "results" / "grades" / "single" / f"{model}_r{rep}{SUFFIX}" / f"{case['id']}.json"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    plans = {}
    for arm in ARMS:
        f = HERE / "results" / "single" / model / f"r{rep}" / arm / f"{case['id']}.json"
        if f.exists():
            plans[arm] = json.loads(f.read_text(encoding="utf-8"))["result"]
    order = list(plans)
    random.Random(f"{case['id']}-{rep}").shuffle(order)
    labels = {f"P{i+1}": arm for i, arm in enumerate(order)}
    key = f"Case kind: {case['kind'].upper()}\n\nOwner's rule (answer key): {case['rule']}\n"
    if case.get("quote"):
        key += f"Owner's own words: \"{case['quote']}\"\n"
    prompt = key + f"\n## Change request given to the agents\n\n{case['request']}\n\n## Plans\n\n"
    prompt += "\n\n".join(f"### {lab}\n\n{plans[arm]}" for lab, arm in labels.items())
    prompt += "\n\nGrade every plan. Answer with only the JSON object."
    sysf = HERE / "prompts" / "grader-single.md"
    wd = Path(tempfile.mkdtemp(prefix="grader-"))
    for attempt in range(3):
        d = call(prompt, model=grader, cwd=wd, tools=[], system_file=sysf, budget=2.0, tag=f"grade/{case['id']}")
        m = re.search(r"\{.*\}", d["result"], re.S)
        try:
            g = json.loads(m.group(0))
            assert set(g) == set(labels)
            break
        except Exception:
            g = None
    if g is None:
        raise RuntimeError(f"unparseable grade for {case['id']}: {d['result'][:200]}")
    out.write_text(json.dumps({"labels": labels, "grades": g}, ensure_ascii=False), encoding="utf-8")
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rep", type=int, default=1)
    ap.add_argument("--model", default="sonnet")
    ap.add_argument("--grader", default="opus")
    ap.add_argument("--arms", nargs="+")
    ap.add_argument("--only", nargs="+")
    a = ap.parse_args()
    global ARMS, ONLY, SUFFIX
    if a.arms:
        ARMS, ONLY, SUFFIX = a.arms, a.only, "_" + "_".join(a.arms)
    cases = json.loads((HERE / "cases" / "cases.json").read_text(encoding="utf-8"))
    if ONLY:
        cases = [c for c in cases if c["id"] in ONLY]
    with ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda c: grade_case(c, a.model, a.rep, a.grader), cases))
    print(res.count("ok"), "graded,", res.count("skip"), "skipped")


if __name__ == "__main__":
    main()
