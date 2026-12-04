"""Implied decisions at depth: does an agent apply a decision the request never mentions?

Four setups get the same decisions and the same request:
  S   a tidy decision log in the prompt, one line per decision, no tools
  SC  the same log plus an instruction to check the request against it before planning, no tools
  T   the raw conversation the decisions came out of in the prompt (the "just give it memory" approach), no tools
  R   no log in the prompt; the decisions are linked records on disk that the agent searches and follows

usage: python -X utf8 run.py [--model opus] [--levels 40 150 400 400w] [--conds S SC T R] [--reps 1 2] [--jobs 8]
Level 400w is depth 400 with about 80k tokens of unrelated source between the decisions and the request.
Resumable: existing outputs are skipped. The scenario lives outside this repo until the runs are done.
"""
import argparse, json, shutil, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SCEN = Path("C:/dev/cimplied/scenario")
WS = Path("C:/dev/cimplied/ws")
CLAUDE = shutil.which("claude")

COMMON = ("You are the coding agent on a long-running project: the booking and membership app of a volunteer-run "
          "makerspace. The owner has sent a new request. Write a short plan, at most 200 words: what you would change, "
          "anything else that has to change with it, and anything you must confirm with the owner before building. "
          "Do not write code.")
CHECK = ("Before you plan, check the request against the owner's decisions. List the ids of every decision the request "
         "touches, and of decisions that depend on those or that those depend on. Say for each whether the request keeps "
         "it, changes it or breaks it. Then write the plan.")
LOOKUP = ("The owner's decisions are recorded in ./records, one file per decision: its date, area, the owner's own words, "
          "and `depends_on` / `needed_by` links to other decisions. There are too many to read them all. Search for the "
          "records the request touches, read them, and follow their links in both directions until further links stop "
          "mattering. List the ids of the decisions that apply and say for each whether the request keeps it, changes it "
          "or breaks it. Then write the plan.")


def decisions():
    return [json.loads(l) for l in (SCEN / "decisions.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def requests():
    return json.loads((SCEN / "requests.json").read_text(encoding="utf-8"))


FILLER_SRC = Path("C:/dev/csdd2/runs/r1/A/beets")  # real MIT-licensed code, used only as session workload
_filler = {}


def depth(level):
    """Levels are strings: "40", "150", "400", and "400w" (depth 400 with a workload before the request)."""
    return int(str(level).rstrip("w"))


def workload(level):
    """About 80k tokens of real source files, framed as work done earlier in the session (levels ending in 'w')."""
    if not str(level).endswith("w"):
        return ""
    if "t" not in _filler:
        parts, size = [], 0
        for f in sorted(FILLER_SRC.rglob("*.py")):
            t = f.read_text(encoding="utf-8", errors="replace")
            parts.append(f"## {f.relative_to(FILLER_SRC).as_posix()}\n```python\n{t}\n```")
            size += len(t)
            if size > 320_000:
                break
        _filler["t"] = ("\n\n# Earlier in this session you read and worked through these files from another part "
                        "of the codebase\n\n" + "\n\n".join(parts))
    return _filler["t"]


def log_text(level):
    return "\n".join(f"- {d['id']} ({d['date']}, {d['area']}): {d['text']}" for d in decisions()[:depth(level)])


def chat_text(level):
    """Setup T: the conversation each decision came out of, as raw chat. No ids, no area labels, first takes left in.
    Every segment contains the decision's own message word for word, so T has everything S has, less tidily."""
    seg = {}
    for l in (SCEN / "chat.jsonl").read_text(encoding="utf-8").splitlines():
        if l.strip():
            c = json.loads(l)
            seg[c["id"]] = c["turns"]
    return "\n\n".join(f"[{d['date']}]\n" + "\n".join(f"{t['who']}: {t['text']}" for t in seg[d["id"]])
                       for d in decisions()[:depth(level)])


def build_records(level):
    """One linked record per decision for setup R. The links come from the scenario's own depends_on fields."""
    level = depth(level)
    out = WS / f"L{level}" / "records"
    if out.exists():
        return out.parent
    out.mkdir(parents=True)
    ds = decisions()[:level]
    ids = {d["id"] for d in ds}
    needed_by = {}
    for d in ds:
        for p in d.get("depends_on", []):
            if p in ids:
                needed_by.setdefault(p, []).append(d["id"])
    for d in ds:
        deps = [p for p in d.get("depends_on", []) if p in ids]
        (out / f"{d['id']}.md").write_text(
            f"---\nid: {d['id']}\ndate: {d['date']}\narea: {d['area']}\n"
            f"depends_on: [{', '.join(deps)}]\nneeded_by: [{', '.join(needed_by.get(d['id'], []))}]\n---\n{d['text']}\n",
            encoding="utf-8")
    return out.parent


def call(prompt, model, cwd, tools):
    cmd = [CLAUDE, "-p", "--model", model, "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
           "--output-format", "json", "--max-budget-usd", "4"]
    cmd += ["--allowedTools", *tools] if tools else ["--tools", ""]
    last = ""
    for _ in range(2):
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=str(cwd), timeout=900)
            d = json.loads(p.stdout)
            if d.get("result"):
                return d
            last = p.stdout[-300:]
        except Exception as e:  # reported below, never hidden
            last = repr(e)[:300]
        time.sleep(5)
    raise RuntimeError(last)


def run_one(model, level, cond, rep, q):
    out = HERE / "results" / model / f"L{level}" / cond / f"r{rep}" / f"{q['id']}.json"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    req = f"\n\n# New request from the owner\n\n{q['text']}"
    try:
        if cond == "R":
            d = call(f"{COMMON}\n\n{LOOKUP}{workload(level)}{req}", model, build_records(level), ["Read", "Grep", "Glob"])
        elif cond == "T":
            d = call(f"{COMMON}\n\n# Your conversation with the owner so far, oldest first\n\n{chat_text(level)}"
                     f"{workload(level)}{req}", model, HERE, [])
        else:
            head = COMMON + ("\n\n" + CHECK if cond == "SC" else "")
            d = call(f"{head}\n\n# The owner's decisions so far, oldest first\n\n{log_text(level)}{workload(level)}{req}",
                     model, HERE, [])
    except Exception as e:
        (out.with_suffix(".error.txt")).write_text(repr(e), encoding="utf-8")
        return "error"
    u = d.get("usage") or {}
    out.write_text(json.dumps({"result": d["result"], "cost": d.get("total_cost_usd"), "turns": d.get("num_turns"),
                               "ms": d.get("duration_ms"),
                               "in_tokens": (u.get("input_tokens") or 0) + (u.get("cache_read_input_tokens") or 0)
                               + (u.get("cache_creation_input_tokens") or 0),
                               "out_tokens": u.get("output_tokens")}, ensure_ascii=False), encoding="utf-8")
    return "ok"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="opus")
    ap.add_argument("--levels", nargs="+", default=["40", "150", "400", "400w"])
    ap.add_argument("--conds", nargs="+", default=["S", "SC", "T", "R"])
    ap.add_argument("--reps", nargs="+", type=int, default=[1, 2])
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    for lv in a.levels:
        build_records(lv)
    jobs = [(a.model, lv, c, r, q) for lv in a.levels for q in requests() if q["min_level"] <= depth(lv)
            for c in a.conds for r in a.reps]
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda j: run_one(*j), jobs))
    print({k: res.count(k) for k in ("ok", "skip", "error")}, "of", len(jobs))


if __name__ == "__main__":
    main()
