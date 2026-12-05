"""Materialise the reference implementation after session N.

    python tools/build_reference.py --session N --dest DIR [--base CLONE_OR_URL]

Clones the pinned base (base.json) into DIR and applies reference/sNN.patch (the cumulative diff from the
base to the reference after session N).  `reference/reference.bundle` holds the same history as git commits
tagged s01..s15 on top of the base commit (fetch it into a clone of the base with
`git fetch reference.bundle 'refs/tags/*:refs/tags/*'`).
"""
import argparse
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
BASE = json.loads((HERE / "base.json").read_text())


def sh(*cmd, cwd=None):
    subprocess.run(cmd, cwd=cwd, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--session", type=int, required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--base", default=BASE["url"], help="git URL or local clone to clone from")
    a = ap.parse_args()
    dest = Path(a.dest).resolve()
    sh("git", "clone", "-q", a.base, str(dest))
    sh("git", "checkout", "-q", "--detach", BASE["commit"], cwd=dest)
    if a.session > 0:
        patch = HERE / "reference" / f"s{a.session:02d}.patch"
        sh("git", "apply", "--whitespace=nowarn", str(patch), cwd=dest)
    print(dest)


if __name__ == "__main__":
    main()
