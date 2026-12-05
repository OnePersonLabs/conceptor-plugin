"""Write hidden_tests/expected.json: every test id with its rule, consumer and the sessions it applies to.

    python tools/mk_expected.py --python VENV_PYTHON

run_hidden.py requires exactly these tests: one that produces no result is scored as failed ("missing").
"""
import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TESTS = HERE / "hidden_tests"

ap = argparse.ArgumentParser()
ap.add_argument("--python", required=True)
a = ap.parse_args()
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "c.json"
    env = dict(os.environ, CSDD2_COLLECT=str(out), CSDD2_SESSION="15", CSDD2_IMPL=".")
    subprocess.run([str(Path(a.python).absolute()), "-m", "pytest", str(TESTS), "-q", "--collect-only",
                    "-p", "no:cacheprovider", "-c", str(TESTS / "pytest.ini"), "--rootdir", str(TESTS)],
                   env=env, cwd=str(TESTS), capture_output=True, text=True)
    rows = json.loads(out.read_text())
names = [r["test"] for r in rows]
assert len(names) == len(set(names)), "test names must be unique"
(TESTS / "expected.json").write_text(json.dumps(rows, indent=1))
print(len(rows), "tests")
