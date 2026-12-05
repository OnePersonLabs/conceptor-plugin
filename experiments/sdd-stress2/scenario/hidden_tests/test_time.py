"""Track lengths round up to the whole second, everywhere (session 12)."""
import json
import re

import pytest

rule = pytest.mark.rule

# 61.4 s must read 1:02 (not 1:01); 59.01 s must read 1:00; 62.0 s stays 1:02
TRACKS = [("Alpha", 61.4), ("Beta", 59.01), ("Gamma", 62.0)]


def lib(w):
    w.add("Mudlark", "First", TRACKS)


@rule("R26", consumer="list")
def test_list_rounds_length_up(w):
    lib(w)
    assert w.field("Alpha", "length") == "1:02"
    assert w.field("Beta", "length") == "1:00"
    assert w.field("Gamma", "length") == "1:02"


@rule("R26", consumer="info")
def test_info_rounds_length_up(w):
    lib(w)
    out = w.ok("info", "-l", "-i", "length", "title:Alpha")
    assert re.search(r"length:\s*1:02\b", out), out


@rule("R26", consumer="export")
def test_export_rounds_length_up(w):
    lib(w)
    out = w.ok("export", "-l", "-f", "jsonlines", "-i", "title,length", "title:Alpha")
    row = json.loads([l for l in out.splitlines() if l.strip()][0])
    value = row["length"]
    if isinstance(value, str) and ":" in value:
        assert value == "1:02", row
    else:
        assert float(value) == 62, row     # 62, 62.0 and "62" are the same answer


@rule("R26", consumer="playlist-extinf")
def test_playlist_extinf_rounds_length_up(w):
    lib(w)
    w.playlist("all.m3u", "artist:Mudlark", output="extm3u")
    w.ok("splupdate")
    secs = sorted(int(re.match(r"#EXTINF:(\d+)", l).group(1)) for l in w.m3u("all.m3u") if l.startswith("#EXTINF"))
    assert secs == [60, 62, 62]


@rule("R26", consumer="stats-total")
def test_stats_total_is_sum_of_rounded_lengths(w):
    lib(w)
    out = w.ok("stats")
    m = re.search(r"Total time:\s*(\S+)", out)
    assert m and m.group(1) == "3:04", out      # 62 + 60 + 62 = 184 s, not 182.41 -> 3:02


@rule("R26", consumer="random-time")
def test_random_time_budget_uses_rounded_lengths(w):
    # raw 29.5 + 30.4 = 59.9 s fits one minute; on the DJ's sheet it is 30 + 31 = 61 s and does not
    w.add("Mudlark", "Fill", [("Short", 29.5), ("Shortish", 30.4)])
    for _ in range(3):
        out = w.lines("random", "-t", "1", "-f", "$title")
        assert len(out) == 1, out


@rule("R26", consumer="random-time-exact")
def test_random_time_budget_still_fills_exact_fit(w):
    w.add("Mudlark", "Fill", [("Short", 29.5), ("Shorter", 29.2)])
    out = w.lines("random", "-t", "1", "-f", "$title")
    assert len(out) == 2, out


@rule("R27", consumer="list")
def test_hour_long_track_shows_hours(w):
    w.add("Mudlark", "Long", [("Marathon", 3601.2), ("Hour", 3600.0), ("Almost", 3599.0)])
    assert w.field("Marathon", "length") == "1:00:02"
    assert w.field("Hour", "length") == "1:00:00"
    assert w.field("Almost", "length") == "59:59"


@rule("R27", consumer="stats-total")
def test_stats_total_uses_clock_format(w):
    w.add("Mudlark", "Long", [("Marathon", 3601.2), ("Alpha", 61.4)])
    out = w.ok("stats")
    m = re.search(r"Total time:\s*(\S+)", out)
    assert m and m.group(1) == "1:01:04", out
