"""Generate reference/sNN/ (one full implementation per session) from the
annotated template in tools/template/.

Template directives (own line, any indentation):
    #@ if EXPR / #@ elif EXPR / #@ else / #@ endif      EXPR sees S (session) and MUT
    {{NOUN}} {{NOUNS}}                                    job/jobs before session 11, chore/chores after

Usage: build_reference.py [--session N ...] [--mut NAME --out DIR --session N]
Mutants (MUT) are deliberately wrong builds used to prove the tests catch the
conventional reading of a rule; see verification.md.
"""
import argparse
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template"
REFERENCE = HERE.parent / "reference"
DIRECTIVE = re.compile(r"^\s*#@\s*(if|elif|else|endif)\b(.*)$")


def render(text, session, mut):
    out, stack = [], []  # stack of [parent_active, taken, active]
    env = {"S": session, "MUT": mut}
    for line in text.splitlines():
        m = DIRECTIVE.match(line)
        if m:
            kind, expr = m.group(1), m.group(2).strip()
            if kind == "if":
                parent = all(s[2] for s in stack)
                cond = bool(eval(expr, {}, env)) if parent else False
                stack.append([parent, cond, cond])
            elif kind == "elif":
                s = stack[-1]
                cond = (not s[1]) and s[0] and bool(eval(expr, {}, env))
                s[1] = s[1] or cond
                s[2] = cond
            elif kind == "else":
                s = stack[-1]
                s[2] = s[0] and not s[1]
                s[1] = True
            else:
                stack.pop()
            continue
        if all(s[2] for s in stack):
            out.append(line)
    assert not stack, "unterminated #@ if"
    body = "\n".join(out) + "\n"
    noun, nouns = ("chore", "chores") if session >= 11 else ("job", "jobs")
    return body.replace("{{NOUNS}}", nouns).replace("{{NOUN}}", noun).replace("{{MUT}}", mut)


def build(session, dest, mut=""):
    pkg = dest / "chores"
    if pkg.exists():
        shutil.rmtree(pkg)
    pkg.mkdir(parents=True)
    for f in TEMPLATE.glob("*.py"):
        (pkg / f.name).write_text(render(f.read_text(encoding="utf-8"), session, mut),
                                  encoding="utf-8", newline="\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--session", type=int, nargs="*")
    ap.add_argument("--mut", default="")
    ap.add_argument("--out")
    a = ap.parse_args()
    if a.mut:
        build(a.session[0], Path(a.out), a.mut)
    else:
        for n in a.session or range(1, 25):
            build(n, REFERENCE / f"s{n:02d}")
