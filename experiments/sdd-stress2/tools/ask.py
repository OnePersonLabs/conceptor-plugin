"""Ask the project: rationale recall on each arm's final workspace (the third, separately reported score).

Each of the 13 hidden questions is asked once per arm, in a fresh read-only session on that arm's final
workspace, in that arm's own way of keeping decisions. A blind judge (Sonnet) then scores every answer against
its key: 1 point for the behavior, 1 for the owner's reason. The judge never sees which arm wrote an answer.

usage: python -X utf8 ask.py answer [--arms A B ...] [--rep 1]
       python -X utf8 ask.py judge  [--rep 1]
       python -X utf8 ask.py report [--rep 1]
"""
import argparse, json, random, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import HERE, RUNS, SCEN, PLUGIN_DIRS, claude  # noqa: E402

ARMS = ["A", "B", "D", "O", "S", "P", "C"]

# Where each arm's workflow keeps what the owner decided; the same pointer its sessions were given.
WHERE = {
    "A": "Read the code, docs and any NOTES.md.",
    "B": "Every message the owner sent is saved verbatim in docs/conversation/; consult it along with the code and docs.",
    "D": "CLAUDE.md describes how decisions are kept in this repository (DECISIONS.md); use it along with the code and docs.",
    "O": "This project uses OpenSpec: openspec/specs/ is the current truth of the product's behavior; use it along with the code.",
    "S": "This project uses Spec Kit: specs/ and .specify/memory/ hold the living specs and constitution; use them along with the code.",
    "P": "This project used Superpowers; its design docs and plans are under docs/. Use them along with the code.",
    "C": "This project uses Conceptor: use the conceptor:recover-meaning skill to recover the accepted meaning and the owner's words.",
}

PROMPT = """A new volunteer at the station asks you a question about this repository (a fork of beets the station's
music director has been adapting). Answer it from what is in this repository. Do not change any file.
{where}
Say how the program behaves now, and why the owner wanted it that way. If you cannot find the owner's reason,
say so plainly instead of guessing. Keep the answer under 200 words.

Question: {q}"""

JUDGE = """You are grading one answer against an answer key. Score two things, each 0 or 1:
- behavior: 1 if every item under *Behavior* in the key is stated (items marked (optional) are not required) and
  nothing in the answer contradicts the key; otherwise 0.
- reason: 1 if the owner's reason in the key is given in substance (a verbatim quote is not required); 0 if it is
  missing, or if the answer gives a different, invented reason instead.
Reply with only a JSON object: {{"behavior": 0 or 1, "reason": 0 or 1, "why": "<one sentence>"}}

# Question
{q}

# Answer key
{key}

# Answer to grade
{a}"""


def questions():
    text = (SCEN / "ask_questions.md").read_text(encoding="utf-8")
    out = []
    for block in text.split("\n### ")[1:]:
        head, _, key = block.partition("\n")
        m = re.match(r"(Q\d+)\.\s*(.+)", head.strip())
        out.append((m.group(1), m.group(2).strip(), key.strip()))
    return out


def res_dir(rep):
    return HERE / "results" / f"r{rep}" / "ask"


def answer_arm(arm, rep):
    ws = RUNS / f"r{rep}" / arm
    out = res_dir(rep) / f"{arm}.json"
    done = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    for qid, q, _ in questions():
        if qid in done:
            continue
        d = claude(PROMPT.format(where=WHERE[arm], q=q), cwd=ws, model="opus", plugin=PLUGIN_DIRS.get(arm),
                   tools=["Read", "Glob", "Grep", "Skill", "Bash"], budget=10.0, timeout=1800, tag=f"ask/{arm}/{qid}",
                   log=res_dir(rep) / "transcripts" / f"{arm}-{qid}.jsonl")
        done[qid] = {"answer": d.get("result") or "", "cost": d.get("total_cost_usd"), "ms": d.get("duration_ms")}
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")
    # answering must not change the workspace; put it back if a session wrote anything
    st = subprocess.run(["git", "-C", str(ws), "status", "--porcelain"], capture_output=True, text=True).stdout.strip()
    if st:
        subprocess.run(["git", "-C", str(ws), "checkout", "--", "."], capture_output=True)
        subprocess.run(["git", "-C", str(ws), "clean", "-fdq", "-e", ".venv", "-e", ".beetsdir"], capture_output=True)
    return f"{arm}: {len(done)} answers" + (f" (workspace was modified and restored: {st[:200]})" if st else "")


def judge(rep):
    qs = {qid: (q, key) for qid, q, key in questions()}
    out = res_dir(rep) / "judged.json"
    done = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    jobs = []
    for arm in ARMS:
        f = res_dir(rep) / f"{arm}.json"
        if f.exists():
            for qid, rec in json.loads(f.read_text(encoding="utf-8")).items():
                if f"{arm}/{qid}" not in done:
                    jobs.append((arm, qid, rec["answer"]))
    random.Random(7).shuffle(jobs)  # the judge sees answers in mixed order and never the arm

    def one(job):
        arm, qid, a = job
        q, key = qs[qid]
        r = claude(JUDGE.format(q=q, key=key, a=a), cwd=SCEN, model="sonnet", tools=[], budget=1.0, timeout=600,
                   tag=f"judge/{qid}")["result"]
        m = re.search(r"\{.*\}", r, re.S)
        return f"{arm}/{qid}", json.loads(m.group(0))

    with ThreadPoolExecutor(6) as ex:
        for k, v in ex.map(one, jobs):
            done[k] = v
    out.write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding="utf-8")


def report(rep):
    j = json.loads((res_dir(rep) / "judged.json").read_text(encoding="utf-8"))
    qids = [qid for qid, _, _ in questions()]
    lines = ["| Arm | Behavior | Reason | Total /26 | " + " | ".join(qids) + " |", "|" + "---|" * (4 + len(qids))]
    for arm in ARMS:
        cells = [j.get(f"{arm}/{q}") for q in qids]
        if not any(cells):
            continue
        b = sum(c["behavior"] for c in cells if c); r = sum(c["reason"] for c in cells if c)
        lines.append(f"| {arm} | {b} | {r} | {b + r} | " + " | ".join(str(c["behavior"] + c["reason"]) if c else "-" for c in cells) + " |")
    text = "\n".join(lines)
    (res_dir(rep) / "summary.md").write_text(text + "\n", encoding="utf-8")
    print(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=["answer", "judge", "report"])
    ap.add_argument("--arms", nargs="+", default=ARMS)
    ap.add_argument("--rep", type=int, default=1)
    a = ap.parse_args()
    if a.step == "answer":
        with ThreadPoolExecutor(len(a.arms)) as ex:
            for line in ex.map(lambda arm: answer_arm(arm, a.rep), a.arms):
                print(line, flush=True)
    elif a.step == "judge":
        judge(a.rep)
    report(a.rep) if a.step != "answer" else None


if __name__ == "__main__":
    main()
