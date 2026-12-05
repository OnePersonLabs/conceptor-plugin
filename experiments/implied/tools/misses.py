"""List every plan the grader marked wrong, by case, with the grader's one-line reason.

usage: python -X utf8 misses.py [--model opus]
"""
import argparse, json
from collections import defaultdict

from grade import BATCHES, grade_dir
from run import cases, HERE


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="opus")
    a = ap.parse_args()
    qs = {q["id"]: q for q in cases()}
    wrong = defaultdict(list)
    for f in sorted(x for b in BATCHES for x in grade_dir(a.model, b).glob("*_r*_*.json")):
        level, _, qid = f.stem.split("_")
        d = json.loads(f.read_text(encoding="utf-8"))
        for p, c in d["labels"].items():
            if not d["grades"][p]["right"]:
                wrong[qid].append((level, c, d["grades"][p]["why"]))
    lines = []
    for qid in sorted(wrong, key=lambda i: (qs[i]["kind"], i)):
        q = qs[qid]
        lines += ["", f"### {qid} ({q['kind']}): wrong in {len(wrong[qid])} plans", "", q["text"], ""]
        lines += [f"- {c}, {level}: {why}" for level, c, why in wrong[qid]]
    text = "\n".join(lines).strip()
    (HERE / "results" / f"misses_{a.model}.md").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
