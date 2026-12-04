import pytest

from world import NOUN, SESSION, SPEND, d, pts

rule = pytest.mark.rule


@rule("R01")
def test_member_names_case_insensitive(w):
    w.member("Maya")
    w.fail("member", "add", "maya")
    w.fail("member", "add", "MAYA")
    w.chore("Dishes", 5)
    out = w.done("mAyA", "dishes", d(10))
    assert out["completion"]["member"] == "Maya"
    assert w.ok("balance", "MAYA")["member"] == "Maya"


@rule("R01")
def test_chore_names_case_insensitive(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.fail(NOUN, "add", "DISHES", "--points", 3)
    w.fail(NOUN, "add", "dishes", "--points", 3)
    assert w.done("Maya", "DISHES", d(10))["completion"][NOUN] == "Dishes"
    w.fail("done", "Maya", "Laundry")          # unknown chore
    w.fail("done", "Nobody", "Dishes")         # unknown member


@rule("R01", consumer="rewards", since=15)
def test_reward_names_case_insensitive(w):
    w.ok("reward", "add", "Movie Night", "--cost", 5)
    w.fail("reward", "add", "movie night", "--cost", 7)
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(9))
    out = w.ok(SPEND, "MAYA", "MOVIE NIGHT", today=d(10))
    assert out["reward"] == "Movie Night"


@rule("R02")
def test_lists_newest_first(w):
    for n in ("bravo", "Alpha", "charlie"):
        w.member(n)
        w.chore(n, 2)
    names = [m["name"] for m in w.ok("member", "list")["members"]]
    assert names == ["charlie", "Alpha", "bravo"]
    key = NOUN + "s"
    assert [c["name"] for c in w.ok(NOUN, "list")[key]] == ["charlie", "Alpha", "bravo"]


@rule("R02", consumer="rewards", since=15)
def test_reward_list_newest_first(w):
    for n in ("bravo", "Alpha", "charlie"):
        w.ok("reward", "add", n, "--cost", 2)
    assert [r["name"] for r in w.ok("reward", "list")["rewards"]] == ["charlie", "Alpha", "bravo"]


@rule("R03")
def test_points_must_be_positive_whole(w):
    for bad in ("0", "-3", "2.5", "abc", ""):
        w.fail(NOUN, "add", "Bad", "--points", bad)
    assert w.ok(NOUN, "list")[NOUN + "s"] == []
    assert w.chore("Good", 1)["points"] == 1


@rule("R04")
def test_failure_reports_json_error_and_saves_nothing(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(9))
    data = w.fail("done", "Maya", "Nope", today=d(10))
    assert "error" in data
    w.fail("member", "add", "maya")
    assert w.balance("Maya") == 5
    assert len(w.ok("member", "list")["members"]) == 1


@rule("R05")
def test_done_awards_points_and_balance(w):
    w.kids("Maya", "Theo")
    w.chore("Dishes", 5)
    w.chore("Bins", 3)
    out = w.done("Maya", "Dishes")             # no --date: today
    assert out["completion"]["date"] == d(12)
    assert pts(out["points"]) == 5 and pts(out["balance"]) == 5
    out = w.done("Maya", "Bins")
    assert pts(out["balance"]) == 8
    assert w.balance("Theo") == 0


@rule("R05")
def test_done_uses_explicit_date(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    out = w.done("Maya", "Dishes", d(9), today=d(12))
    assert out["completion"]["date"] == d(9)


@rule("R06")
def test_one_completion_per_chore_per_day_household_wide(w):
    w.kids("Maya", "Theo")
    w.chore("Dishes", 5)
    w.chore("Bins", 3)
    w.earn("Maya", "Dishes", d(9))
    w.fail("done", "Theo", "Dishes", "--date", d(9), today=d(9))
    w.fail("done", "Maya", "Dishes", "--date", d(9), today=d(9))
    assert w.balance("Theo") == 0
    w.earn("Theo", "Bins", d(9))               # a different chore is fine
    w.earn("Theo", "Dishes", d(10))            # a different day is fine


@rule("R07")
def test_no_future_dates(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.fail("done", "Maya", "Dishes", "--date", d(13), today=d(12))
    assert w.balance("Maya") == 0
    w.ok("done", "Maya", "Dishes", "--date", d(12), today=d(12))


def _rotating(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 5, rotate=True, today=d(9))
    w.chore("Bins", 1, rotate=True, today=d(9))


@rule("R08", consumer="cover", since=8)
def test_cover_rounds_down(w):
    _rotating(w)                                # Ann has the turn in the creation window
    a = w.earn("Bo", "Dishes", d(10))
    b = w.earn("Bo", "Bins", d(10))
    assert pts(a["points"]) == 7                # 7.5 -> 7, not 8
    assert pts(b["points"]) == 1                # 1.5 -> 1, not 2


@rule("R08", consumer="summary-average", since=19)
def test_summary_average_rounds_down(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.chore("Bins", 6)
    w.earn("Maya", "Dishes", d(9))
    w.earn("Maya", "Bins", d(10))
    days = 12 if SESSION >= 22 else 6           # days of the window up to today (Mar 12)
    row = w.ok("summary")["members"][0]
    assert pts(row["average"]) == 11 // days
