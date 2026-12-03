"""Shared isolated `claude -p` runner for both rounds (pattern from experiments/multiview/run.py).

Each call: empty settings, no MCP, no session persistence, cwd = an arm workspace.
Every successful call appends one line to results/ledger.jsonl (the model-call count).
"""
import json, shutil, subprocess, threading, time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
PLUGIN = "C:/dev/projects/conceptor-plugin/plugins/conceptor"
CLAUDE = shutil.which("claude")
LEDGER = HERE / "results" / "ledger.jsonl"
_lock = threading.Lock()

READ_ONLY = ["Read", "Grep", "Glob"]
C1_TOOLS = ["Read", "Grep", "Glob", "Bash(node:*)", "Skill", "Agent", "Task"]


def system_text(arm: str, traj: bool = False) -> str:
    t = (HERE / "prompts" / "system.md").read_text(encoding="utf-8")
    if traj:
        t = t.replace("Do not edit files and do not write code.",
                      "Do not write or edit source code. The only files you may edit are the project decision/meaning store named in the request.")
    if arm == "C2":
        t += "\n" + (HERE / "prompts" / "judge.md").read_text(encoding="utf-8")
    return t


def call(prompt: str, *, model: str, cwd: Path, tools: list, system_file: Path | None = None,
         plugin: bool = False, budget: float = 3.0, timeout: int = 1500, tag: str = "") -> dict:
    cmd = [CLAUDE, "-p", "--model", model, "--strict-mcp-config", "--setting-sources", "",
           "--no-session-persistence", "--permission-mode", "acceptEdits",
           "--output-format", "json", "--max-budget-usd", str(budget)]
    if tools:
        cmd += ["--allowedTools", *tools]
    else:
        cmd += ["--tools", ""]
    if system_file:
        cmd += ["--append-system-prompt-file", str(system_file)]
    if plugin:
        cmd += ["--plugin-dir", PLUGIN]
    last = ""
    for attempt in range(3):
        p = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8",
                           cwd=str(cwd), timeout=timeout)
        if p.returncode == 0 and p.stdout.strip():
            try:
                d = json.loads(p.stdout)
            except json.JSONDecodeError:
                last = "bad json"
                continue
            if d.get("result"):
                rec = {"tag": tag, "model": model, "cost": d.get("total_cost_usd"), "turns": d.get("num_turns"),
                       "ms": d.get("duration_ms"), "subagents": (d.get("subagent_stats") or {}).get("spawned"),
                       "t": time.time()}
                with _lock:
                    LEDGER.parent.mkdir(parents=True, exist_ok=True)
                    with LEDGER.open("a", encoding="utf-8") as f:
                        f.write(json.dumps(rec) + "\n")
                return d
            last = "empty result: " + p.stdout[:300]
        else:
            last = f"rc={p.returncode} {p.stderr[-300:]}"
    raise RuntimeError(f"{tag} failed: {last}")
