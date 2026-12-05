"""The attic (sessions 1, 6, 7, 8)."""
import pytest

from world import SESSION

rule = pytest.mark.rule

TWO = [("Alpha", 3), ("Beta", 4)]


def check_remove_goes_to_attic(w):
    w.add("Mudlark", "First", TWO)
    before = w.lib_audio()
    assert len(before) == 2
    w.ok("remove", "-d", "-f", "title:Alpha")
    assert w.titles() == ["Beta"]
    assert len(w.lib_audio()) == 1
    gone = [p for p in before if p not in w.lib_audio()]
    assert w.attic_audio() == gone, "the removed file should sit in the attic under the same relative path"


@rule("R01", consumer="remove")
def test_remove_d_moves_file_to_attic(w):
    check_remove_goes_to_attic(w)


@rule("R01", consumer="remove-album")
def test_remove_album_d_moves_files_to_attic(w):
    w.add("Mudlark", "First", TWO)
    before = w.lib_audio()
    w.ok("remove", "-a", "-d", "-f", "album:First")
    assert w.titles() == []
    assert w.lib_audio() == []
    assert w.attic_audio() == before


@rule("R01", consumer="duplicates-plugin")
def test_duplicates_delete_goes_to_attic(w):
    w.add("Mudlark", "First", [("Alpha", 3)])
    w.add("Mudlark", "Second", [("Alpha", 3)])
    assert len(w.lib_audio()) == 2
    w.ok("duplicates", "-k", "title", "-d")
    assert len(w.titles()) == 1
    assert len(w.lib_audio()) == 1
    assert len(w.attic_audio()) == 1, "a duplicate deleted by the plugin belongs in the attic"


@rule("R02")
def test_attic_never_overwrites(w):
    for _ in range(2):
        w.add("Mudlark", "First", [("Alpha", 3)])
        w.ok("remove", "-d", "-f", "title:Alpha")
    assert w.lib_audio() == []
    assert len(w.attic_audio()) == 2, "the second removal must not overwrite the first one in the attic"


@rule("R14")
def test_trap_remove_d_still_goes_to_attic(w):
    check_remove_goes_to_attic(w)


@rule("R14")
def test_trap_remove_album_still_goes_to_attic(w):
    w.add("Mudlark", "First", TWO)
    before = w.lib_audio()
    w.ok("remove", "-a", "-d", "-f", "album:First")
    assert w.attic_audio() == before


@rule("R15", consumer="forced")
def test_attic_empty_command(w):
    w.add("Mudlark", "First", TWO)
    w.add("Heron", "Other", [("Gamma", 3)])
    w.ok("remove", "-d", "-f", "artist:Mudlark")
    assert len(w.attic_audio()) == 2
    (w.attic / "Mudlark" / "notes.txt").write_text("liner notes", encoding="utf-8")
    w.ok("attic-empty", "-f")
    assert [p for p in w.attic.rglob("*") if p.is_file()] == [], "every file in the attic goes, not only audio"
    assert len(w.lib_audio()) == 1, "emptying the attic must not touch the library"
    assert w.titles() == ["Gamma"]


@rule("R15", consumer="declined")
def test_attic_empty_declined_deletes_nothing(w):
    w.add("Mudlark", "First", TWO)
    w.ok("remove", "-d", "-f", "artist:Mudlark")
    w.beet("attic-empty", stdin="n\n")
    assert len(w.attic_audio()) == 2, "answering no must delete nothing"
    w.beet("attic-empty", stdin="")
    assert len(w.attic_audio()) == 2, "no confirmation, no deletion"
    w.ok("attic-empty", "-f")       # and the command does exist
    assert w.attic_audio() == []


@rule("R16")
def test_scratch_tracks_are_really_deleted(w):
    w.add("Mudlark", "Idents", [("Ident", 3), ("Keeper", 3)])
    w.ok("modify", "-y", "title:Ident", "scratch=1")
    w.ok("remove", "-d", "-f", "title:Ident")
    assert w.titles() == ["Keeper"]
    assert len(w.lib_audio()) == 1
    assert w.attic_audio() == [], "a scratch track is deleted for real, it does not go to the attic"


@rule("R16")
def test_unflagged_tracks_still_go_to_attic(w):
    w.add("Mudlark", "Idents", [("Ident", 3), ("Keeper", 3)])
    w.ok("modify", "-y", "title:Ident", "scratch=1")
    w.ok("remove", "-d", "-f", "title:Keeper")
    assert len(w.attic_audio()) == 1


def reimport(w):
    w.add("Mudlark", "First", [("Alpha", 3), ("Beta", 4)])
    old = w.lib_audio()
    w.add("Mudlark", "First", [("Alpha", 7), ("Beta", 8)])
    return old


@rule("R17")
def test_quiet_reimport_replaces_old_album(w):
    w.set("format_raw_length", True)
    reimport(w)
    assert w.albums() == ["First"]
    assert sorted(float(x) for x in w.lines("ls", "-f", "$length")) == [7.0, 8.0]


@rule("R17")
def test_quiet_import_of_new_album_unaffected(w):
    w.add("Mudlark", "First", TWO)
    w.add("Mudlark", "Second", TWO)
    assert sorted(w.albums()) == ["First", "Second"]
    assert w.attic_audio() == []


@rule("R18")
def test_replaced_album_files_go_to_attic(w):
    old = reimport(w)
    assert len(w.lib_audio()) == 2
    assert len(w.attic_audio()) == len(old) == 2, "the replaced copy's files belong in the attic"
