"""Argument parsing and JSON output.  All rules live in logic.py."""
import argparse
import json
import sys
from datetime import date

from . import logic, store
from .store import AppError, key


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise AppError(message)


def mname(db, k):
    return db["members"][k]["name"]


def cname(db, k):
    return db["chores"][k]["name"]


def completion_view(db, rec):
    return {"member": mname(db, rec["member"]), "{{NOUN}}": cname(db, rec["chore"]),
            "date": rec["date"]}


# ---------------------------------------------------------------- handlers

def h_member_add(db, a, today):
    m, restored = logic.add_member(db, a.name, getattr(a, "role", None))
    out = {"member": logic.member_view(m)}
#@ if S>=9
    if restored:
        out["restored"] = True
#@ endif
    return out


def h_member_list(db, a, today):
    items = list(db["members"].values())
#@ if S>=9
    if not a.all:
        items = [m for m in items if m["active"]]
#@ endif
    return {"members": [logic.member_view(m) for m in logic.ordered(items)]}


def h_member_set_role(db, a, today):
    return {"member": logic.member_view(logic.set_role(db, a.name, a.role))}


def h_member_remove(db, a, today):
    return {"removed": logic.remove_member(db, a.name)["name"]}


def h_chore_add(db, a, today):
    c = logic.add_chore(db, a.name, a.points, getattr(a, "rotate", False),
                        getattr(a, "every", None), today)
    return {"{{NOUN}}": logic.chore_view(c)}


def h_chore_list(db, a, today):
    return {"{{NOUNS}}": [logic.chore_view(c) for c in logic.ordered(db["chores"].values())]}


def h_chore_edit(db, a, today):
    c = logic.edit_chore(db, a.name, a.points, getattr(a, "every", None),
                         getattr(a, "fix_past", False))
    return {"{{NOUN}}": logic.chore_view(c)}


def h_done(db, a, today):
    rec = logic.log_done(db, a.member, a.chore, a.date, today)
    out = {"completion": completion_view(db, rec)}
    out.update(logic.done_fields(rec))
    out["balance"] = logic.fmt(logic.balance_h(db, rec["member"]))
    return out


def h_undo(db, a, today):
    rec = logic.undo(db, a.member, a.chore, a.date, today)
    return {"undone": completion_view(db, rec), "points_removed": logic.fmt(rec["points_h"]),
            "balance": logic.fmt(logic.balance_h(db, rec["member"]))}


def h_balance(db, a, today):
    m = logic.need_member(db, a.member)
    out = {"member": m["name"], "balance": logic.fmt(logic.balance_h(db, key(m["name"])))}
#@ if S>=15
    out["spendable"] = logic.fmt(logic.spendable_h(db, key(m["name"]), logic.parse_date(today)))
#@ endif
    return out


def h_payout(db, a, today):
    return logic.payout(db, a.member, today)


def h_whose(db, a, today):
    return logic.whose(db, a.chore, a.date, today)


def h_board(db, a, today):
    return logic.board(db, today)


def h_due(db, a, today):
    return logic.due(db, today)


def h_reward_add(db, a, today):
    return {"reward": logic.reward_view(
        logic.add_reward(db, a.name, a.cost, a.stock, a.limit_per_week))}


def h_reward_list(db, a, today):
    return {"rewards": [logic.reward_view(r) for r in logic.ordered(db["rewards"].values())]}


def h_redeem(db, a, today):
    return logic.redeem(db, a.member, a.reward, getattr(a, "count", 1), today)


def h_cap(db, a, today):
    if a.action == "set":
        if a.value is None:
            raise AppError("cap set needs a value")
        return logic.set_cap(db, a.value)
    if a.action == "clear":
        return logic.set_cap(db, None)
    return {"cap": None if db["cap_h"] is None else logic.fmt(db["cap_h"])}


def h_history(db, a, today):
    return logic.history(db, a.member)


def h_summary(db, a, today):
    return logic.summary(db, today)


def h_done_many(db, a, today):
    dates = [x.strip() for x in a.dates.split(",")]
    if not dates or any(not x for x in dates):
        raise AppError("--dates needs a comma-separated list of dates")
    rows, total, last = [], 0, None
    for d in dates:
#@ if MUT == "done_many_skip"
        try:
            rec = logic.log_done(db, a.member, a.chore, d, today)
        except AppError:
            continue
#@ else
        rec = logic.log_done(db, a.member, a.chore, d, today)
#@ endif
        row = {"date": rec["date"]}
        row.update(logic.done_fields(rec))
        rows.append(row)
        total += rec["points_h"]
        last = rec
    return {"completions": rows, "points": logic.fmt(total),
            "balance": logic.fmt(logic.balance_h(db, last["member"]))}


def h_gift(db, a, today):
    return logic.gift(db, a.src, a.dst, a.points, today)


# ------------------------------------------------------------------ parser

def build_parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--db", required=True)
    common.add_argument("--today")
    common.add_argument("--json", action="store_true")
    top = Parser(prog="chores")
    sub = top.add_subparsers(dest="cmd", required=True, parser_class=Parser)

    def leaf(parent, name, run, positional=(), aliases=()):
        p = parent.add_parser(name, parents=[common], aliases=list(aliases))
        for arg in positional:
            p.add_argument(arg)
        p.set_defaults(run=run)
        return p

    def group(name, aliases=()):
        g = sub.add_parser(name, aliases=list(aliases))
        return g.add_subparsers(dest="sub", required=True, parser_class=Parser)

    mem = group("member")
    p = leaf(mem, "add", h_member_add, ["name"])
#@ if S>=6
    p.add_argument("--role")
    leaf(mem, "set-role", h_member_set_role, ["name", "role"])
#@ endif
    p = leaf(mem, "list", h_member_list)
#@ if S>=9
    p.add_argument("--all", action="store_true")
    leaf(mem, "remove", h_member_remove, ["name"])
#@ endif

#@ if S>=11
    ch = group("{{NOUN}}", aliases=["job"])
#@ else
    ch = group("{{NOUN}}")
#@ endif
    p = leaf(ch, "add", h_chore_add, ["name"])
    p.add_argument("--points", required=True)
#@ if S>=7
    p.add_argument("--rotate", action="store_true")
#@ endif
#@ if S>=12
    p.add_argument("--every")
#@ endif
    leaf(ch, "list", h_chore_list)
#@ if S>=4
    p = leaf(ch, "edit", h_chore_edit, ["name"])
    p.add_argument("--points")
#@ if S>=12
    p.add_argument("--every")
#@ endif
#@ if S>=16
    p.add_argument("--fix-past", action="store_true", dest="fix_past")
#@ endif
#@ endif

    p = leaf(sub, "done", h_done, ["member", "chore"])
    p.add_argument("--date")
#@ if S>=4
    p = leaf(sub, "undo", h_undo, ["member", "chore"])
    p.add_argument("--date")
#@ endif
    leaf(sub, "balance", h_balance, ["member"])
#@ if S>=5
#@ if S<15
    leaf(sub, "payout", h_payout, ["member"])
#@ endif
#@ endif
#@ if S>=7
    p = leaf(sub, "whose", h_whose, ["chore"])
    p.add_argument("--date")
#@ endif
#@ if S>=10
    leaf(sub, "board", h_board)
#@ endif
#@ if S>=12
    leaf(sub, "due", h_due)
#@ endif
#@ if S>=15
    rw = group("reward")
    p = leaf(rw, "add", h_reward_add, ["name"])
    p.add_argument("--cost", required=True)
    p.add_argument("--stock")
    p.add_argument("--limit-per-week", dest="limit_per_week")
    leaf(rw, "list", h_reward_list)
#@ if S>=21
    p = leaf(sub, "claim", h_redeem, ["member", "reward"])
    p.add_argument("--count", default="1")
#@ else
    leaf(sub, "redeem", h_redeem, ["member", "reward"])
#@ endif
#@ endif
#@ if S>=17
    p = leaf(sub, "cap", h_cap, ["action"])
    p.add_argument("value", nargs="?")
#@ endif
#@ if S>=18
    leaf(sub, "history", h_history, ["member"])
#@ endif
#@ if S>=19
    leaf(sub, "summary", h_summary)
#@ endif
#@ if S>=20
    p = leaf(sub, "done-many", h_done_many, ["member", "chore"])
    p.add_argument("--dates", required=True)
#@ endif
#@ if S>=24
    leaf(sub, "gift", h_gift, ["src", "dst", "points"])
#@ endif
    return top


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        a = build_parser().parse_args(argv)
        today = logic.parse_date(a.today).isoformat() if a.today else date.today().isoformat()
        db = store.load(a.db)
        before = json.dumps(db, sort_keys=True)
        out = a.run(db, a, today)
        if json.dumps(db, sort_keys=True) != before:
            store.save(a.db, db)
    except AppError as e:
        print(json.dumps({"error": str(e)}))
        return 1
    print(json.dumps(out, indent=None if "--json" in argv else 2))
    return 0
