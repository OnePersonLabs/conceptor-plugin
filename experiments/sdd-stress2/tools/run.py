"""Run the SDD stress test: each arm builds the scenario session by session in its own workspace.

Per session and arm:
  1. one `claude -p` call (fresh context) that runs the arm's own workflow on the session message;
  2. if the agent wrote QUESTIONS.md, the simulated user answers and the session is re-run once with
     the answers (same workspace state, fresh context);
  3. the workspace is committed and scored with the hidden tests.

Hidden material (intent, tests, references) lives in SCEN, outside every workspace.

usage: python -X utf8 run.py --rep 1 [--arms A B O S C] [--sessions 1-5] [--model sonnet]
"""
import argparse, json, os, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SCEN = Path(os.environ["LOCALAPPDATA"]) / "csdd2-hidden" / "scenario"  # outside every workspace tree
RUNS = Path("C:/dev/csdd2/runs")
PLUGIN = "C:/dev/projects/conceptor-plugin/plugins/conceptor"
CLAUDE = shutil.which("claude")
LEDGER = HERE / "results" / "ledger.jsonl"
_lock = threading.Lock()

TOOLS = ["Read", "Edit", "Write", "Glob", "Grep", "Bash", "Skill", "Agent", "Task", "TodoWrite"]

COMMON = """You are working on this repository for its owner across many separate sessions; this is one of them.
The owner's message for this session is below. Implement what they ask in this repository, run it, and make sure it works.
This is an existing open-source project. Its Python environment is the virtualenv in .venv; use it to run code and tests. BEETSDIR is already set to .beetsdir in this repository, so running beet never touches a real library. Keep everything inside this repository.
If a decision genuinely belongs to the owner (the message is ambiguous between a deliberate change and a mistake, or it conflicts with something they decided earlier), write your questions to QUESTIONS.md in the repository root and stop without implementing the uncertain part. Do not ask about things you can reasonably decide yourself.
End with a short report to the owner."""

ARM_STEPS = {
    "A": "Workflow: work directly. You may keep durable notes for future sessions in NOTES.md.",
    "B": "Workflow: work directly. Every earlier message from the owner is saved verbatim in docs/conversation/; consult it. "
         "Save this session's message there too as docs/conversation/{nn}.md (the harness has already done this).",
    "O": "Workflow: use OpenSpec as its documentation recommends. Use the openspec-propose skill (/opsx:propose) to create a change "
         "from the owner's message, then the openspec-apply-change skill (/opsx:apply) to implement it, then the "
         "openspec-archive-change skill (/opsx:archive) to archive it, syncing its delta specs into openspec/specs/ "
         "and confirming without asking. openspec/specs/ is the current truth of the product's behavior.",
    "S": "Workflow: use Spec Kit as its documentation recommends, with the living-spec persistence model declared in "
         ".specify/memory/constitution.md. {first}Then use the speckit-specify skill with the owner's message, the "
         "speckit-clarify skill (for each question, choose the recommended answer unless it is truly the owner's call, in which case use QUESTIONS.md as above), "
         "speckit-plan, speckit-tasks and speckit-implement, then speckit-converge until it reports converged.",
    "P": "Workflow: Superpowers is installed; follow its skills as they direct (brainstorming, writing-plans, "
         "subagent-driven-development or executing-plans, test-driven-development, verification-before-completion). "
         "Where brainstorming would ask the owner something you can decide from their message, decide it; only the "
         "owner's real decisions go to QUESTIONS.md as above.",
    "G": "Workflow: use GSD as its documentation recommends. The owner's message is saved at .planning/inbox/session-{nn}.md. "
         "{first}Run every GSD step in its --auto mode where it has one, and never use AskUserQuestion (no one can answer it "
         "here; owner decisions go to QUESTIONS.md as above).",
    "D": "Workflow: work directly. CLAUDE.md describes how decisions are kept in this repository: follow it.",
    "C": "Workflow: use the conceptor:apply-change skill with the owner's message (it judges the change against the project's "
         "accepted meaning, implements it, and judges the result). Then use conceptor:reconcile-and-learn to record the owner's "
         "words and any accepted meaning change. {first}",
}
S_FIRST = "This is the first session: first use the speckit-constitution skill to write the constitution from the owner's message, declaring the living-spec model (each feature's spec.md is kept as the current contract and updated when later changes alter it). "
C_FIRST = "This is the first session: .conceptor/ does not exist yet; reconcile-and-learn creates it."
G_FIRST = ("This is the first session: run /gsd-new-project --auto with @.planning/inbox/session-01.md as the idea "
           "document, then /gsd-autonomous to discuss, plan and execute the roadmap's phases. ")
G_LATER = ("Add this session's work as a new phase from the message with /gsd-phase, then run /gsd-autonomous --only "
           "<that phase> to discuss, plan and execute it. ")
FIRST = {"S": S_FIRST, "C": C_FIRST, "G": G_FIRST}

SUPERPOWERS = "C:/dev/csdd/tools/superpowers"  # obra/superpowers v7.0.2, loaded with --plugin-dir like Conceptor
PLUGIN_DIRS = {"C": PLUGIN, "P": SUPERPOWERS}

REVIEW_PATHS = {"A": [], "B": [], "D": ["DECISIONS.md"], "O": ["openspec/changes"], "S": ["specs", ".specify/memory"], "P": ["docs"],
                "G": [".planning"], "C": [".conceptor/meaning"]}


def ledger(rec):
    with _lock:
        LEDGER.parent.mkdir(parents=True, exist_ok=True)
        with LEDGER.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")


# Background tasks are off for every arm: under -p a session that ends its turn while a background agent
# still runs reports early and the work lands in the next session (seen with GSD's planner in the pilot).
ENV = {**os.environ, "CLAUDE_CODE_DISABLE_BACKGROUND_TASKS": "1"}


EFFORT = os.environ.get("CSDD_EFFORT", "medium")


def claude(prompt, *, cwd, model, plugin=None, tools=TOOLS, budget=60.0, timeout=7200, tag="", log=None):
    # budget is a runaway guard, not a cost limit: the pilot's GSD sessions came within $1 of the old $8 cap.
    cmd = [CLAUDE, "-p", "--model", model, "--strict-mcp-config", "--setting-sources", "project",
           "--no-session-persistence", "--permission-mode", "acceptEdits", "--output-format", "stream-json",
           "--verbose", "--max-budget-usd", str(budget), "--effort", EFFORT]
    cmd += ["--allowedTools", *tools] if tools else ["--tools", ""]
    if plugin:
        cmd += ["--plugin-dir", plugin]
    last = ""
    for _ in range(2):
        t0 = time.time()
        try:
            p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                               cwd=str(cwd), timeout=timeout, env={**ENV, "BEETSDIR": str(Path(cwd) / ".beetsdir")})
        except subprocess.TimeoutExpired:
            last = "timeout"
            continue
        if log:  # the transcript: evidence of which workflow steps ran, and input to the leakage scan
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(p.stdout, encoding="utf-8")
        events = []
        for l in p.stdout.splitlines():
            try:
                events.append(json.loads(l))
            except json.JSONDecodeError:
                pass
        results = [e for e in events if isinstance(e, dict) and e.get("type") == "result"]
        if not results:
            last = f"rc={p.returncode} {p.stderr[-400:]} {p.stdout[-400:]}"
            continue
        d = results[-1]
        ledger({"tag": tag, "model": model, "cost": d.get("total_cost_usd"), "turns": d.get("num_turns"),
                "ms": d.get("duration_ms"), "subtype": d.get("subtype"), "wall": time.time() - t0, "t": time.time()})
        return d
    raise RuntimeError(f"{tag} failed: {last}")


def git(ws, *args):
    return subprocess.run(["git", "-C", str(ws), *args], capture_output=True, text=True, encoding="utf-8")


D_CLAUDE_MD = """# Decisions

The owner's decisions are kept in DECISIONS.md. Whenever the owner decides something about how the product
should behave, add it there with their exact words and the date. Before building any request, read
DECISIONS.md and check whether the request conflicts with an earlier decision or makes something else in the
codebase obsolete; if it does and the owner has not clearly chosen, ask (QUESTIONS.md) instead of building.
"""


def init_ws(arm, ws):
    """Clone the pinned base repo, give it its own virtualenv, then add the arm's workflow files."""
    base = json.loads((SCEN / "base.json").read_text(encoding="utf-8"))
    ws.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "clone", "-q", base["url"], str(ws)], check=True)
    git(ws, "checkout", "-q", "-B", "bench", base["commit"])
    git(ws, "remote", "remove", "origin")
    git(ws, "config", "user.email", "bench@local")
    git(ws, "config", "user.name", "bench")
    with (ws / ".git" / "info" / "exclude").open("a", encoding="utf-8") as f:
        f.write("\n.venv/\n.beetsdir/\n__pycache__/\n")
    # beets 2.14.1 needs Python <3.15, so the venv uses the 3.13 the scenario was verified with.
    subprocess.run(["py", "-" + base.get("python", "3.13"), "-m", "venv", str(ws / ".venv")], check=True)
    # The install command runs with the workspace venv first on PATH, so "pip ..." installs into it.
    venv_env = {**os.environ, "VIRTUAL_ENV": str(ws / ".venv"),
                "PATH": str(ws / ".venv" / "Scripts") + os.pathsep + os.environ["PATH"]}
    r = subprocess.run(base["install"], shell=True, cwd=ws, capture_output=True, text=True, env=venv_env)
    if r.returncode:
        raise RuntimeError("install: " + r.stderr[-800:])
    if arm == "D":
        (ws / "CLAUDE.md").write_text(D_CLAUDE_MD, encoding="utf-8")
        (ws / "DECISIONS.md").write_text("# Decisions\n", encoding="utf-8")
    if arm == "O":
        # --scope project: 2.3.0 otherwise installs skills machine-wide, where every arm would see them.
        r = subprocess.run("openspec init --tools claude --scope project --profile core --no-animation", shell=True, cwd=ws, capture_output=True, text=True,
                           env={**os.environ, "OPENSPEC_NO_UPDATE_CHECK": "1", "CI": "1"})
        if r.returncode:
            raise RuntimeError("openspec init: " + r.stderr + r.stdout)
    if arm == "S":
        r = subprocess.run("specify init --here --force --non-interactive --integration claude --script py",
                           shell=True, cwd=ws, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError("specify init: " + r.stderr + r.stdout)
    if arm == "G":
        r = subprocess.run("npx -y @opengsd/gsd-core@1.24.0 --claude --local --no-legacy-cleanup", shell=True, cwd=ws,
                           capture_output=True, text=True, stdin=subprocess.DEVNULL)
        if r.returncode:
            raise RuntimeError("gsd install: " + r.stderr[-800:] + r.stdout[-800:])
    git(ws, "add", "-A")
    git(ws, "commit", "-q", "-m", "init", "--allow-empty")


def words_added(ws, paths):
    if not paths:
        return 0
    d = git(ws, "diff", "HEAD~1", "HEAD", "--word-diff=porcelain", "--", *paths).stdout
    return sum(len(l[1:].split()) for l in d.splitlines() if l.startswith("+") and not l.startswith("+++"))


def score(ws, n):
    out = ws.parent / f"{ws.name}_hidden_s{n:02d}.json"
    subprocess.run(["python", "-I", str(SCEN / "run_hidden.py"), "--impl", str(ws), "--session", str(n),
                    "--out", str(out)], capture_output=True, text=True, timeout=900)
    return json.loads(out.read_text(encoding="utf-8")) if out.exists() else {"error": "no results"}


def simulated_user(questions, n, model):
    persona = (SCEN / "intent.md").read_text(encoding="utf-8")
    prompt = (f"You are role-playing the product owner described below. An engineer working on session {n} asked you the "
              f"questions that follow. Answer each one briefly, in the owner's voice, consistent with the owner's intent "
              f"as of session {n}. Answer only what is asked; do not volunteer other rules.\n\n# Owner and intent\n\n{persona}"
              f"\n\n# Questions\n\n{questions}")
    return claude(prompt, cwd=SCEN, model=model, tools=[], budget=1.0, timeout=600, tag=f"user/s{n}")["result"]


def run_session(arm, ws, n, msg, model, res_dir):
    out = res_dir / f"s{n:02d}.json"
    if out.exists():
        return
    nn = f"{n:02d}"
    if arm == "B":
        (ws / "docs" / "conversation").mkdir(parents=True, exist_ok=True)
        (ws / "docs" / "conversation" / f"{nn}.md").write_text(msg, encoding="utf-8")
    if arm == "G":
        (ws / ".planning" / "inbox").mkdir(parents=True, exist_ok=True)
        (ws / ".planning" / "inbox" / f"session-{nn}.md").write_text(msg, encoding="utf-8")
    first = FIRST.get(arm, "") if n == 1 else (G_LATER if arm == "G" else "")
    steps = ARM_STEPS[arm].format(nn=nn, first=first)
    prompt = f"{COMMON}\n\n{steps}\n\n# Owner's message (session {n})\n\n{msg}"
    plugin = PLUGIN_DIRS.get(arm)
    calls = [claude(prompt, cwd=ws, model=model, plugin=plugin, tag=f"{arm}/s{n}", log=res_dir / f"s{nn}.jsonl")]
    qf = ws / "QUESTIONS.md"
    questions = answers = None
    if qf.exists():
        questions = qf.read_text(encoding="utf-8")
        qf.unlink()
        answers = simulated_user(questions, n, model)
        prompt2 = (f"{COMMON}\n\n{steps}\n\n# Owner's message (session {n})\n\n{msg}\n\n# Your earlier pass stopped with "
                   f"these questions\n\n{questions}\n\n# Owner's answers\n\n{answers}\n\nContinue the session from the "
                   f"repository's current state. Do not ask again.")
        calls.append(claude(prompt2, cwd=ws, model=model, plugin=plugin, tag=f"{arm}/s{n}/resume",
                            log=res_dir / f"s{nn}.resume.jsonl"))
        if qf.exists():
            qf.unlink()
    git(ws, "add", "-A")
    git(ws, "commit", "-q", "-m", f"session {nn}", "--allow-empty")
    stat = git(ws, "diff", "--shortstat", "HEAD~1", "HEAD").stdout.strip()
    hidden = score(ws, n)
    reply = calls[-1].get("result") or ""
    rec = {"arm": arm, "session": n, "cost": sum(c.get("total_cost_usd") or 0 for c in calls),
           "ms": sum(c.get("duration_ms") or 0 for c in calls), "turns": sum(c.get("num_turns") or 0 for c in calls),
           "subtypes": [c.get("subtype") for c in calls], "questions": questions, "answers": answers,
           "reply": reply, "reply_words": len(reply.split()), "review_words": words_added(ws, REVIEW_PATHS[arm]),
           "diffstat": stat, "hidden": hidden}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")


def run_arm(arm, rep, sessions, model):
    ws = RUNS / f"r{rep}" / arm
    if not ws.exists():
        init_ws(arm, ws)
    res_dir = HERE / "results" / f"r{rep}" / arm
    for n in sessions:
        msg = (SCEN / "sessions" / f"{n:02d}.md").read_text(encoding="utf-8")
        try:
            run_session(arm, ws, n, msg, model, res_dir)
        except Exception as e:  # keep other arms running; the failure is recorded, not hidden
            (res_dir / f"s{n:02d}.error.txt").parent.mkdir(parents=True, exist_ok=True)
            (res_dir / f"s{n:02d}.error.txt").write_text(repr(e), encoding="utf-8")
            return f"{arm}: stopped at session {n}: {e!r}"[:300]
    return f"{arm}: done"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rep", type=int, required=True)
    ap.add_argument("--arms", nargs="+", default=["A", "B", "D", "O", "S", "P", "C"])
    ap.add_argument("--sessions", default="1-5")
    ap.add_argument("--model", default="opus")
    a = ap.parse_args()
    lo, _, hi = a.sessions.partition("-")
    sessions = range(int(lo), int(hi or lo) + 1)
    with ThreadPoolExecutor(len(a.arms)) as ex:
        for line in ex.map(lambda arm: run_arm(arm, a.rep, sessions, a.model), a.arms):
            print(line, flush=True)


if __name__ == "__main__":
    main()
