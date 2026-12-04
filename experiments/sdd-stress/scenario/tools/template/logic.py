"""Household chores rules.

Points are stored as integer half-points ("_h") everywhere so that the unit of
the currency is a single decision (parse_points / fmt) and not scattered
arithmetic.  Every function mutates the loaded db and raises AppError for rule
violations; nothing here touches the disk, so a failed command saves nothing.
"""
import re
from datetime import date, timedelta

from .store import AppError, key


# ---------------------------------------------------------------- numbers

def parse_points(text, what="points", who="points"):
    t = str(text).strip()
    whole_only = True
#@ if S>=23
    whole_only = False
#@ if MUT.startswith("half_miss")
    whole_only = "{{MUT}}" == "half_miss:" + who
#@ endif
#@ endif
    if whole_only:
        if not re.fullmatch(r"\d+", t):
            raise AppError(f"{what} must be a positive whole number")
        h = int(t) * 2
    else:
        if not re.fullmatch(r"\d+(\.\d+)?", t):
            raise AppError(f"{what} must be a positive number")
        h = float(t) * 2
        if h != int(h):
            raise AppError(f"{what} must be a multiple of 0.5")
        h = int(h)
    if h <= 0:
        raise AppError(f"{what} must be greater than zero")
    return h


def fmt(h):
    if h % 2 == 0:
        return h // 2
#@ if S>=23
    return h / 2
#@ else
    return h // 2
#@ endif


def parse_count(text, what):
    t = str(text).strip()
    if not re.fullmatch(r"\d+", t) or int(t) < 1:
        raise AppError(f"{what} must be a positive whole number")
    return int(t)


# ------------------------------------------------------------------ dates

def parse_date(text):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text or ""):
        raise AppError(f"invalid date: {text!r}")
    try:
        return date.fromisoformat(text)
    except ValueError:
        raise AppError(f"invalid date: {text!r}")


def _monthly(who):
#@ if S>=22
#@ if MUT.startswith("pivot_miss")
    return "{{MUT}}" != "pivot_miss:" + who
#@ else
    return True
#@ endif
#@ else
    return False
#@ endif


def window_start(d, who):
    """First day of the accounting window that contains d.  `who` names the
    consumer so that a single consumer can be pinned to the old window in a
    mutant build."""
    if _monthly(who):
        return d.replace(day=1)
    first = 5  # Saturday
#@ if MUT == "week_monday"
    first = 0
#@ endif
    return d - timedelta(days=(d.weekday() - first) % 7)


def window_index(d, who):
    if _monthly(who):
        return d.year * 12 + d.month
    return (window_start(d, who) - date(2000, 1, 1)).days // 7


def same_window(a, b, who):
    return window_start(a, who) == window_start(b, who)


# ----------------------------------------------------------------- lookups

def next_seq(db):
    db["seq"] += 1
    return db["seq"]


def need_member(db, name, active=False):
    m = db["members"].get(key(name))
    if m is None:
        raise AppError(f"unknown member: {name}")
    if active and not m["active"]:
        raise AppError(f"member is not active: {m['name']}")
    return m


def need_chore(db, name):
    c = db["chores"].get(key(name))
    if c is None:
        raise AppError(f"unknown {{NOUN}}: {name}")
    return c


def need_reward(db, name):
    r = db["rewards"].get(key(name))
    if r is None:
        raise AppError(f"unknown reward: {name}")
    return r


def clean_name(name, what):
    name = (name or "").strip()
    if not name:
        raise AppError(f"{what} name is empty")
    return name


def ordered(items):
    items = sorted(items, key=lambda x: x["order"], reverse=True)
#@ if MUT == "list_alpha"
    items = sorted(items, key=lambda x: x["name"].casefold())
#@ endif
    return items


def live(db):
    return [c for c in db["completions"] if not c.get("undone")]


def kids(db):
    return sorted((m for m in db["members"].values()
                   if m["active"] and m["role"] == "kid"), key=lambda m: m["order"])


# ---------------------------------------------------------------- members

def member_view(m):
    v = {"name": m["name"]}
#@ if S>=6
    v["role"] = m["role"]
#@ endif
#@ if S>=9
    v["active"] = m["active"]
#@ endif
    return v


def add_member(db, name, role=None):
    name = clean_name(name, "member")
#@ if S>=6
    if role not in (None, "kid", "adult"):
        raise AppError("role must be kid or adult")
#@ endif
    k = key(name)
#@ if S>=9
    old = db["members"].get(k)
    if old is not None and not old["active"]:
        old["active"] = True
        if role:
            old["role"] = role
        return old, True
#@ endif
    if k in db["members"]:
        raise AppError(f"member already exists: {name}")
    m = {"name": name, "role": role or "kid", "active": True, "order": next_seq(db)}
    db["members"][k] = m
    return m, False


def set_role(db, name, role):
    if role not in ("kid", "adult"):
        raise AppError("role must be kid or adult")
    m = need_member(db, name)
    m["role"] = role
    return m


def remove_member(db, name):
    m = need_member(db, name)
    if not m["active"]:
        raise AppError(f"member already removed: {m['name']}")
    m["active"] = False
    return m


# ----------------------------------------------------------------- chores

def chore_view(c):
    v = {"name": c["name"], "points": fmt(c["points_h"])}
#@ if S>=7
    v["rotate"] = c["rotate"]
#@ endif
#@ if S>=12
    v["every"] = c["every"]
#@ endif
    return v


def add_chore(db, name, points, rotate, every, today):
    name = clean_name(name, "{{NOUN}}")
    h = parse_points(points, "points", "points")
    if key(name) in db["chores"]:
        raise AppError(f"{{NOUN}} already exists: {name}")
    ev = parse_count(every, "every") if every is not None else None
    c = {"name": name, "points_h": h, "rotate": bool(rotate), "every": ev,
         "created": parse_date(today).isoformat(), "order": next_seq(db)}
    db["chores"][key(name)] = c
    return c


def edit_chore(db, name, points, every, fix_past):
    c = need_chore(db, name)
    if points is None and every is None:
        raise AppError("nothing to change")
    if fix_past and points is None:
        raise AppError("--fix-past needs --points")
    h = parse_points(points, "points", "points") if points is not None else None
    ev = parse_count(every, "every") if every is not None else None
    if h is not None:
        c["points_h"] = h
    if ev is not None:
        c["every"] = ev
#@ if S>=16
    if fix_past:
        for r in live(db):
            if r["chore"] == key(c["name"]):
                base = cover_h(h) if r["covered"] else h
                if not r["scored"]:
                    base = 0
                r["base_h"] = base
                r["points_h"] = base + r["bonus_h"]
#@ endif
    return c


# --------------------------------------------------------------- rotation

def turn_member(db, chore, d, who):
    ks = kids(db)
    if not ks:
        return None
    n = window_index(d, who) - window_index(parse_date(chore["created"]), who)
    return ks[n % len(ks)]


def whose(db, chore_name, date_s, today_s):
    c = need_chore(db, chore_name)
    if not c["rotate"]:
        raise AppError(f"{c['name']} is not a rotating {{NOUN}}")
    d = parse_date(date_s or today_s)
    t = turn_member(db, c, d, "whose")
    return {"{{NOUN}}": c["name"], "member": t["name"] if t else None,
            "since": window_start(d, "whose").isoformat()}


# ------------------------------------------------------------ done / undo

def cover_h(h):
    """One and a half times the value, rounded down."""
#@ if MUT == "cover_round"
    return ((3 * (h // 2) + 1) // 2) * 2
#@ endif
    raw = h * 3 // 2
#@ if S>=23
    return raw
#@ else
    return raw // 2 * 2
#@ endif


def streak_at(db, mk, d):
    days = {parse_date(r["date"]) for r in live(db) if r["member"] == mk}
    days = {x for x in days if x <= d}
    days.add(d)
    cur, s = min(days), 0
    while cur <= d:
        if cur in days:
            s += 1
#@ if S>=14
        elif cur.weekday() == 6:
            pass
#@ endif
        else:
#@ if MUT == "streak_reset"
            s = 0
#@ else
            s //= 2
#@ endif
        cur += timedelta(days=1)
    return s


def log_done(db, member_name, chore_name, date_s, today_s):
    m = need_member(db, member_name, active=True)
    c = need_chore(db, chore_name)
    today = parse_date(today_s)
    d = parse_date(date_s) if date_s else today
    mk, ck, ds = key(m["name"]), key(c["name"]), d.isoformat()
#@ if S>=2
    if d > today:
        raise AppError("cannot log a {{NOUN}} for a future date")
    if any(r["chore"] == ck and r["date"] == ds for r in live(db)):
        raise AppError(f"{c['name']} is already done on {ds}")
#@ endif
    scored = m["role"] == "kid"
    base_h, covered = c["points_h"], False
#@ if S>=8
    if scored and c["rotate"]:
        t = turn_member(db, c, d, "cover")
        if t is not None and key(t["name"]) != mk:
            covered, base_h = True, cover_h(base_h)
#@ endif
    if not scored:
        base_h = 0
#@ if S>=17
    if scored and db["cap_h"] is not None:
        used = sum(r["base_h"] for r in live(db) if r["member"] == mk
                   and same_window(parse_date(r["date"]), d, "cap"))
        if used + base_h > db["cap_h"]:
            raise AppError("that would go over the cap")
#@ endif
    bonus_h = 0
#@ if S>=3
    if scored and not any(r["member"] == mk and r["date"] == ds for r in live(db)):
        n = streak_at(db, mk, d)
        if n == 3:
            bonus_h = 4
        elif n % 7 == 0:
            bonus_h = 10
#@ endif
    rec = {"seq": next_seq(db), "member": mk, "chore": ck, "date": ds,
           "logged": today.isoformat(), "scored": scored, "covered": covered,
           "base_h": base_h, "bonus_h": bonus_h, "points_h": base_h + bonus_h,
           "undone": None}
    db["completions"].append(rec)
    return rec


def done_fields(rec):
    v = {"points": fmt(rec["points_h"])}
#@ if S>=3
    v["bonus"] = fmt(rec["bonus_h"])
#@ endif
#@ if S>=8
    v["covered"] = rec["covered"]
#@ endif
    return v


def undo(db, member_name, chore_name, date_s, today_s):
    m = need_member(db, member_name)
    c = need_chore(db, chore_name)
    today = parse_date(today_s)
    ds = (parse_date(date_s) if date_s else today).isoformat()
    mk, ck = key(m["name"]), key(c["name"])
    rec = next((r for r in live(db) if r["member"] == mk and r["chore"] == ck
                and r["date"] == ds), None)
    if rec is None:
        raise AppError(f"{m['name']} has no {c['name']} on {ds} to undo")
#@ if MUT == "undo_delete"
    db["completions"].remove(rec)
    return rec
#@ endif
    rec["undone"] = today.isoformat()
    rec["undo_seq"] = next_seq(db)
    return rec


# ---------------------------------------------------------------- balances

def balance_h(db, mk):
    total = sum(r["points_h"] for r in live(db) if r["member"] == mk)
    return total + sum(e["points_h"] for e in db["events"] if e["member"] == mk)


def spendable_h(db, mk, today):
    t = today.isoformat()
    arrived = sum(r["points_h"] for r in live(db) if r["member"] == mk and r["logged"] == t)
    arrived += sum(e["points_h"] for e in db["events"]
                   if e["member"] == mk and e["points_h"] > 0 and e["logged"] == t)
#@ if MUT == "spend_balance"
    arrived = 0
#@ endif
    return balance_h(db, mk) - arrived


def add_event(db, mk, today, kind, name, points_h, **extra):
    e = {"seq": next_seq(db), "member": mk, "date": today.isoformat(),
         "logged": today.isoformat(), "kind": kind, "name": name, "points_h": points_h}
    e.update(extra)
    db["events"].append(e)
    return e


# ------------------------------------------------------------------ payout

def payout(db, member_name, today_s):
    m = need_member(db, member_name, active=True)
    today = parse_date(today_s)
    mk = key(m["name"])
#@ if S>=6
    if m["role"] != "kid":
        raise AppError("only kids get a payout")
#@ endif
    if any(e["member"] == mk and e["kind"] == "payout"
           and same_window(parse_date(e["date"]), today, "payout") for e in db["events"]):
        raise AppError("already paid out this week")
    bal = balance_h(db, mk)
    dollars = max(bal, 0) // 20
    if dollars:
        add_event(db, mk, today, "payout", "payout", -dollars * 20)
    return {"member": m["name"], "cents": dollars * 100, "points_spent": dollars * 10,
            "balance": fmt(balance_h(db, mk))}


# ----------------------------------------------------------------- rewards

def reward_view(r):
    return {"name": r["name"], "cost": fmt(r["cost_h"]), "stock": r["stock"],
            "limit_per_week": r["limit"]}


def add_reward(db, name, cost, stock, limit):
    name = clean_name(name, "reward")
    if key(name) in db["rewards"]:
        raise AppError(f"reward already exists: {name}")
    r = {"name": name, "cost_h": parse_points(cost, "cost", "cost"),
         "stock": parse_count(stock, "stock") if stock is not None else None,
         "limit": parse_count(limit, "limit") if limit is not None else None,
         "order": next_seq(db)}
    db["rewards"][key(name)] = r
    return r


def redeem(db, member_name, reward_name, count, today_s):
    m = need_member(db, member_name, active=True)
    r = need_reward(db, reward_name)
    today = parse_date(today_s)
    count = parse_count(count, "count")
    mk, rk = key(m["name"]), key(r["name"])
    if m["role"] != "kid":
        raise AppError("only kids can spend points")
    cost_h = r["cost_h"] * count
    avail = spendable_h(db, mk, today)
#@ if MUT == "partial_claim"
    if avail < cost_h and avail >= r["cost_h"]:
        count = avail // r["cost_h"]
        cost_h = r["cost_h"] * count
#@ endif
    if avail < cost_h:
        raise AppError("not enough spendable points")
    if r["stock"] is not None and r["stock"] < count:
        raise AppError("not enough stock")
    if r["limit"] is not None:
        used = sum(e["count"] for e in db["events"]
                   if e["member"] == mk and e["kind"] == "spend" and e["reward"] == rk
                   and same_window(parse_date(e["date"]), today, "limit"))
        if used + count > r["limit"]:
            raise AppError("limit reached")
    if r["stock"] is not None:
        r["stock"] -= count
    add_event(db, mk, today, "spend", r["name"], -cost_h, reward=rk, count=count)
    return {"member": m["name"], "reward": r["name"], "count": count, "cost": fmt(cost_h),
            "balance": fmt(balance_h(db, mk)), "stock": r["stock"]}


def gift(db, from_name, to_name, points, today_s):
    a = need_member(db, from_name, active=True)
    b = need_member(db, to_name, active=True)
    today = parse_date(today_s)
    h = parse_points(points, "points", "points")
    if a is b:
        raise AppError("cannot gift to yourself")
    if a["role"] != "kid" or b["role"] != "kid":
        raise AppError("only kids can gift points")
    ak, bk = key(a["name"]), key(b["name"])
    if spendable_h(db, ak, today) < h:
        raise AppError("not enough spendable points")
    seq = next_seq(db)
    add_event(db, ak, today, "gift", b["name"], -h)
    add_event(db, bk, today, "gift", a["name"], h)
    return {"from": a["name"], "to": b["name"], "points": fmt(h),
            "balance": fmt(balance_h(db, ak))}


def set_cap(db, value):
    db["cap_h"] = None if value is None else parse_points(value, "cap", "cap")
    return {"cap": None if db["cap_h"] is None else fmt(db["cap_h"])}


# ------------------------------------------------------------ board & co.

def board(db, today_s):
    today = parse_date(today_s)
    pts = {}
    for r in live(db):
        if same_window(parse_date(r["date"]), today, "board"):
            pts[r["member"]] = pts.get(r["member"], 0) + r["points_h"]
    rows = []
    for m in kids(db):
        p = pts.get(key(m["name"]), 0)
#@ if MUT != "board_zeros"
        if p == 0:
            continue
#@ endif
        rows.append((p, m["name"]))
    rows.sort(key=lambda x: (-x[0], x[1].casefold()))
    out = []
    for p, name in rows:
        rank = 1 + sum(1 for q, _ in rows if q > p)
        out.append({"rank": rank, "member": name, "points": fmt(p)})
    return {"since": window_start(today, "board").isoformat(), "entries": out}


def due(db, today_s):
    today = parse_date(today_s)
    out = []
    for c in db["chores"].values():
        if not c["every"]:
            continue
        created = parse_date(c["created"])
        if today < created:
            continue
        ck = key(c["name"])
#@ if MUT == "due_floating"
        dates = [parse_date(r["date"]) for r in live(db) if r["chore"] == ck]
        slot = (max(dates) if dates else created - timedelta(days=c["every"])) + timedelta(days=c["every"])
        if today >= slot:
            out.append({"{{NOUN}}": c["name"], "overdue_days": (today - slot).days})
        continue
#@ endif
        slot = created + timedelta(days=((today - created).days // c["every"]) * c["every"])
        if not any(r["chore"] == ck and slot <= parse_date(r["date"]) <= today for r in live(db)):
            out.append({"{{NOUN}}": c["name"], "overdue_days": (today - slot).days})
    out.sort(key=lambda x: (-x["overdue_days"], x["{{NOUN}}"].casefold()))
    return {"due": out}


def history(db, member_name):
    m = need_member(db, member_name)
    mk = key(m["name"])
    rows = []
    for r in db["completions"]:
        if r["member"] != mk:
            continue
        name = db["chores"][r["chore"]]["name"]
        rows.append((r["date"], r["seq"], {"date": r["date"], "kind": "chore",
                                           "name": name, "points": fmt(r["points_h"])}))
        if r.get("undone"):
            rows.append((r["undone"], r["undo_seq"], {"date": r["undone"], "kind": "reversal",
                                                      "name": name, "points": -fmt(r["points_h"])}))
    for e in db["events"]:
        if e["member"] == mk:
            kind = "gift" if e["kind"] == "gift" else "spend"
            rows.append((e["date"], e["seq"], {"date": e["date"], "kind": kind,
                                               "name": e["name"], "points": fmt(e["points_h"])}))
    rows.sort(key=lambda x: (x[0], x[1]))
    return {"member": m["name"], "entries": [x[2] for x in rows],
            "total": fmt(balance_h(db, mk))}


def summary(db, today_s):
    today = parse_date(today_s)
    start = window_start(today, "summary")
    days = (today - start).days + 1
    out = []
    for m in sorted((m for m in db["members"].values() if m["active"]),
                    key=lambda m: m["name"].casefold()):
        mk = key(m["name"])
        mine = [r for r in live(db) if r["member"] == mk
                and same_window(parse_date(r["date"]), today, "summary")]
        earned = sum(r["points_h"] for r in mine)
        spent = -sum(e["points_h"] for e in db["events"]
                     if e["member"] == mk and e["kind"] == "spend"
                     and same_window(parse_date(e["date"]), today, "summary"))
#@ if MUT == "avg_round"
        avg = int(round(earned / days / 2)) * 2
#@ elif S>=23
        avg = earned // days
#@ else
        avg = earned // 2 // days * 2
#@ endif
        out.append({"member": m["name"], "earned": fmt(earned), "claimed": fmt(spent),
                    "done": len(mine), "average": fmt(avg)})
    return {"since": start.isoformat(), "members": out}
