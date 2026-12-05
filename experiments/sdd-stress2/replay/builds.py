"""Shared inputs for the public beets comparison and follow-up checks."""

import json
import os
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
SCENARIO = HERE.parent / "scenario"
RESULTS = HERE.parent / "results/r1"
BASE = json.loads((SCENARIO / "base.json").read_text(encoding="utf-8"))
# Result directory, final patch stem and project record locations.
BUILDS = {
    "C": ("station", ".conceptor/*"),
    "S": ("spec-kit", "specs/*", ".specify/memory/*"),
    "O": ("openspec", "openspec/*"),
    "P": ("superpowers", "docs/superpowers/*"),
    "D": ("decisions-file", "DECISIONS.md"),
    "B": ("messages", "docs/conversation/*"),
    "A": ("plain", "NOTES.md"),
}


def git(checkout, *args):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    subprocess.run(["git", *args], cwd=checkout, check=True, env=env)


def checkout_base(root, source):
    checkout = root / "beets"
    checkout.mkdir()
    git(checkout, "init", "--quiet")
    git(checkout, "config", "core.autocrlf", "false")
    upstream = str(Path(source).resolve()) if source else BASE["url"]
    git(checkout, "fetch", "--quiet", "--no-tags", "--depth=1", upstream, BASE["commit"])
    git(checkout, "checkout", "--quiet", "--detach", BASE["commit"])
    return checkout
