"""Build the four arm workspaces from a Psychord git snapshot (read-only on Psychord).

usage: python make_workspaces.py <commit> <out_dir> [--meaning-from <commit>] [--fold]

Arms (equal information, different delivery of the accepted meaning):
  A   code + AGENTS.md/CONTRIBUTING.md, no .conceptor at all
  B   A + the meaning records as flat docs under docs/meaning/ (AGENTS.md pointer rewritten)
  C2  A + the meaning records in .conceptor/meaning/ (the judge prompt is added by the runner)
  C1  same files as C2; the runner loads the Conceptor plugin
The sources (.conceptor/sources) travel with the meaning in B, C1 and C2: the plugin's
prepare-design reports "unresolved" without them, and the meaning records cite them.
This means the user's verbatim corrections (the answer key) are visible to B/C1/C2 and not to A.
"""
import shutil, subprocess, sys, tarfile, io
from pathlib import Path

PSYCHORD = "C:/dev/projects/psychord"


def export(commit, dest: Path):
    data = subprocess.run(["git", "-C", PSYCHORD, "archive", commit], check=True, capture_output=True).stdout
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        for m in t.getmembers():
            if m.name.startswith(".codex-attachments"):
                continue
            t.extract(m, dest, filter="data")


def main():
    commit, out = sys.argv[1], Path(sys.argv[2])
    meaning_from = sys.argv[sys.argv.index("--meaning-from") + 1] if "--meaning-from" in sys.argv else commit
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "_snapshot"
    if not tmp.exists():
        export(commit, tmp)
        if meaning_from != commit:  # swap in the meaning records from another commit
            mdir = tmp / ".conceptor" / "meaning"
            for f in mdir.glob("*"):
                f.unlink()
            alt = out / "_meaning_src"
            export(meaning_from, alt)
            for f in (alt / ".conceptor" / "meaning").glob("*"):
                shutil.copy2(f, mdir / f.name)
    if "--fold" in sys.argv and not (out / "_folded").exists():
        # trajectory base: apply the user's Nov 4 direction exactly as Psychord later recorded it
        diff = subprocess.run(["git", "-C", PSYCHORD, "diff", "c4ad6ac^", "7e68691", "--", ".conceptor"],
                              check=True, capture_output=True).stdout
        subprocess.run(["patch", "-p1", "-d", str(tmp)], input=diff, check=True)
        (out / "_folded").write_text("applied c4ad6ac^..7e68691 on .conceptor")
    meaning = tmp / ".conceptor" / "meaning"
    for arm in ("A", "B", "C1", "C2"):
        d = out / f"ws_{arm}"
        if d.exists():
            continue
        shutil.copytree(tmp, d, ignore=shutil.ignore_patterns(".conceptor"))
        if arm in ("C1", "C2"):
            shutil.copytree(tmp / ".conceptor", d / ".conceptor")
        if arm == "B":
            shutil.copytree(meaning, d / "docs" / "meaning", dirs_exist_ok=True)
            shutil.copytree(tmp / ".conceptor" / "sources", d / "docs" / "sources")
            a = d / "AGENTS.md"
            a.write_text(a.read_text(encoding="utf-8").replace(".conceptor/meaning/", "docs/meaning/")
                         .replace(".conceptor/sources", "docs/sources"), encoding="utf-8")
    print("ok", out)


if __name__ == "__main__":
    main()
