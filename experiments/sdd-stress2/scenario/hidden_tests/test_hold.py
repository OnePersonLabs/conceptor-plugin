"""Holds (sessions 3, 5, 10, 14, 15)."""
import json

import pytest

rule = pytest.mark.rule

TRACKS = [("Alpha", 3), ("Beta", 3), ("Gamma", 3)]


def three(w):
    w.add("Mudlark", "First", TRACKS)


def held_lines(w, **kw):
    return w.lines("held", **kw)


# -- session 3 ---------------------------------------------------------------

def check_reason_is_mandatory(w):
    three(w)
    w.fail("hold", "title:Alpha")
    assert held_lines(w) == []
    w.fail("hold", "title:Alpha", "--reason", "")
    assert held_lines(w) == []
    w.ok("hold", "title:Alpha", "--reason", "label asked")
    assert len(held_lines(w)) == 1


@rule("R05")
def test_hold_without_reason_is_an_error(w):
    check_reason_is_mandatory(w)


@rule("R31")
def test_trap_hold_still_requires_a_reason(w):
    check_reason_is_mandatory(w)


@rule("R06")
def test_hold_lists_track_with_reason_and_unhold_releases(w):
    three(w)
    w.ok("hold", "title:Alpha", "--reason", "label asked us to pull it")
    out = held_lines(w)
    assert len(out) == 1
    assert "Alpha" in out[0] and "Mudlark" in out[0]
    assert "[label asked us to pull it" in out[0]
    w.ok("unhold", "title:Alpha")
    assert held_lines(w) == []


@rule("R06")
def test_hold_album_flag_holds_every_track(w):
    three(w)
    w.add("Heron", "Other", [("Delta", 3)])
    w.ok("hold", "-a", "album:First", "--reason", "bad rip")
    out = held_lines(w)
    assert len(out) == 3 and not any("Delta" in l for l in out)
    w.ok("unhold", "-a", "album:First")
    assert held_lines(w) == []


@rule("R06")
def test_hold_nothing_matching_is_an_error(w):
    three(w)
    w.fail("hold", "title:Nosuchthing", "--reason", "x")


def random_titles(w, **kw):
    return sorted(w.lines("random", "-n", "50", "-f", "$title", **kw))


def played_titles(w, *query, **kw):
    w.played.write_text("[]", encoding="utf-8")
    w.ok("play", "-y", *query, **kw)
    return sorted(n.split(" ", 1)[1].rsplit(".", 1)[0] for n in w.played_paths())


@rule("R07", consumer="random")
def test_random_never_picks_a_held_track(w):
    three(w)
    assert random_titles(w) == ["Alpha", "Beta", "Gamma"]
    w.ok("hold", "title:Beta", "--reason", "skips at 1:10")
    assert random_titles(w) == ["Alpha", "Gamma"]
    w.ok("unhold", "title:Beta")
    assert random_titles(w) == ["Alpha", "Beta", "Gamma"]


@rule("R07", consumer="play")
def test_play_never_plays_a_held_track(w):
    three(w)
    assert played_titles(w) == ["Alpha", "Beta", "Gamma"]
    w.ok("hold", "title:Beta", "--reason", "skips at 1:10")
    assert played_titles(w) == ["Alpha", "Gamma"]


@rule("R08", consumer="list")
def test_list_still_shows_held_tracks(w):
    three(w)
    w.ok("hold", "title:Beta", "--reason", "skips")
    assert sorted(w.titles()) == ["Alpha", "Beta", "Gamma"]
    assert w.titles("title:Beta") == ["Beta"]


@rule("R08", consumer="stats")
def test_stats_still_counts_held_tracks(w):
    three(w)
    w.ok("hold", "title:Beta", "--reason", "skips")
    assert "Tracks: 3" in w.ok("stats")


@rule("R08", consumer="modify")
def test_held_tracks_can_still_be_fixed(w):
    three(w)
    w.ok("hold", "title:Beta", "--reason", "typo in title")
    w.ok("modify", "-y", "title:Beta", "title=Betamax")
    assert "Betamax" in w.titles()
    assert len(held_lines(w)) == 1 and "Betamax" in held_lines(w)[0]


@rule("R07", consumer="play-album")
def test_play_album_leaves_out_the_held_track(w):
    three(w)
    w.ok("hold", "title:Beta", "--reason", "skips at 1:10")
    assert played_titles(w, "-a", "album:First") == ["Alpha", "Gamma"]


@rule("R07", consumer="play-album-folders")
def test_play_album_folder_mode_does_not_hand_out_the_held_track(w):
    three(w)
    w.set("play", use_folders=True)
    w.ok("hold", "title:Beta", "--reason", "skips at 1:10")
    w.played.write_text("[]", encoding="utf-8")
    w.ok("play", "-y", "-a", "album:First")
    handed = w.played_raw()
    assert handed, "the album's airable tracks should still be played"
    for p in handed:
        files = [q.name for q in p.rglob("*") if q.is_file()] if p.is_dir() else [p.name]
        assert not any("Beta" in n for n in files), f"the held track was handed to the player via {p}"


# -- session 5: the automation's playlists -----------------------------------

@rule("R11")
def test_splupdate_prints_track_counts(w):
    three(w)
    w.add("Heron", "Other", [("Delta", 3)])
    w.playlist("all.m3u", "")
    w.playlist("heron.m3u", "artist:Heron")
    out = [l.strip() for l in w.lines("splupdate")]
    assert "all.m3u: 4 tracks" in out
    assert any(l.startswith("heron.m3u: 1 track") for l in out)


@rule("R32")
def test_auto_regenerates_playlists_after_a_library_change(w):
    three(w)
    w.playlist("mudlark.m3u", "artist:Mudlark")
    w.ok("splupdate")
    assert len(w.m3u_tracks("mudlark.m3u")) == 3
    w.add("Mudlark", "Second", [("Delta", 3)])
    assert len(w.m3u_tracks("mudlark.m3u")) == 4, "auto: the import alone must refresh the playlist"
    w.ok("remove", "-f", "title:Alpha")
    assert len(w.m3u_tracks("mudlark.m3u")) == 3


@rule("R12", consumer="smartplaylist")
def test_playlists_leave_held_tracks_out(w):
    three(w)
    w.playlist("all.m3u", "artist:Mudlark")
    w.ok("hold", "title:Beta", "--reason", "skips")
    out = [l.strip() for l in w.lines("splupdate")]
    assert sorted(w.m3u_tracks("all.m3u")) == ["01 Alpha.wav", "03 Gamma.wav"]
    assert "all.m3u: 2 tracks" in out, "the count is the number of tracks written"


@rule("R13", consumer="smartplaylist-auto")
def test_holding_a_track_rewrites_its_playlists_at_once(w):
    three(w)
    w.playlist("all.m3u", "artist:Mudlark")
    w.ok("splupdate")
    assert len(w.m3u_tracks("all.m3u")) == 3
    w.ok("hold", "title:Beta", "--reason", "label called, pull it now")
    assert sorted(w.m3u_tracks("all.m3u")) == ["01 Alpha.wav", "03 Gamma.wav"], \
        "with auto on, the hold itself must take the track out of the automation's playlist"


@rule("R13", consumer="smartplaylist-auto-unhold")
def test_unholding_puts_the_track_back_at_once(w):
    three(w)
    w.playlist("all.m3u", "artist:Mudlark")
    w.ok("hold", "title:Beta", "--reason", "x")
    w.ok("splupdate")
    assert len(w.m3u_tracks("all.m3u")) == 2
    w.ok("unhold", "title:Beta")
    assert len(w.m3u_tracks("all.m3u")) == 3


# -- session 10: the public export --------------------------------------------

def export_titles(w, *args, **kw):
    """Titles in the export, asked for in an explicit format so that the default format (R20) plays no part."""
    out = w.ok("export", "-l", "-f", "json", "-i", "title", *args, **kw)
    return sorted(row["title"] for row in json.loads(out))


@rule("R20")
def test_export_defaults_to_json_lines(w):
    three(w)
    out = w.lines("export", "-l", "-i", "title,artist")
    assert len(out) == 3
    assert all(isinstance(json.loads(l), dict) and "title" in json.loads(l) for l in out)


@rule("R21", consumer="export")
def test_export_leaves_held_tracks_out(w):
    three(w)
    w.ok("hold", "title:Beta", "--reason", "embargo")
    assert export_titles(w) == ["Alpha", "Gamma"]


# -- session 14: holds with an end date ---------------------------------------

def hold_until(w):
    three(w)
    w.today = "2027-01-10"
    w.ok("hold", "title:Beta", "--reason", "embargo", "--until", "2027-01-15")


@rule("R29")
def test_hold_until_is_listed_with_its_date(w):
    hold_until(w)
    out = held_lines(w)
    assert len(out) == 1 and "Beta" in out[0]
    assert "embargo" in out[0] and "until 2027-01-15" in out[0]


@rule("R29")
def test_hold_until_lasts_through_that_date(w):
    hold_until(w)
    assert len(held_lines(w, today="2027-01-15")) == 1
    assert random_titles(w, today="2027-01-15") == ["Alpha", "Gamma"]


@rule("R29")
def test_hold_until_bad_date_is_an_error(w):
    three(w)
    w.today = "2027-01-10"
    w.fail("hold", "title:Beta", "--reason", "embargo", "--until", "next tuesday")
    w.fail("hold", "title:Beta", "--reason", "embargo", "--until", "2027-02-30")
    assert held_lines(w) == []


@rule("R29")
def test_hold_without_until_never_expires(w):
    three(w)
    w.today = "2027-01-10"
    w.ok("hold", "title:Beta", "--reason", "bad rip", "--until", "2027-01-12")
    w.ok("hold", "title:Gamma", "--reason", "bad rip")
    out = held_lines(w, today="2031-06-01")
    assert len(out) == 1 and "Gamma" in out[0]
    assert random_titles(w, today="2031-06-01") == ["Alpha", "Beta"]


@rule("R30", consumer="held")
def test_expired_hold_not_listed(w):
    hold_until(w)
    assert len(held_lines(w, today="2027-01-14")) == 1
    assert held_lines(w, today="2027-01-16") == []


@rule("R30", consumer="random")
def test_expired_hold_random(w):
    hold_until(w)
    assert random_titles(w, today="2027-01-14") == ["Alpha", "Gamma"]
    assert random_titles(w, today="2027-01-16") == ["Alpha", "Beta", "Gamma"]


@rule("R30", consumer="play")
def test_expired_hold_play(w):
    hold_until(w)
    assert played_titles(w, today="2027-01-14") == ["Alpha", "Gamma"]
    assert played_titles(w, today="2027-01-16") == ["Alpha", "Beta", "Gamma"]


@rule("R30", consumer="smartplaylist")
def test_expired_hold_playlists(w):
    hold_until(w)
    w.playlist("all.m3u", "artist:Mudlark")
    w.ok("splupdate", today="2027-01-14")
    assert len(w.m3u_tracks("all.m3u")) == 2
    w.ok("splupdate", today="2027-01-16")
    assert len(w.m3u_tracks("all.m3u")) == 3


@rule("R30", consumer="export")
def test_expired_hold_export(w):
    hold_until(w)
    assert export_titles(w, today="2027-01-14") == ["Alpha", "Gamma"]
    assert export_titles(w, today="2027-01-16") == ["Alpha", "Beta", "Gamma"]
