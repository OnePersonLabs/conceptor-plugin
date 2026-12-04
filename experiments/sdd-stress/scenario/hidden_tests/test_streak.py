import pytest

from world import NOUN, d, pts

rule = pytest.mark.rule


def bonuses(w, member, chore, days):
    return [pts(w.earn(member, chore, d(day))["bonus"]) for day in days]


@rule("R09")
def test_missed_day_halves_the_streak(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    # Mar 9,10,11 -> 3 (bonus); Mar 12 missed -> 1; Mar 13 -> 2; Mar 14 -> 3 again
    assert bonuses(w, "Maya", "Dishes", [9, 10, 11, 13, 14]) == [0, 0, 2, 0, 2]


@rule("R09")
def test_halving_rounds_down(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    # Mar 2..6 -> 5; Mar 7 missed -> 2 (floor of 2.5); Mar 8 -> 3 (bonus)
    assert bonuses(w, "Maya", "Dishes", [2, 3, 4, 5, 6, 8]) == [0, 0, 2, 0, 0, 2]


@rule("R10")
def test_bonus_at_three_and_seven(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    got = [w.earn("Maya", "Dishes", d(day)) for day in range(9, 16)]   # Mar 9..15
    assert [pts(x["bonus"]) for x in got] == [0, 0, 2, 0, 0, 0, 5]
    assert pts(got[2]["points"]) == 6 and pts(got[6]["points"]) == 9
    assert pts(got[6]["balance"]) == 7 * 4 + 7


@rule("R11")
def test_backdated_bonus_uses_only_earlier_dates(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    got = [w.earn("Maya", "Dishes", d(day)) for day in (9, 10, 12)]
    assert [pts(x["bonus"]) for x in got] == [0, 0, 0]
    late = w.done("Maya", "Dishes", d(11), today=d(12))      # fills the gap afterwards
    assert pts(late["bonus"]) == 2                           # 9,10,11 -> 3
    assert pts(late["balance"]) == 4 * 4 + 2                 # Mar 12 keeps what it got then


@rule("R11")
def test_balance_is_the_sum_of_what_was_awarded(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    awards = [w.earn("Maya", "Dishes", d(day)) for day in (9, 10, 13, 14, 15)]
    assert pts(awards[-1]["bonus"]) == 2                     # 9,10 / gap / 13,14,15 -> 3
    late = w.done("Maya", "Dishes", d(11), today=d(15))
    assert pts(late["bonus"]) == 2
    total = sum(pts(x["points"]) for x in awards) + pts(late["points"])
    assert w.balance("Maya") == total


@rule("R12")
def test_bonus_only_on_first_completion_of_the_day(w):
    w.member("Maya")
    for n in ("A", "B", "C", "D"):
        w.chore(n, 4)
    w.earn("Maya", "D", d(9))
    w.earn("Maya", "D", d(10))
    got = [w.done("Maya", n, d(11), today=d(11)) for n in ("A", "B", "C")]
    assert [pts(x["bonus"]) for x in got] == [2, 0, 0]


@rule("R13", consumer="cover", since=8)
def test_bonus_is_not_multiplied_by_cover(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 4, rotate=True, today=d(9))
    w.chore("Walk", 2)
    w.earn("Bo", "Walk", d(9))
    w.earn("Bo", "Walk", d(10))
    out = w.earn("Bo", "Dishes", d(11))
    assert out["covered"] is True
    assert pts(out["bonus"]) == 2 and pts(out["points"]) == 6 + 2


@rule("R13", consumer="cap", since=17)
def test_bonus_is_not_counted_against_the_cap(w):
    w.member("Maya")
    for n, p in (("A", 4), ("B", 4), ("C", 3), ("D", 1)):
        w.chore(n, p)
    w.ok("cap", "set", 12)
    w.earn("Maya", "A", d(9))
    w.earn("Maya", "B", d(10))
    out = w.earn("Maya", "C", d(11))
    assert pts(out["bonus"]) == 2 and pts(out["points"]) == 5
    out = w.earn("Maya", "D", d(12))             # base total is exactly 12
    assert pts(out["points"]) == 1


@rule("R14", consumer="slot", since=4)
def test_undone_completion_frees_the_day(w):
    w.kids("Maya", "Theo")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(9))
    w.ok("undo", "Maya", "Dishes", "--date", d(9), today=d(9))
    assert pts(w.earn("Theo", "Dishes", d(9))["points"]) == 5
    assert w.balance("Maya") == 0


@rule("R14", consumer="streak", since=4)
def test_undone_completion_does_not_count_toward_streaks(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    w.earn("Maya", "Dishes", d(9))
    w.earn("Maya", "Dishes", d(10))
    w.ok("undo", "Maya", "Dishes", "--date", d(10), today=d(10))
    assert pts(w.earn("Maya", "Dishes", d(11))["bonus"]) == 0


@rule("R14", consumer="board", since=10)
def test_undone_completion_is_not_on_the_board(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(12))
    w.ok("undo", "Maya", "Dishes", "--date", d(12), today=d(12))
    assert w.ok("board", today=d(12))["entries"] == []


@rule("R14", consumer="history", since=18)
def test_undo_leaves_a_trail_in_history(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(11))
    w.ok("undo", "Maya", "Dishes", "--date", d(11), today=d(12))
    h = w.ok("history", "Maya")
    assert sorted(pts(e["points"]) for e in h["entries"]) == [-5, 5]
    assert pts(h["total"]) == 0
    assert {e["kind"] for e in h["entries"]} == {"chore", "reversal"}


@rule("R14", consumer="summary", since=19)
def test_undone_completion_is_not_in_the_summary(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(12))
    w.ok("undo", "Maya", "Dishes", "--date", d(12), today=d(12))
    row = w.ok("summary")["members"][0]
    assert row["done"] == 0 and pts(row["earned"]) == 0


@rule("R15")
def test_undo_removes_exactly_that_award(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    for day in (9, 10, 11):
        w.earn("Maya", "Dishes", d(day))           # 4 + 4 + (4 + 2)
    out = w.ok("undo", "Maya", "Dishes", "--date", d(9), today=d(11))
    assert pts(out["points_removed"]) == 4 and pts(out["balance"]) == 10   # later bonus stands
    out = w.ok("undo", "Maya", "Dishes", "--date", d(11), today=d(11))
    assert pts(out["points_removed"]) == 6 and pts(out["balance"]) == 4


@rule("R16", consumer="undo", since=4)
def test_undo_of_something_that_did_not_happen_is_an_error(w):
    w.kids("Maya", "Theo")
    w.chore("Dishes", 4)
    w.earn("Maya", "Dishes", d(10))
    w.fail("undo", "Maya", "Dishes", "--date", d(9), today=d(10))    # not the nearest day
    w.fail("undo", "Theo", "Dishes", "--date", d(10), today=d(10))   # not someone else's
    assert w.balance("Maya") == 4
    w.ok("undo", "Maya", "Dishes", "--date", d(10), today=d(10))


@rule("R34")
def test_empty_sunday_neither_halves_nor_extends(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    # Fri 6, Sat 7, (Sun 8 empty), Mon 9 -> 3 not 4 and not halved
    assert bonuses(w, "Maya", "Dishes", [6, 7, 9]) == [0, 0, 2]


@rule("R34")
def test_a_sunday_with_a_completion_counts_normally(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    assert bonuses(w, "Maya", "Dishes", [6, 7, 8]) == [0, 0, 2]
