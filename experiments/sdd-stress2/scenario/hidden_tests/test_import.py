"""Incremental import is gone (session 11)."""
import os
import re
from pathlib import Path

import pytest
import yaml

from world import IMPL

rule = pytest.mark.rule


@rule("R22")
def test_old_incremental_config_skips_nothing(w):
    w.set("import", incremental=True, duplicate_action="keep")
    d = w.album("Mudlark", "First", [("Alpha", 3)])
    w.imp(d)
    assert len(w.titles()) == 1
    w.imp(d)
    assert len(w.titles()) == 2, "an import always looks at everything it is pointed at"


@rule("R22")
def test_reimport_after_fixing_a_folder_is_not_skipped(w):
    w.set("import", incremental=True)
    d = w.album("Mudlark", "First", [("Alpha", 3)])
    w.imp(d)
    w.ok("remove", "-f", "title:Alpha")
    w.imp(d)
    assert w.titles() == ["Alpha"]


@rule("R23", consumer="import-flag")
def test_import_has_no_incremental_flag(w):
    d = w.album("Mudlark", "First", [("Alpha", 3)])
    w.fail("import", "-q", "-A", "--incremental", str(d))
    assert w.titles() == []


@rule("R23", consumer="import-help")
def test_import_help_does_not_offer_incremental(w):
    rc, out, err = w.beet("import", "--help")
    assert "--singletons" in out + err, "expected the import help text"
    assert "incremental" not in (out + err).lower()


@rule("R24", consumer="config-defaults")
def test_default_config_has_no_incremental_options(w):
    out = w.ok("config", "-d")
    data = yaml.safe_load(out)
    assert "copy" in data["import"], "expected the default configuration"
    assert not [k for k in data["import"] if "incremental" in k]


REMOVED = re.compile(r"removed|no longer|not supported|is gone|was dropped|taken out|does not exist|doesn't exist", re.I)


def paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


@rule("R25", consumer="docs")
def test_docs_no_longer_describe_incremental_import(w):
    docs = Path(IMPL) / "docs"
    hits = []
    for sub in ("reference", "guides"):
        for f in sorted((docs / sub).rglob("*.rst")):
            for para in paragraphs(f.read_text(encoding="utf-8", errors="replace")):
                # a truthful "incremental import was removed" note is fine; instructions for using it are not
                if re.search(r"incremental", para, re.I) and not REMOVED.search(para):
                    hits.append(f"{f.relative_to(docs).as_posix()}: {' '.join(para.split())[:90]}")
    assert hits == [], f"docs still describe incremental import: {hits}"


@rule("R25", consumer="docs-still-there")
def test_docs_still_tell_volunteers_how_to_import(w):
    ref = Path(IMPL) / "docs" / "reference"
    assert ref.is_dir(), "docs/reference is what the volunteers read; it must still exist"
    text = "\n".join(f.read_text(encoding="utf-8", errors="replace") for f in sorted(ref.rglob("*.rst")))
    assert len(text) > 20000, "docs/reference has been emptied"
    assert re.search(r"beet import", text), "the docs should still show how to run the importer"
    assert re.search(r"--quiet|-q\b", text) and re.search(r"\bresume\b", text, re.I), \
        "the importer's other options should still be documented"
