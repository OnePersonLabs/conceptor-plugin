import json
import os
from pathlib import Path

import pytest

from world import World, SESSION

HERE = Path(__file__).parent
RULES = {r["id"]: r for r in json.loads((HERE / "rules.json").read_text())["rules"]}
ONLY_NEW = os.environ.get("CHORES_ONLY_NEW") == "1"
FILTER = {x for x in os.environ.get("CHORES_RULES", "").split(",") if x}
RESULTS = []


def pytest_configure(config):
    config.addinivalue_line("markers", "rule(id, consumer=None, since=None, until=None, clarify=False): "
                                       "ties a test to an intent.md rule")


def window(item):
    mk = item.get_closest_marker("rule")
    rule = RULES[mk.args[0]]
    since = mk.kwargs.get("since") or rule["introduced"]
    until = mk.kwargs.get("until") or rule["retired"] or 999
    return mk, rule, since, until


def pytest_collection_modifyitems(config, items):
    keep = []
    for item in items:
        mk, rule, since, until = window(item)
        active = since <= SESSION < until and (not FILTER or mk.args[0] in FILTER)
        if ONLY_NEW:
            active = active and since == SESSION
        if active:
            keep.append(item)
    items[:] = keep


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
    rep.rule = {"id": mk.args[0], "consumer": mk.kwargs.get("consumer"),
                "clarify": bool(mk.kwargs.get("clarify"))}


def pytest_sessionfinish(session, exitstatus):
    path = os.environ.get("CHORES_RESULTS")
    if path:
        Path(path).write_text(json.dumps(RESULTS))
