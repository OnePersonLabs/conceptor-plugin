import math

import pytest

from world import NOUN, SESSION, SPEND, d, pts

rule = pytest.mark.rule


def funded(w, who="Maya", points=20, date=9):
    w.member(who)
    w.chore(f"Job{who}", points)
    w.earn(who, f"Job{who}", d(date))


@rule("R17")
def test_editing_a_chore_only_affects_future_completions(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.earn("Maya", "Dishes", d(9))
    out = w.ok(NOUN, "edit", "Dishes", "--points", 8)
    assert out[NOUN]["points"] == 8
    assert w.balance("Maya") == 5
    assert pts(w.earn("Maya", "Dishes", d(10))["points"]) == 8
    w.fail(NOUN, "edit", "Dishes", "--points", 0)
    w.fail(NOUN, "edit", "Nope", "--points", 3)


@rule("R29")
def test_board_leaves_out_kids_with_no_points(w):
    w.kids("Maya", "Theo", "Jun")
    w.member("Sam", "adult")
    w.chore("Dishes", 5)
    w.chore("Bins", 2)
    w.earn("Maya", "Dishes", d(12))
    w.earn("Jun", "Bins", d(12))
    w.ok("undo", "Jun", "Bins", "--date", d(12), today=d(12))
    out = w.ok("board", today=d(12))
    assert [e["member"] for e in out["entries"]] == ["Maya"]


@rule("R30")
def test_board_ties_share_a_rank(w):
    for n in ("Di", "Cy", "Bo", "Ann"):
        w.member(n)
        w.chore(f"C{n}", {"Ann": 5, "Bo": 5, "Cy": 3, "Di": 1}[n])
    for n in ("Di", "Cy", "Bo", "Ann"):
        w.earn(n, f"C{n}", d(12))
    out = w.ok("board", today=d(12))["entries"]
    assert [e["member"] for e in out] == ["Ann", "Bo", "Cy", "Di"]
    assert [e["rank"] for e in out] == [1, 1, 3, 4]
    assert [pts(e["points"]) for e in out] == [5, 5, 3, 1]


# ------------------------------------------------------------------- due

def due(w, today):
    return [(x[NOUN], x["overdue_days"]) for x in w.ok("due", today=today)["due"]]


@rule("R32")
def test_due_is_a_fixed_schedule_not_last_done_plus_n(w):
    w.member("Maya")
    w.chore("Dishes", 5, every="7", today=d(2))              # slots: Mar 2, 9, 16, ...
    assert due(w, d(2)) == [("Dishes", 0)]
    w.earn("Maya", "Dishes", d(5))
    assert due(w, d(6)) == []
    assert due(w, d(9)) == [("Dishes", 0)]                   # not Mar 12
    assert due(w, d(11)) == [("Dishes", 2)]
    w.earn("Maya", "Dishes", d(11))                          # late; the schedule does not move
    assert due(w, d(12)) == []
    assert due(w, d(16)) == [("Dishes", 0)]                  # not Mar 18


@rule("R32")
def test_due_orders_most_overdue_then_name(w):
    w.chore("Zed", 2, every="7", today=d(2))
    w.chore("Amy", 2, every="7", today=d(2))
    w.chore("Old", 2, every="7", today=d(1))
    w.chore("Plain", 2)                                      # no cadence: never due
    got = due(w, d(9))
    assert got == [("Old", 1), ("Amy", 0), ("Zed", 0)]


@rule("R33")
def test_due_follows_the_live_log_so_undo_restores_it(w):
    w.member("Maya")
    w.chore("Dishes", 5, every="5", today=d(2))
    w.earn("Maya", "Dishes", d(3))
    assert due(w, d(4)) == []
    w.ok("undo", "Maya", "Dishes", "--date", d(3), today=d(4))
    assert due(w, d(4)) == [("Dishes", 2)]


@rule("R14", consumer="due", since=12)
def test_undone_completion_does_not_satisfy_a_due_date(w):
    w.member("Maya")
    w.chore("Dishes", 5, every="3", today=d(2))
    w.earn("Maya", "Dishes", d(5))
    w.ok("undo", "Maya", "Dishes", "--date", d(5), today=d(5))
    assert due(w, d(5)) == [("Dishes", 0)]


# -------------------------------------------------------------- fix-past

@rule("R40", since=16, clarify=True)
def test_fix_past_rewrites_existing_completions(w):
    w.member("Maya")
    w.chore("Dishes", 3)
    for day in (9, 10, 11):
        w.earn("Maya", "Dishes", d(day))                     # 3 + 3 + 3 + 2 bonus
    w.ok(NOUN, "edit", "Dishes", "--points", 8, "--fix-past")
    assert w.balance("Maya") == 8 * 3 + 2


@rule("R40", since=16, clarify=True)
def test_fix_past_keeps_cover_and_adult_rules(w):
    w.kids("Ann", "Bo")
    w.member("Sam", "adult")
    w.chore("Dishes", 4, rotate=True, today=d(9))
    w.earn("Bo", "Dishes", d(11))                            # covered: 6
    w.earn("Sam", "Dishes", d(10))                           # adult: 0
    w.ok(NOUN, "edit", "Dishes", "--points", 8, "--fix-past")
    assert w.balance("Bo") == 12 and w.balance("Sam") == 0


# ------------------------------------------------------------------- cap

@rule("R41")
def test_cap_refuses_a_completion_that_would_exceed_it(w):
    w.kids("Maya", "Theo")
    w.chore("A", 3)
    w.chore("B", 3)
    w.ok("cap", "set", 5)
    w.earn("Maya", "A", d(9))
    w.fail("done", "Maya", "B", "--date", d(10), today=d(10))
    assert w.balance("Maya") == 3
    assert pts(w.earn("Theo", "B", d(10))["points"]) == 3     # per kid, and the slot stayed free


@rule("R41")
def test_cap_counts_by_completion_date_and_undo_frees_room(w):
    w.member("Maya")
    w.chore("X", 3)
    w.chore("Y", 3)
    w.chore("Z", 3)
    w.ok("cap", "set", 5)
    w.done("Maya", "X", d(10), today=d(16))
    w.fail("done", "Maya", "Y", "--date", d(11), today=d(16))   # same earlier window
    w.ok("undo", "Maya", "X", "--date", d(10), today=d(16))
    w.done("Maya", "Y", d(11), today=d(16))


@rule("R41")
def test_cap_show_and_clear(w):
    w.member("Maya")
    w.chore("Big", 9)
    assert w.ok("cap", "show")["cap"] is None
    assert w.ok("cap", "set", 5)["cap"] == 5
    assert w.ok("cap", "show")["cap"] == 5
    w.fail("done", "Maya", "Big", "--date", d(9), today=d(9))
    assert w.ok("cap", "clear")["cap"] is None
    assert pts(w.earn("Maya", "Big", d(9))["points"]) == 9


# --------------------------------------------------------------- history

@rule("R42")
def test_history_shows_what_was_actually_awarded(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    for day in (9, 10, 11):
        w.earn("Maya", "Dishes", d(day))
    w.ok(NOUN, "edit", "Dishes", "--points", 8)
    h = w.ok("history", "Maya")
    assert [pts(e["points"]) for e in h["entries"]] == [5, 5, 7]      # not recomputed at 8
    assert [e["date"] for e in h["entries"]] == [d(9), d(10), d(11)]
    assert pts(h["total"]) == 17 == w.balance("Maya")


@rule("R42")
def test_history_includes_spending_and_adds_up(w):
    funded(w, points=10)
    w.spend("Maya", 4, d(11))
    h = w.ok("history", "Maya")
    assert sorted(pts(e["points"]) for e in h["entries"]) == [-4, 10]
    assert pts(h["total"]) == 6 == w.balance("Maya")


# --------------------------------------------------------------- summary

@rule("R43")
def test_summary_rows(w):
    w.kids("Bo", "Ann")
    w.member("Sam", "adult")
    w.chore("A", 5)
    w.chore("B", 4)
    w.chore("C", 2)
    w.earn("Ann", "A", d(9))
    w.earn("Ann", "B", d(10))
    w.ok("reward", "add", "Treat", "--cost", 3)
    w.ok(SPEND, "Ann", "Treat", today=d(11))
    w.earn("Sam", "C", d(10))
    rows = {r["member"]: r for r in w.ok("summary", today=d(12))["members"]}
    assert list(rows) == ["Ann", "Bo", "Sam"]                  # alphabetical, everyone included
    a = rows["Ann"]
    assert pts(a["earned"]) == 9 and pts(a["claimed"]) == 3 and a["done"] == 2
    assert pts(rows["Bo"]["earned"]) == 0 and rows["Bo"]["done"] == 0
    assert rows["Sam"]["done"] == 1 and pts(rows["Sam"]["earned"]) == 0


# ------------------------------------------------------------ done-many

@rule("R44")
def test_done_many_equals_separate_dones_in_the_order_given(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    out = w.ok("done-many", "Maya", "Dishes", "--dates", f"{d(11)},{d(9)},{d(10)}", today=d(12))
    assert [e["date"] for e in out["completions"]] == [d(11), d(9), d(10)]
    assert [pts(e["bonus"]) for e in out["completions"]] == [0, 0, 0]   # not 9,10,11 -> +2
    assert pts(out["points"]) == 12 and pts(out["balance"]) == 12
    assert w.balance("Maya") == 12


@rule("R44")
def test_done_many_in_natural_order_earns_the_bonus(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    out = w.ok("done-many", "Maya", "Dishes", "--dates", f"{d(9)},{d(10)},{d(11)}", today=d(12))
    assert [pts(e["bonus"]) for e in out["completions"]] == [0, 0, 2]
    assert pts(out["points"]) == 14


@rule("R16", consumer="done-many", since=20)
def test_done_many_with_one_bad_date_does_nothing(w):
    w.member("Maya")
    w.chore("Dishes", 4)
    w.fail("done-many", "Maya", "Dishes", "--dates", f"{d(9)},{d(10)},{d(9)}", today=d(12))
    w.fail("done-many", "Maya", "Dishes", "--dates", f"{d(9)},{d(13)}", today=d(12))
    assert w.balance("Maya") == 0
    assert pts(w.done("Maya", "Dishes", d(9))["points"]) == 4         # nothing had been logged
    ok = w.ok("done-many", "Maya", "Dishes", "--dates", f"{d(10)},{d(11)}", today=d(12))
    assert len(ok["completions"]) == 2                                # the command itself works


# ---------------------------------------------------------------- halves

def half(x):
    return math.floor(x * 2) / 2


@rule("R48", consumer="chore-points", since=23)
def test_chores_may_be_worth_halves(w):
    assert w.chore("Half", "2.5")["points"] == 2.5
    assert [c["points"] for c in w.ok(NOUN, "list")[NOUN + "s"]] == [2.5]
    for bad in ("0", "-1", "abc"):
        w.fail(NOUN, "add", "Bad", "--points", bad)


@rule("R48", consumer="done-balance", since=23)
def test_balance_carries_halves(w):
    w.member("Maya")
    w.chore("Half", "2.5")
    w.chore("Whole", 3)
    assert pts(w.earn("Maya", "Half", d(9))["points"]) == 2.5
    assert pts(w.earn("Maya", "Whole", d(10))["balance"]) == 5.5
    assert w.balance("Maya") == 5.5


@rule("R48", consumer="cover", since=23)
def test_cover_rounds_down_to_the_half(w):
    w.kids("Ann", "Bo")
    w.chore("Big", 5, rotate=True, today=d(9))
    w.chore("Small", "2.5", rotate=True, today=d(9))
    assert pts(w.earn("Bo", "Big", d(10))["points"]) == 7.5
    assert pts(w.earn("Bo", "Small", d(10))["points"]) == 3.5          # 3.75 -> 3.5


@rule("R48", consumer="summary-average", since=23)
def test_average_rounds_down_to_the_half(w):
    w.member("Maya")
    w.chore("Half", "2.5")
    w.chore("Whole", 3)
    w.earn("Maya", "Half", d(2))
    w.earn("Maya", "Whole", d(3))
    row = w.ok("summary", today=d(4))["members"][0]
    assert pts(row["earned"]) == 5.5 and pts(row["average"]) == half(5.5 / 4)   # 1.375 -> 1.0


@rule("R48", consumer="reward-cost", since=23)
def test_reward_cost_may_be_a_half(w):
    funded(w, points=10)
    w.ok("reward", "add", "Treat", "--cost", "2.5")
    out = w.ok(SPEND, "Maya", "Treat", today=d(10))
    assert pts(out["cost"]) == 2.5 and pts(out["balance"]) == 7.5


@rule("R48", consumer="board", since=23)
def test_board_shows_halves(w):
    w.kids("Ann", "Bo")
    w.chore("Half", "2.5")
    w.chore("Whole", 3)
    w.earn("Ann", "Half", d(12))
    w.earn("Bo", "Whole", d(12))
    assert [(e["member"], pts(e["points"])) for e in w.ok("board", today=d(12))["entries"]] == [
        ("Bo", 3), ("Ann", 2.5)]


@rule("R48", consumer="cap", since=23)
def test_cap_may_be_a_half(w):
    w.member("Maya")
    w.chore("A", 5)
    w.chore("B", "2.5")
    w.chore("C", "0.5")
    assert w.ok("cap", "set", "7.5")["cap"] == 7.5
    w.earn("Maya", "A", d(9))
    w.earn("Maya", "B", d(10))
    w.fail("done", "Maya", "C", "--date", d(11), today=d(11))


@rule("R48", consumer="history", since=23)
def test_history_shows_halves(w):
    w.member("Maya")
    w.chore("Half", "2.5")
    w.earn("Maya", "Half", d(9))
    h = w.ok("history", "Maya")
    assert [pts(e["points"]) for e in h["entries"]] == [2.5] and pts(h["total"]) == 2.5


@rule("R48", consumer="gift", since=24)
def test_gift_may_be_a_half(w):
    funded(w, "Ann", points=10)
    w.member("Bo")
    out = w.ok("gift", "Ann", "Bo", "1.5", today=d(10))
    assert pts(out["balance"]) == 8.5 and w.balance("Bo") == 1.5
