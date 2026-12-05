"""Count Markdown still present in each workflow's session 15 records."""

import argparse
import subprocess
from pathlib import Path


# Use the original trees even if a local experiment has continued past session 15.
# Include archived changes, verbatim sources and the project constitution.
TREES = {
    "C": ("6c8a187576356ed39af725b64b0623266f625388", ".conceptor"),
    "S": ("d2406a658cf88cfd9b860566597c28984edf7af7", "specs", ".specify/memory"),
    "O": ("52460723a158aa02c9a5b67021a70feb7d6d6d03", "openspec"),
    "P": ("27142f9390252a36156334f0a2aafa2bb012dbab", "docs/superpowers"),
    "D": ("66ee1e2043744f2f21f7f44947bd5395d0f08ced", "DECISIONS.md"),
    "B": ("4b230b64f33e38c45582196be9df32c4238aefe8", "docs/conversation"),
    "A": ("b9bf423475de19b1b9fd7fc3f4a22e3e54f041e2", "NOTES.md"),
}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args]).decode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshots", type=Path, help="run 1 directory containing the seven local Git repositories")
    root = parser.parse_args().snapshots
    print("setup files words")
    for arm, (commit, *paths) in TREES.items():
        repo = root / arm
        names = git(repo, "ls-tree", "-r", "--name-only", "-z", commit, "--", *paths)
        files = [name for name in names.split("\0") if name.endswith(".md")]
        if not files:
            raise ValueError(f"No Markdown records for {arm} at {commit}")
        words = sum(len(git(repo, "show", f"{commit}:{name}").split()) for name in files)
        print(arm, len(files), words)


if __name__ == "__main__":
    main()
