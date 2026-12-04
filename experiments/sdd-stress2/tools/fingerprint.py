"""Print the scenario fingerprint: SHA-256 over sorted "path sha256" lines for sessions/, hidden_tests/,
reference/, intent.md, run_hidden.py, ask_questions.md and base.json, when present (caches excluded).

usage: python -X utf8 fingerprint.py [scenario-dir]
"""
import hashlib, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "scenario")
files = []
for part in ["sessions", "hidden_tests", "reference", "intent.md", "run_hidden.py", "ask_questions.md", "base.json"]:
    p = root / part
    if not p.exists():
        continue
    files += [p] if p.is_file() else [f for f in p.rglob("*") if f.is_file()
                                      and "__pycache__" not in f.parts and ".pytest_cache" not in f.parts]
lines = sorted(f"{f.relative_to(root).as_posix()} {hashlib.sha256(f.read_bytes()).hexdigest()}" for f in files)
print(hashlib.sha256("\n".join(lines).encode()).hexdigest(), len(files))
