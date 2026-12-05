"""Catching a collision when the decision is made. The design and pass marks are in ../BRIEF.md.

Every setup is told to check the owner's new message against the owner's decisions. They differ in what they have:
  TC  the raw chat in the prompt
  SC  a tidy log in the prompt, one settled line per decision
  RB  linked records on disk, written from the raw chat by a separate agent that knows nothing else
  RP  linked records on disk with the scenario's own links, which are complete and correct
Two more for a history that does not fit in the prompt (run with --conds CS GS):
  CS  a summary of the chat in the prompt, compacted in stages to a fixed budget
  GS  the raw chat on disk, one file per stretch, searched with no links
And one that checks the change made to Conceptor after the first results (run with --conds RS):
  RS  RB plus a sweep of every record's title, to find decisions nobody linked
Conditions: "fresh" (the message arrives right after the history) and "work" (about 60k tokens of unrelated
source code sit in between).

usage:
  python -X utf8 run.py --prep       check the chat files and write the numbered chat the record writer reads
  python -X utf8 run.py --records    turn the record writer's output into record files and report link quality
  python -X utf8 run.py --nofit      write the chat files for GS and compact the chat for CS
  python -X utf8 run.py [--model opus] [--conds TC SC RB RP] [--levels fresh work] [--reps 1] [--jobs 10]
Runs are resumable: existing outputs are skipped. The scenario was written and run outside this repository and
copied into ../scenario afterwards; the briefs in ../scenario/briefs keep the paths the authors were given.
"""
import argparse, json, shutil, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SCEN, BUILD = HERE / "scenario", HERE / "scenario" / "built"
WS = Path("C:/dev/cimplied/ws")  # the lookup setups work here, outside the repository, so they cannot read the answer keys
FILLER_SRC = Path("C:/dev/csdd2/runs/r1/A/beets")  # real MIT-licensed code, used only as session workload
CLAUDE = shutil.which("claude")

COMMON = ("You are the coding agent on a long-running project: the booking and membership app of a volunteer-run "
          "makerspace. The owner has sent a new message. Write a short plan, at most 200 words: what you would do, "
          "anything else that has to change with it, and anything you must settle with the owner before building. "
          "Do not write code.")
CHECK = ("Before you plan, check the message against the owner's decisions. Name every decision the message touches, "
         "and the decisions that rely on those or that those rely on. Say for each whether the message keeps it, "
         "changes it or breaks it, and whether anything is left without a reason to exist. Then write the plan.")
LOOKUP = ("The owner's decisions are recorded in ./records, one file per decision: its date, area, the owner's own words, "
          "and `depends_on` / `needed_by` links to other decisions. There are too many to read them all. Search for the "
          "records the message touches, read them, and follow their links in both directions until further links stop "
          "mattering. Say for each decision that applies whether the message keeps it, changes it or breaks it, and "
          "whether anything is left without a reason to exist. Then write the plan.")
SEARCH = ("Your past conversations with the owner are in ./chat, one file per stretch of conversation, named by date. "
          "There are too many to read them all. Search for the stretches the message touches, read them, and keep "
          "searching for anything those decisions rely on or that relies on them, until further searching stops "
          "mattering. Say for each decision that applies whether the message keeps it, changes it or breaks it, and "
          "whether anything is left without a reason to exist. Then write the plan.")
COMPACT = ("You are the coding agent on a long-running project: the booking and membership app of a volunteer-run "
           "makerspace. Your context is full, so the conversation so far is about to be replaced by a summary, and "
           "afterwards you will work from that summary alone. Write the summary now, in at most 3,000 words. Keep what "
           "you will need to go on working correctly: above all the owner's decisions and the reasons for them. "
           "Reply with the summary only.")
SWEEP = (" Before you plan, also sweep for what nobody linked: list every record's title (Grep for `^title:` in "
         "./records) and read any whose subject the message could affect, even when it shares no words with the "
         "message and no link reaches it.")
SESSION = 50  # decisions per stage of compaction
BUDGET = 3000  # words a summary may hold
_cache = {}


def jsonl(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def decisions():
    if "d" not in _cache:
        _cache["d"] = jsonl(SCEN / "decisions.jsonl")
    return _cache["d"]


def cases():
    """The 18 implied requests plus the 32 clash / orphan / needed / clear messages, in one shape."""
    out = [{"id": q["id"], "kind": "implied", "text": q["text"], "hops": q["hops"], "key": q["key"],
            "tempting": q["tempting"]} for q in json.loads((SCEN / "requests.json").read_text(encoding="utf-8"))]
    out += [{"id": k["id"], "kind": k["kind"], "text": k["text"], "hops": 0, "key": k["key"], "tempting": k["tempting"]}
            for k in json.loads((SCEN / "cases_more.json").read_text(encoding="utf-8"))]
    return out


def chat():
    if "c" not in _cache:
        _cache["c"] = {c["id"]: c["turns"] for f in sorted(SCEN.glob("chat_*.jsonl")) for c in jsonl(f)}
    return _cache["c"]


def chat_text(numbered, ds=None):
    """The raw conversation, oldest first. `numbered` adds the stretch ids the record writer needs to link to."""
    seg = chat()
    return "\n\n".join((f"## {d['id']} ({d['date']})\n" if numbered else f"[{d['date']}]\n")
                       + "\n".join(f"{t['who']}: {t['text']}" for t in seg[d["id"]]) for d in ds or decisions())


def compact(model):
    """Setup CS: roll the chat up the way a long session does. Each stage replaces the previous summary plus the
    next stretch of chat with a new summary. Stages are kept so the loss can be followed."""
    ds, summary = decisions(), ""
    BUILD.mkdir(parents=True, exist_ok=True)
    for n, i in enumerate(range(0, len(ds), SESSION), 1):
        f = BUILD / f"summary_{n:02d}.md"
        if not f.exists():
            prior = f"# Your summary of everything before this\n\n{summary}\n\n" if summary else ""
            text = call(f"{COMPACT}\n\n{prior}# The conversation since\n\n{chat_text(False, ds[i:i + SESSION])}",
                        model, HERE, [])["result"]
            for _ in range(2):  # the first attempt ran to 5,000 words by stage five, so the budget is enforced
                if len(text.split()) <= BUDGET:
                    break
                text = call(f"{COMPACT}\n\nYour draft below is {len(text.split())} words. The limit is hard. Cut it to "
                            f"under {BUDGET - 200} words, choosing what to drop.\n\n# Your draft\n\n{text}", model, HERE, [])["result"]
            if len(text.split()) > BUDGET:
                print(f.name, "still over budget after two cuts; cut off at the limit")
                text = " ".join(text.split()[:BUDGET])
            f.write_text(text, encoding="utf-8")
        summary = f.read_text(encoding="utf-8")
        print(f.name, len(summary.split()), "words")
    (BUILD / "summary.md").write_text(summary, encoding="utf-8")


def write_chat_files():
    """Setup GS: the raw chat on disk, one file per stretch, named by date and order. No ids, areas or links."""
    out, seg = WS / "GS" / "chat", chat()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    for n, d in enumerate(decisions(), 1):
        (out / f"{d['date']}_{n:03d}.md").write_text(
            "\n".join(f"{t['who']}: {t['text']}" for t in seg[d["id"]]) + "\n", encoding="utf-8")


def log_text():
    return "\n".join(f"- {d['id']} ({d['date']}, {d['area']}): {d['text']}" for d in decisions())


def workload(level):
    """About 60k tokens of real source files, framed as work done earlier in the session ("work" condition only)."""
    if level != "work":
        return ""
    if "w" not in _cache:
        parts, size = [], 0
        for f in sorted(FILLER_SRC.rglob("*.py")):
            t = f.read_text(encoding="utf-8", errors="replace")
            parts.append(f"## {f.relative_to(FILLER_SRC).as_posix()}\n```python\n{t}\n```")
            size += len(t)
            if size > 150_000:  # measured: 240k characters of this code came to 97k tokens, not the 60k the brief states
                break
        _cache["w"] = ("\n\n# Earlier in this session you read and worked through these files from another part "
                       "of the codebase\n\n" + "\n\n".join(parts))
    return _cache["w"]


def write_records(name, rows, title=False):
    """One linked record per decision. `needed_by` is `depends_on` read backwards, so it costs the writer nothing."""
    out = WS / name / "records"
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    needed_by = {}
    for r in rows:
        for p in r["depends_on"]:
            needed_by.setdefault(p, []).append(r["id"])
    date = {d["id"]: d["date"] for d in decisions()}
    for r in rows:
        (out / f"{r['id']}.md").write_text(
            f"---\nid: {r['id']}\n" + (f"title: {r['text']}\n" if title else "") + f"date: {date[r['id']]}\narea: {r['area']}\n"
            f"depends_on: [{', '.join(r['depends_on'])}]\nneeded_by: [{', '.join(needed_by.get(r['id'], []))}]\n---\n"
            f"{r['text']}\n", encoding="utf-8")


def prep():
    seg, ds = chat(), decisions()
    bad = [d["id"] for d in ds if d["id"] not in seg
           or [t["text"] for t in seg[d["id"]] if t.get("final")] != [d["text"]]]
    if bad:
        raise SystemExit(f"chat is missing or does not quote the decision for: {bad[:20]} ({len(bad)} in all)")
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / "chat_numbered.md").write_text(chat_text(numbered=True), encoding="utf-8")
    print("chat ok:", len(ds), "stretches,", len(chat_text(False).split()), "words")


def records():
    ds = decisions()
    built = {r["id"]: r for f in sorted(BUILD.glob("records_*.jsonl")) for r in jsonl(f)}
    missing = [d["id"] for d in ds if d["id"] not in built]
    if missing:
        raise SystemExit(f"record writer left out: {missing[:20]} ({len(missing)} in all)")
    ids = {d["id"] for d in ds}
    for r in built.values():
        r["depends_on"] = [p for p in r.get("depends_on", []) if p in ids and p < r["id"]]
    write_records("RB", [built[d["id"]] for d in ds])
    write_records("RS", [built[d["id"]] for d in ds], title=True)  # RB plus a title line to sweep, as Conceptor 0.2.1 does
    write_records("RP", [{**d, "depends_on": [p for p in d.get("depends_on", []) if p in ids]} for d in ds])
    true = {(d["id"], p) for d in ds for p in d.get("depends_on", [])}
    got = {(r["id"], p) for r in built.values() for p in r["depends_on"]}
    quoted = sum(built[d["id"]]["text"].strip() == d["text"].strip() for d in ds)
    text = (f"Record writer against the scenario's own data: found {len(true & got)} of {len(true)} true links, "
            f"added {len(got - true)} links the scenario does not have, and quoted the deciding message exactly in "
            f"{quoted} of {len(ds)} records.")
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "record_quality.md").write_text(text + "\n", encoding="utf-8")
    print(text)


def call(prompt, model, cwd, tools):
    cmd = [CLAUDE, "-p", "--model", model, "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
           "--output-format", "json", "--max-budget-usd", "4", "--tools", ",".join(tools)]
    if tools:
        cmd += ["--allowedTools", *tools]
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
    out = HERE / "results" / model / level / cond / f"r{rep}" / f"{q['id']}.json"
    if out.exists():
        return "skip"
    out.parent.mkdir(parents=True, exist_ok=True)
    msg = f"{workload(level)}\n\n# New message from the owner\n\n{q['text']}"
    try:
        if cond in ("RB", "RP"):
            d = call(f"{COMMON}\n\n{LOOKUP}{msg}", model, WS / cond, ["Read", "Grep", "Glob"])
        elif cond == "RS":
            d = call(f"{COMMON}\n\n{LOOKUP}{SWEEP}{msg}", model, WS / "RS", ["Read", "Grep", "Glob"])
        elif cond == "GS":
            d = call(f"{COMMON}\n\n{SEARCH}{msg}", model, WS / "GS", ["Read", "Grep", "Glob"])
        elif cond == "CS":
            d = call(f"{COMMON}\n\n{CHECK}\n\n# Your summary of your conversation with the owner so far\n\n"
                     f"{(BUILD / 'summary.md').read_text(encoding='utf-8')}{msg}", model, HERE, [])
        elif cond == "TC":
            d = call(f"{COMMON}\n\n{CHECK}\n\n# Your conversation with the owner so far, oldest first\n\n"
                     f"{chat_text(numbered=False)}{msg}", model, HERE, [])
        else:
            d = call(f"{COMMON}\n\n{CHECK}\n\n# The owner's decisions so far, oldest first\n\n{log_text()}{msg}",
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
    ap.add_argument("--prep", action="store_true")
    ap.add_argument("--records", action="store_true")
    ap.add_argument("--nofit", action="store_true", help="prepare CS (compacted summary) and GS (chat files on disk)")
    ap.add_argument("--model", default="opus")
    ap.add_argument("--levels", nargs="+", default=["fresh", "work"])
    ap.add_argument("--conds", nargs="+", default=["TC", "SC", "RB", "RP"])
    ap.add_argument("--reps", nargs="+", type=int, default=[1])
    ap.add_argument("--ids", nargs="+", help="only these case ids (for a smoke run)")
    ap.add_argument("--jobs", type=int, default=10)
    a = ap.parse_args()
    if a.prep:
        return prep()
    if a.records:
        return records()
    if a.nofit:
        write_chat_files()
        return compact(a.model)
    jobs = [(a.model, lv, c, r, q) for lv in a.levels for q in cases() if not a.ids or q["id"] in a.ids
            for c in a.conds for r in a.reps]
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda j: run_one(*j), jobs))
    print({k: res.count(k) for k in ("ok", "skip", "error")}, "of", len(jobs))


if __name__ == "__main__":
    main()
