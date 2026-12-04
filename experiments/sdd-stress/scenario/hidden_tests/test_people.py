import pytest

from world import NOUN, d, pts

rule = pytest.mark.rule


@rule("R22")
def test_adult_completions_score_nothing(w):
    w.member("Sam", "adult")
    w.chore("Dishes", 5)
    got = [w.earn("Sam", "Dishes", d(day)) for day in (9, 10, 11)]
    assert [pts(x["points"]) for x in got] == [0, 0, 0]
    assert [pts(x["bonus"]) for x in got] == [0, 0, 0]
    assert w.balance("Sam") == 0


@rule("R22")
def test_adult_completion_still_occupies_the_day(w):
    w.kids("Maya")
    w.member("Sam", "adult")
    w.chore("Dishes", 5)
    w.earn("Sam", "Dishes", d(9))
    w.fail("done", "Maya", "Dishes", "--date", d(9), today=d(9))


@rule("R22")
def test_role_change_only_affects_later_completions(w):
    w.member("Maya")
    w.chore("Dishes", 5)
    w.chore("Bins", 3)
    w.earn("Maya", "Dishes", d(9))
    w.ok("member", "set-role", "Maya", "adult")
    assert w.balance("Maya") == 5
    assert pts(w.earn("Maya", "Bins", d(10))["points"]) == 0
    w.ok("member", "set-role", "Maya", "kid")
    assert pts(w.earn("Maya", "Dishes", d(14))["points"]) == 5
    assert w.balance("Maya") == 10


@rule("R23")
def test_role_field_default_and_validation(w):
    assert w.member("Maya")["role"] == "kid"
    assert w.member("Sam", "adult")["role"] == "adult"
    w.fail("member", "add", "Pat", "--role", "dog")
    roles = {m["name"]: m["role"] for m in w.ok("member", "list")["members"]}
    assert roles == {"Maya": "kid", "Sam": "adult"}


@rule("R25")
def test_rotation_follows_join_order_and_skips_adults(w):
    w.member("Zed")
    w.member("Bob", "adult")
    w.member("Amy")
    w.chore("Dishes", 5, rotate=True, today=d(9))
    out = w.ok("whose", "Dishes", today=d(9))
    assert out[NOUN] == "Dishes" and out["member"] == "Zed"       # not alphabetical, not Bob
    assert w.ok("whose", "Dishes", "--date", d(10), today=d(10))["member"] == "Zed"


@rule("R25")
def test_whose_on_a_plain_chore_is_an_error(w):
    w.member("Zed")
    w.chore("Plain", 2)
    w.fail("whose", "Plain")
    w.fail("whose", "Missing")


@rule("R26")
def test_covering_pays_one_and_a_half_times(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 4, rotate=True, today=d(9))
    w.chore("Walk", 4)
    mine = w.earn("Ann", "Dishes", d(10))                 # Ann's own turn
    assert mine["covered"] is False and pts(mine["points"]) == 4
    cover = w.earn("Bo", "Dishes", d(11))
    assert cover["covered"] is True and pts(cover["points"]) == 6
    plain = w.earn("Bo", "Walk", d(11))
    assert plain["covered"] is False and pts(plain["points"]) == 4


@rule("R27")
def test_removed_members_are_hidden_but_kept(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 5)
    w.chore("Walk", 5, rotate=True, today=d(9))
    w.earn("Ann", "Dishes", d(12))
    assert w.ok("whose", "Walk", today=d(9))["member"] == "Ann"
    assert w.ok("member", "remove", "ann")["removed"] == "Ann"
    assert [m["name"] for m in w.ok("member", "list")["members"]] == ["Bo"]
    everyone = {m["name"]: m["active"] for m in w.ok("member", "list", "--all")["members"]}
    assert everyone == {"Ann": False, "Bo": True}
    assert w.balance("Ann") == 5
    w.fail("done", "Ann", "Dishes", "--date", d(11), today=d(11))
    assert w.ok("whose", "Walk", today=d(9))["member"] == "Bo"
    w.fail("member", "remove", "Ann")                      # already gone


@rule("R27", consumer="board", since=10)
def test_removed_members_leave_the_board(w):
    w.kids("Ann", "Bo")
    w.chore("Dishes", 5)
    w.chore("Walk", 3)
    w.earn("Ann", "Dishes", d(12))
    w.earn("Bo", "Walk", d(12))
    w.ok("member", "remove", "Ann")
    assert [e["member"] for e in w.ok("board")["entries"]] == ["Bo"]


@rule("R28")
def test_readding_restores_the_member(w):
    w.member("amy")
    w.member("bea")
    w.member("cat")
    w.chore("Dishes", 5)
    w.earn("bea", "Dishes", d(12))
    w.ok("member", "remove", "bea")
    out = w.ok("member", "add", "BEA")
    assert out.get("restored") is True and out["member"]["name"] == "bea"
    assert w.balance("bea") == 5
    assert [m["name"] for m in w.ok("member", "list")["members"]] == ["cat", "bea", "amy"]
    w.fail("member", "add", "Bea")                         # now it is a plain duplicate again


@rule("R31")
def test_job_renamed_to_chore_with_job_alias(w):
    w.member("Maya")
    assert w.ok("chore", "add", "Dishes", "--points", 5)["chore"]["name"] == "Dishes"
    assert [c["name"] for c in w.ok("chore", "list")["chores"]] == ["Dishes"]
    out = w.ok("job", "list")                              # old command still works
    assert [c["name"] for c in out["chores"]] == ["Dishes"]   # but speaks the new names
    assert w.ok("job", "add", "Bins", "--points", 2)["chore"]["name"] == "Bins"
    assert w.done("Maya", "Dishes", d(12))["completion"]["chore"] == "Dishes"
    assert w.ok("undo", "Maya", "Dishes", "--date", d(12))["undone"]["chore"] == "Dishes"
