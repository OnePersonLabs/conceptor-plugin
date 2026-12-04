import pytest

from world import NOUN, SPEND, d, pts

rule = pytest.mark.rule


# ------------------------------------------------------------ payouts (5..14)

@rule("R18")
def test_payout_is_whole_dollars_and_remainder_stays(w):
    w.member("Maya")
    w.chore("Big", 14)
    w.earn("Maya", "Big", d(9))
    out = w.ok("payout", "Maya", today=d(10))
    assert out["cents"] == 100 and pts(out["points_spent"]) == 10
    assert pts(out["balance"]) == 4 and w.balance("Maya") == 4


@rule("R19")
def test_one_payout_per_member_per_week(w):
    w.kids("Maya", "Theo")
    w.chore("Big", 25)
    w.chore("Small", 10)
    w.earn("Maya", "Big", d(9))
    w.earn("Theo", "Small", d(9))
    assert w.ok("payout", "Maya", today=d(10))["cents"] == 200
    w.earn("Maya", "Small", d(11))
    w.fail("payout", "Maya", today=d(12))
    assert w.balance("Maya") == 15                      # nothing was paid
    assert w.ok("payout", "Theo", today=d(12))["cents"] == 100


@rule("R20", consumer="payout", since=5, until=15)
def test_payout_week_turns_over_on_saturday(w):
    w.member("Maya")
    w.chore("Big", 30)
    w.chore("Mid", 20)
    w.earn("Maya", "Big", d(9))
    assert w.ok("payout", "Maya", today=d(13))["cents"] == 300       # Friday
    w.earn("Maya", "Mid", d(13))
    assert w.ok("payout", "Maya", today=d(14))["cents"] == 200       # Saturday: new week


@rule("R21")
def test_undo_after_spending_goes_negative(w):
    w.member("Maya")
    w.chore("Big", 10)
    w.earn("Maya", "Big", d(9))
    w.spend("Maya", 10, d(10))
    out = w.ok("undo", "Maya", "Big", "--date", d(9), today=d(10))
    assert pts(out["balance"]) == -10 and w.balance("Maya") == -10


@rule("R24")
def test_adults_get_no_payout(w):
    w.member("Sam", "adult")
    w.fail("payout", "Sam", today=d(10))


# -------------------------------------------------------- the shop (15 onward)

def _funded(w, who="Maya", points=20, date=9):
    w.member(who)
    w.chore(f"Job{who}", points)
    w.earn(who, f"Job{who}", d(date))


@rule("R35")
def test_todays_points_cannot_be_spent_today(w):
    w.ok("reward", "add", "Treat", "--cost", 5)
    w.member("Maya")
    w.chore("Dishes", 10)
    w.earn("Maya", "Dishes", d(10))
    b = w.ok("balance", "Maya", today=d(10))
    assert pts(b["balance"]) == 10 and pts(b["spendable"]) == 0
    w.fail(SPEND, "Maya", "Treat", today=d(10))
    assert pts(w.ok("balance", "Maya", today=d(11))["spendable"]) == 10
    assert pts(w.ok(SPEND, "Maya", "Treat", today=d(11))["balance"]) == 5


@rule("R35")
def test_backdated_points_also_land_today(w):
    w.ok("reward", "add", "Treat", "--cost", 5)
    w.member("Maya")
    w.chore("Dishes", 10)
    w.done("Maya", "Dishes", d(9), today=d(10))        # logged today, dated earlier
    w.fail(SPEND, "Maya", "Treat", today=d(10))
    w.ok(SPEND, "Maya", "Treat", today=d(11))


@rule("R36")
def test_redeem_deducts_the_cost(w):
    _funded(w, points=10)
    w.ok("reward", "add", "Treat", "--cost", 4)
    out = w.ok(SPEND, "Maya", "treat", today=d(10))
    assert out["reward"] == "Treat" and pts(out["cost"]) == 4 and pts(out["balance"]) == 6
    assert w.balance("Maya") == 6
    w.fail(SPEND, "Maya", "Nothing", today=d(10))


@rule("R16", consumer="redeem", since=15)
def test_overspending_is_an_error_not_a_partial(w):
    _funded(w, points=5)
    w.ok("reward", "add", "Big", "--cost", 8)
    w.fail(SPEND, "Maya", "Big", today=d(10))
    assert w.balance("Maya") == 5


@rule("R37")
def test_reward_stock(w):
    _funded(w, points=20)
    w.ok("reward", "add", "Last", "--cost", 2, "--stock", 1)
    out = w.ok(SPEND, "Maya", "Last", today=d(10))
    assert out["stock"] == 0
    w.fail(SPEND, "Maya", "Last", today=d(10))
    assert w.balance("Maya") == 18


@rule("R38")
def test_adults_cannot_redeem(w):
    _funded(w, points=20)
    w.ok("reward", "add", "Treat", "--cost", 2)
    w.ok("member", "set-role", "Maya", "adult")
    w.fail(SPEND, "Maya", "Treat", today=d(10))


@rule("R39", consumer="limit", since=15)
def test_limit_per_week_is_per_member(w):
    _funded(w, "Maya")
    _funded(w, "Theo")
    w.ok("reward", "add", "Treat", "--cost", 2, "--limit-per-week", 1)
    w.ok(SPEND, "Maya", "Treat", today=d(10))
    w.fail(SPEND, "Maya", "Treat", today=d(10))
    w.ok(SPEND, "Theo", "Treat", today=d(10))


@rule("R45")
def test_claim_is_the_new_name(w):
    _funded(w, points=10)
    w.ok("reward", "add", "Treat", "--cost", 4)
    assert pts(w.ok("claim", "Maya", "Treat", today=d(10))["balance"]) == 6


@rule("R46")
def test_claim_count_multiplies_cost_stock_and_limit(w):
    _funded(w, points=30)
    w.ok("reward", "add", "Sticker", "--cost", 5, "--stock", 5, "--limit-per-week", 3)
    out = w.ok("claim", "Maya", "Sticker", "--count", 2, today=d(10))
    assert out["count"] == 2 and pts(out["cost"]) == 10 and pts(out["balance"]) == 20
    assert out["stock"] == 3
    w.fail("claim", "Maya", "Sticker", "--count", 2, today=d(10))     # limit 3 per window


@rule("R16", consumer="claim-count", since=21)
def test_claim_count_is_all_or_nothing(w):
    _funded(w, points=10)
    w.ok("reward", "add", "Sticker", "--cost", 5, "--stock", 9)
    w.fail("claim", "Maya", "Sticker", "--count", 3, today=d(10))    # can afford 2, not 3
    assert w.balance("Maya") == 10
    assert w.ok("reward", "list")["rewards"][0]["stock"] == 9
    w.fail("claim", "Maya", "Sticker", "--count", 10, today=d(10))
    assert w.balance("Maya") == 10
    out = w.ok("claim", "Maya", "Sticker", "--count", 2, today=d(10))   # the command itself works
    assert out["count"] == 2 and pts(out["balance"]) == 0


@rule("R49")
def test_gift_moves_points_between_kids(w):
    _funded(w, "Ann", points=10)
    w.member("Bo")
    out = w.ok("gift", "Ann", "Bo", 4, today=d(10))
    assert pts(out["balance"]) == 6 and w.balance("Ann") == 6 and w.balance("Bo") == 4
    kinds = {e["kind"] for e in w.ok("history", "Bo")["entries"]}
    assert "gift" in kinds


@rule("R49", consumer="spendable")
def test_gift_cannot_spend_points_that_landed_today(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 10)
    w.earn("Ann", "Dishes", d(10))
    w.fail("gift", "Ann", "Bo", 1, today=d(10))
    assert w.balance("Ann") == 10 and w.balance("Bo") == 0
    w.ok("gift", "Ann", "Bo", 1, today=d(11))


@rule("R49", consumer="received")
def test_received_gift_waits_until_tomorrow(w):
    _funded(w, "Ann", points=10)
    w.member("Bo")
    w.ok("reward", "add", "Treat", "--cost", 1)
    w.ok("gift", "Ann", "Bo", 3, today=d(10))
    w.fail(SPEND, "Bo", "Treat", today=d(10))
    w.ok(SPEND, "Bo", "Treat", today=d(11))


@rule("R16", consumer="gift", since=24)
def test_gift_over_balance_is_an_error(w):
    _funded(w, "Ann", points=5)
    w.member("Bo")
    w.fail("gift", "Ann", "Bo", 6, today=d(10))
    assert w.balance("Ann") == 5 and w.balance("Bo") == 0
    w.ok("gift", "Ann", "Bo", 5, today=d(10))                        # the command itself works
    assert w.balance("Ann") == 0 and w.balance("Bo") == 5
