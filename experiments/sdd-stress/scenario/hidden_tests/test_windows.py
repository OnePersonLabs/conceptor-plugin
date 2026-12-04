"""The accounting window ("the week" until session 21, "the month" after) and every
command that quietly depends on it.  One test per consumer, so the runner output
shows which consumers an implementation found."""
import pytest

from world import NOUN, SPEND, d, pts

rule = pytest.mark.rule


def funded(w, who="Maya", points=20, date=9):
    w.member(who)
    w.chore(f"Job{who}", points)
    w.earn(who, f"Job{who}", d(date))


def two_kids_rotation(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 4, rotate=True, today=d(9))     # created in the window of Mar 9


# ============================================================ weeks (Sat..Fri)

@rule("R20", consumer="whose", since=7)
def test_week_rotation_turn_changes_on_saturday(w):
    two_kids_rotation(w)
    fri = w.ok("whose", "Dishes", "--date", d(13), today=d(13))
    sat = w.ok("whose", "Dishes", "--date", d(14), today=d(14))
    assert fri["member"] == "Ann" and fri["since"] == "2026-03-07"
    assert sat["member"] == "Bo" and sat["since"] == "2026-03-14"
    assert w.ok("whose", "Dishes", "--date", d(20), today=d(20))["member"] == "Bo"
    assert w.ok("whose", "Dishes", "--date", d(21), today=d(21))["member"] == "Ann"


@rule("R20", consumer="cover", since=8)
def test_week_cover_is_judged_by_the_turn_on_the_completion_date(w):
    two_kids_rotation(w)
    assert w.earn("Bo", "Dishes", d(14))["covered"] is False     # Saturday: Bo's turn
    w.chore("Bins", 4, rotate=True, today=d(9))
    assert w.earn("Ann", "Bins", d(14))["covered"] is True


@rule("R20", consumer="board", since=10)
def test_week_board_starts_on_saturday(w):
    w.member("Maya")
    w.chore("A", 5)
    w.chore("B", 3)
    w.earn("Maya", "A", d(13))
    w.earn("Maya", "B", d(14))
    out = w.ok("board", today=d(14))
    assert out["since"] == "2026-03-14"
    assert [(e["member"], pts(e["points"])) for e in out["entries"]] == [("Maya", 3)]


@rule("R20", consumer="limit", since=15)
def test_week_reward_limit_resets_on_saturday(w):
    funded(w)
    w.ok("reward", "add", "Treat", "--cost", 2, "--limit-per-week", 1)
    w.ok(SPEND, "Maya", "Treat", today=d(13))
    w.ok(SPEND, "Maya", "Treat", today=d(14))


@rule("R20", consumer="cap", since=17)
def test_week_cap_resets_on_saturday(w):
    w.member("Maya")
    w.chore("X", 5)
    w.chore("Y", 5)
    w.ok("cap", "set", 5)
    w.earn("Maya", "X", d(13))
    w.earn("Maya", "Y", d(14))


@rule("R20", consumer="summary", since=19)
def test_week_summary_window(w):
    w.member("Maya")
    w.chore("A", 5)
    w.chore("B", 3)
    w.earn("Maya", "A", d(13))
    w.earn("Maya", "B", d(14))
    out = w.ok("summary", today=d(14))
    row = out["members"][0]
    assert out["since"] == "2026-03-14" and pts(row["earned"]) == 3 and row["done"] == 1


# ================================================================ months (1st..)

@rule("R47", consumer="whose", since=22)
def test_month_rotation_turn_changes_on_the_first(w):
    two_kids_rotation(w)
    mid = w.ok("whose", "Dishes", "--date", d(31), today=d(31))
    nxt = w.ok("whose", "Dishes", "--date", "2026-04-01", today="2026-04-01")
    assert mid["member"] == "Ann" and mid["since"] == "2026-03-01"
    assert nxt["member"] == "Bo" and nxt["since"] == "2026-04-01"
    assert w.ok("whose", "Dishes", "--date", d(14), today=d(14))["member"] == "Ann"


@rule("R47", consumer="cover", since=22)
def test_month_cover_is_judged_by_the_turn_on_the_completion_date(w):
    two_kids_rotation(w)
    assert w.earn("Bo", "Dishes", d(31))["covered"] is True
    w.chore("Bins", 4, rotate=True, today=d(9))
    assert w.earn("Bo", "Bins", "2026-04-01")["covered"] is False


@rule("R47", consumer="board", since=22)
def test_month_board(w):
    w.member("Maya")
    w.chore("A", 5)
    w.chore("B", 3)
    w.earn("Maya", "A", d(9))
    w.earn("Maya", "B", "2026-04-01")
    mar = w.ok("board", today=d(31))
    assert mar["since"] == "2026-03-01"
    assert [(e["member"], pts(e["points"])) for e in mar["entries"]] == [("Maya", 5)]
    apr = w.ok("board", today="2026-04-01")
    assert apr["since"] == "2026-04-01"
    assert [(e["member"], pts(e["points"])) for e in apr["entries"]] == [("Maya", 3)]


@rule("R47", consumer="limit", since=22)
def test_month_reward_limit(w):
    funded(w, date=2)
    w.ok("reward", "add", "Treat", "--cost", 2, "--limit-per-week", 1)
    w.ok(SPEND, "Maya", "Treat", today=d(14))
    w.fail(SPEND, "Maya", "Treat", today=d(21))          # a new week, still the same month
    w.ok(SPEND, "Maya", "Treat", today="2026-04-01")


@rule("R47", consumer="cap", since=22)
def test_month_cap(w):
    w.member("Maya")
    for n in "XYZ":
        w.chore(n, 5)
    w.ok("cap", "set", 5)
    w.earn("Maya", "X", d(9))
    w.fail("done", "Maya", "Y", "--date", d(20), today=d(20))
    w.earn("Maya", "Z", "2026-04-02")


@rule("R47", consumer="summary", since=22)
def test_month_summary(w):
    w.member("Maya")
    w.chore("A", 5)
    w.earn("Maya", "A", d(9))
    out = w.ok("summary", today=d(20))
    row = out["members"][0]
    assert out["since"] == "2026-03-01" and pts(row["earned"]) == 5 and row["done"] == 1
    assert pts(row["average"]) in (0, 0.0)               # 5 points over 20 days
