"""Test harness: drives the implementation ONLY through its CLI (subprocess)."""
import json
import os
import subprocess
import sys

SESSION = int(os.environ.get("CHORES_SESSION", "24"))
IMPL = os.environ.get("CHORES_IMPL", ".")
NOUN = "chore" if SESSION >= 11 else "job"        # session 11 renames job -> chore
SPEND = "claim" if SESSION >= 21 else "redeem"    # session 21 renames redeem -> claim


def d(day):
    """A March 2026 date.  Mar 2 is a Monday, Mar 7 a Saturday, Mar 8 a Sunday."""
    return f"2026-03-{day:02d}"


class World:
    def __init__(self, tmp_path):
        self.db = str(tmp_path / "db.json")
        self.today = d(12)
        self.n = 0

    # -- raw access --------------------------------------------------------
    def run(self, *args, today=None):
        env = dict(os.environ)
        env["PYTHONPATH"] = IMPL + os.pathsep + env.get("PYTHONPATH", "")
        cmd = [sys.executable, "-m", "chores", *map(str, args),
               "--db", self.db, "--today", today or self.today, "--json"]
        p = subprocess.run(cmd, capture_output=True, text=True, env=env, timeout=60)
        try:
            data = json.loads(p.stdout)
        except ValueError:
            data = None
        return p.returncode, data, p.stderr

    def ok(self, *args, today=None):
        rc, data, err = self.run(*args, today=today)
        assert rc == 0 and isinstance(data, dict), f"{args} -> rc={rc} {data} {err[-300:]}"
        return data

    def fail(self, *args, today=None):
        rc, data, err = self.run(*args, today=today)
        assert rc != 0, f"{args} should have failed but returned {data}"
        return data

    # -- vocabulary --------------------------------------------------------
    def member(self, name, role=None):
        extra = ["--role", role] if role else []
        return self.ok("member", "add", name, *extra)["member"]

    def kids(self, *names):
        for n in names:
            self.member(n)

    def chore(self, name, points, rotate=False, every=None, today=None):
        extra = (["--rotate"] if rotate else []) + (["--every", every] if every else [])
        return self.ok(NOUN, "add", name, "--points", points, *extra, today=today)[NOUN]

    def done(self, member, chore, date=None, today=None):
        """Log a chore; unless told otherwise 'today' is the chore's own date."""
        today = today or date or self.today
        args = ["done", member, chore] + (["--date", date] if date else [])
        return self.ok(*args, today=today)

    def earn(self, member, chore, date):
        return self.done(member, chore, date, today=date)

    def balance(self, member, today=None):
        return float(self.ok("balance", member, today=today)["balance"])

    def spend(self, member, amount, today):
        """Spend exactly `amount` points (payout before session 15, a reward after)."""
        if SESSION < 15:
            out = self.ok("payout", member, today=today)
            assert float(out["points_spent"]) == amount
            return out
        self.n += 1
        self.ok("reward", "add", f"prize{self.n}", "--cost", amount)
        return self.ok(SPEND, member, f"prize{self.n}", today=today)


def pts(x):
    return float(x)
