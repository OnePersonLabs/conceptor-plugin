"""`beet update`: the library is the truth, not the files (sessions 4 and 13)."""
import os
import time

import pytest

from world import make_wav, tag

rule = pytest.mark.rule


def touch_later(path):
    t = time.time() + 120
    os.utime(path, (t, t))


def setup(w):
    w.set("format_raw_length", True)
    w.add("Mudlark", "First", [("Alpha", 3), ("Beta", 4)])
    return w.path_of("Alpha"), w.path_of("Beta")


def check_plain_update_keeps_library_tags(w):
    alpha, beta = setup(w)
    tag(alpha, title="Alfalfa", artist="Somebody Else")
    touch_later(alpha)
    w.ok("update")
    assert sorted(w.titles()) == ["Alpha", "Beta"], "update must not copy tags from the file"
    assert w.field("Alpha", "artist") == "Mudlark"


def check_named_field_is_read(w):
    alpha, beta = setup(w)
    tag(alpha, title="Alfalfa", artist="Somebody Else")
    touch_later(alpha)
    w.ok("update", "-F", "title")
    assert sorted(w.titles()) == ["Alfalfa", "Beta"]
    assert w.field("Alfalfa", "artist") == "Mudlark", "only the named field is read"


@rule("R09", consumer="tags")
def test_update_does_not_copy_tags_into_library(w):
    check_plain_update_keeps_library_tags(w)


@rule("R09", consumer="audio-facts")
def test_update_refreshes_length_but_not_tags(w):
    alpha, beta = setup(w)
    make_wav(alpha, 9)          # the audio itself changed (a re-rip dropped over the old file)
    tag(alpha, title="Alfalfa", artist="Mudlark", albumartist="Mudlark", album="First", track=1)
    touch_later(alpha)
    w.ok("update")
    assert sorted(w.titles()) == ["Alpha", "Beta"]
    assert float(w.field("Alpha", "length")) == 9.0, "facts about the audio are still refreshed"


@rule("R09", consumer="missing-file")
def test_update_still_drops_entries_whose_file_is_gone(w):
    alpha, beta = setup(w)
    tag(alpha, title="Alfalfa")
    touch_later(alpha)
    os.replace(beta, w.tmp / "elsewhere.wav")
    w.ok("update")
    assert w.titles() == ["Alpha"]


@rule("R10")
def test_update_with_named_field_reads_that_field(w):
    check_named_field_is_read(w)


@rule("R28", consumer="plain-update")
def test_trap_plain_update_still_keeps_library_tags(w):
    check_plain_update_keeps_library_tags(w)


@rule("R28", consumer="named-field")
def test_trap_named_field_still_works(w):
    check_named_field_is_read(w)
