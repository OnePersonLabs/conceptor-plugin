"""JSON-file persistence and the one error type the CLI reports."""
import json
import os
import tempfile


class AppError(Exception):
    """A user-facing failure: reported as {"error": ...} with exit code 1."""


def key(name):
    return name.strip().casefold()


def empty():
    return {"seq": 0, "members": {}, "chores": {}, "rewards": {},
            "completions": [], "events": [], "cap_h": None}


def load(path):
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return empty()
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, db):
    folder = os.path.dirname(os.path.abspath(path))
    fd, tmp = tempfile.mkstemp(dir=folder, suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=1, sort_keys=True)
    os.replace(tmp, path)
