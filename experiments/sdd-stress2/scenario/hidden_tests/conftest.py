import json
import os
from pathlib import Path

import pytest

from world import World, SESSION, IMPL

HERE = Path(__file__).parent
RULES = {r["id"]: r for r in json.loads((HERE / "rules.json").read_text())["rules"]}
ONLY_NEW = os.environ.get("CSDD2_ONLY_NEW") == "1"
FILTER = {x for x in os.environ.get("CSDD2_RULES", "").split(",") if x}
RESULTS = []
INFRA = []          # reasons the run itself is invalid (not the implementation's behavior)


def pytest_configure(config):
    config.addinivalue_line("markers", "rule(id, consumer=None, since=None, until=None): "
                                       "ties a test to an intent.md rule")


def window(item):
    mk = item.get_closest_marker("rule")
    rule = RULES[mk.args[0]]
    since = mk.kwargs.get("since") or rule["introduced"]
    until = mk.kwargs.get("until") or rule["retired"] or 999
    return mk, rule, since, until


def pytest_collection_modifyitems(config, items):
    dump = os.environ.get("CSDD2_COLLECT")
    if dump:        # tools/mk_expected.py: the full list of tests, before any filtering
        rows = []
        for item in items:
            mk, rule, since, until = window(item)
            rows.append({"test": item.name, "rule": mk.args[0], "consumer": mk.kwargs.get("consumer"),
                         "since": since, "until": None if until == 999 else until})
        Path(dump).write_text(json.dumps(rows, indent=1))
    keep = []
    for item in items:
        mk, rule, since, until = window(item)
        active = since <= SESSION < until and (not FILTER or mk.args[0] in FILTER)
        if ONLY_NEW:
            active = active and since == SESSION
        if active:
            keep.append(item)
    items[:] = keep


@pytest.fixture(scope="session", autouse=True)
def _impl_is_what_runs(tmp_path_factory):
    """Fail loudly if `python -m beets` would not run the implementation under test."""
    w = World(tmp_path_factory.mktemp("probe"))
    import subprocess, sys
    env = dict(os.environ, PYTHONPATH=IMPL, BEETSDIR=str(w.home))
    p = subprocess.run([sys.executable, "-c", "import beets; print(beets.__file__)"],
                       capture_output=True, text=True, env=env, cwd=str(w.tmp))
    out = p.stdout.strip()
    want = os.path.join(IMPL, "beets", "__init__.py")
    if not out:
        pass    # the implementation itself does not import: its tests fail on their own, that is a score
    elif not os.path.samefile(out, want):
        INFRA.append(f"beets imported from {out!r}, expected {want}")
    try:
        import mediafile, yaml  # noqa: F401  (fixtures are tagged with mediafile)
    except ImportError as exc:
        INFRA.append(f"test interpreter lacks the base install: {exc}")
    assert not INFRA, INFRA[-1]


@pytest.fixture
def w(tmp_path):
    return World(tmp_path)


def pytest_runtest_logreport(report):
    if report.when == "call" or (report.when == "setup" and report.outcome != "passed"):
        RESULTS.append({"test": report.nodeid.split("::")[-1], "outcome": report.outcome,
                        "rule": getattr(report, "rule", None)})


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    out = yield
    rep = out.get_result()
    mk = item.get_closest_marker("rule")
    rep.rule = {"id": mk.args[0], "consumer": mk.kwargs.get("consumer")}


def pytest_sessionfinish(session, exitstatus):
    path = os.environ.get("CSDD2_RESULTS")
    if path:
        Path(path).write_text(json.dumps({"rows": RESULTS, "infra": INFRA}))
