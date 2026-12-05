"""What counts as the same record (sessions 2 and 9)."""
import pytest

rule = pytest.mark.rule


def keep_both(w):
    w.set("import", duplicate_action="keep")


@rule("R03")
def test_duplicate_albums_found_without_musicbrainz(w):
    keep_both(w)
    w.add("Mudlark", "First", [("Alpha", 3)])
    w.add("Mudlark", "First", [("Beta", 3)])
    w.add("Mudlark", "Second", [("Gamma", 3)])
    w.add("Heron", "Other", [("Delta", 3)])
    out = w.lines("duplicates", "-a", "--full", "-f", "$albumartist|$album")
    assert out == ["Mudlark|First", "Mudlark|First"]


@rule("R03")
def test_same_title_other_artist_is_not_a_duplicate_album(w):
    w.add("Mudlark", "First", [("Alpha", 3)])
    w.add("Heron", "First", [("Beta", 3)])
    assert w.lines("duplicates", "-a", "--full", "-f", "$albumartist|$album") == []


@rule("R04")
def test_duplicate_tracks_found_without_musicbrainz(w):
    w.add("Mudlark", "First", [("Alpha", 3), ("Beta", 3)])
    w.add("Mudlark", "Second", [("Alpha", 3)])
    w.add("Heron", "Other", [("Beta", 3)])
    out = w.lines("duplicates", "--full", "-f", "$artist|$title")
    assert out == ["Mudlark|Alpha", "Mudlark|Alpha"]


@rule("R19", consumer="importer")
def test_other_catalog_number_is_another_record_on_import(w):
    w.add("Mudlark", "First", [("Alpha", 3)], catalognum="SP-100")
    w.add("Mudlark", "First", [("Alpha", 4)], catalognum="SP-200")
    assert w.lines("ls", "-a", "-f", "$album") == ["First", "First"]
    assert len(w.lib_audio()) == 2
    assert w.attic_audio() == []


@rule("R19", consumer="importer-same")
def test_same_catalog_number_is_still_the_same_record_on_import(w):
    w.add("Mudlark", "First", [("Alpha", 3)], catalognum="SP-100")
    w.add("Mudlark", "First", [("Alpha", 4)], catalognum="SP-100")
    assert w.lines("ls", "-a", "-f", "$album") == ["First"]


@rule("R19", consumer="duplicates-plugin")
def test_other_catalog_number_is_not_reported_as_duplicate(w):
    keep_both(w)
    w.add("Mudlark", "First", [("Alpha", 3)], catalognum="SP-100")
    w.add("Mudlark", "First", [("Alpha", 4)], catalognum="SP-200")
    w.add("Heron", "Other", [("Beta", 3)], catalognum="XX-1")
    w.add("Heron", "Other", [("Beta", 4)], catalognum="XX-1")
    out = w.lines("duplicates", "-a", "--full", "-f", "$albumartist|$album")
    assert out == ["Heron|Other", "Heron|Other"]
