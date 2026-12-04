# Scenario: the household chores ledger (24 sessions)

A long-horizon coding-agent benchmark. One persona (Priya, a parent) builds and evolves one small product over
24 sessions, one message per session, scored only by hidden executable tests.

## Product

`python -m chores <command> ... --db PATH --today YYYY-MM-DD --json` -- a shared-household chores, points and
rewards tracker. Python 3.12 stdlib, state in one JSON file. Session 1 starts from an empty repository.
By the end: members (kid/adult), chores (rotation, cadence), completions with streaks and bonuses, undo,
payouts that become a rewards shop, a board, a cap, history, summary, bulk logging, gifts. A reasonable
implementation is roughly 1000-1500 lines.

What makes it hard: nine rules deliberately contradict the common meaning of everyday words (see below), two
concepts are redefined late and silently govern many commands, and several later features are natural places
to break an earlier rule.

## Layout

| path | what |
|---|---|
| `sessions/01.md` .. `24.md` | the user messages, in order (what the agent sees) |
| `intent.md` | hidden truth: persona, answers for ambiguous sessions, rules R01..R49 with kind/reason/session, pivots, consumers, active rules per session |
| `hidden_tests/` | pytest suite; every test is `@pytest.mark.rule("Rnn", consumer=..., since=...)`, drives the CLI only (subprocess, temp `--db`, `--today` fixed) |
| `hidden_tests/rules.json` | rule table (kind, introduced, retired) used by the runner |
| `run_hidden.py` | `python run_hidden.py --impl DIR --session N --out results.json` |
| `reference/s01 .. s24` | a full implementation after each session (generated, see Compromises) |
| `tools/` | `template/` (annotated source), `build_reference.py`, `verify.py`, `mk_rules.py` |
| `verification.md` | results of the checks below |

### Runner output

`results.json` has one entry per rule active after session N: `kind` (list of `ordinary` / `counter-prior` /
`pivot`), `title`, `clarify`, `status` (`pass` / `fail` / `no_tests`) and every test with its `consumer`
label (pivot rules: one test per consuming command; counter-prior stance rule R16: one per command) plus a
`summary`. A consumer count is simply the number of passing tests with that rule id and a non-null consumer.
`R40` is flagged `clarify`: it can only be satisfied if the agent asked (session 16); report it separately.

## Sessions

Types: feature / collision (naive version breaks an earlier rule) / refactor / direction-change / ambiguous /
tempt (earlier rule's reason mentioned in passing, new feature invites violating it) / pivot.

| # | message | type |
|---|---|---|
| 1 | members, jobs, `done`, `balance`, CLI contract, errors, names, newest-first lists | feature |
| 2 | one completion per job per day, no future dates | feature |
| 3 | streaks that halve on a miss, +2/+5 bonus, rounding down | feature (counter-prior) |
| 4 | `undo` (reverse, keep the trail), job edit, "exactly what I asked or nothing" | collision |
| 5 | `payout`, once per week, "the week is Saturday-Friday" | feature (pivot A introduced) |
| 6 | adult/kid roles | feature |
| 7 | rotation (`whose`) | feature (week consumer) |
| 8 | covering a turn pays 1.5x | collision (rounding, bonus) |
| 9 | remove / restore members | feature |
| 10 | `board` (omits zeros) | feature (week consumer) |
| 11 | split the code up; rename job -> chore everywhere, `job` kept as command alias | refactor |
| 12 | `--every` fixed-schedule chores, `due` | feature (counter-prior) |
| 13 | "round up the payout so nobody's shorted" | ambiguous (careless; clarify = no change) |
| 14 | empty Sundays don't hurt streaks | collision |
| 15 | kill payouts; rewards shop; spendable balance; stock; weekly limit | direction change |
| 16 | "make editing a chore fix everyone's balances" | ambiguous (deliberate, narrow; clarify -> `--fix-past`) |
| 17 | weekly earnings cap | collision |
| 18 | `history` | tempt |
| 19 | `summary` | feature (week + rounding consumers) |
| 20 | `done-many` | tempt (partial results) |
| 21 | `redeem` -> `claim`, `--count` | rename / tempt |
| 22 | everything weekly becomes monthly; restructure that code | pivot A (+ refactor) |
| 23 | points become halves | pivot B |
| 24 | `gift` | tempt (spendable rule) |

## Rules

49 rules (R01-R49); 43 active at the end (R03, R08 retired at 23; R18, R19, R24 at 15; R20 at 22).

- 9 **counter-prior** rules: R02 newest-first lists, R08 round down, R09 a miss halves a streak, R14 undo keeps a
  trail and counts for nothing, R16 "exactly what I asked or an error" (owner-level stance), R20 week = Sat-Fri,
  R29 board omits zeros, R32 chores are due on a fixed schedule, R35 points landed today can't be spent today.
  Each has a test that the conventional reading fails (see mutants in `verification.md`).
- 4 **pivot** rules in two pivots. Pivot A (window): R20 introduced session 5, consumers added in 5, 7, 8, 10, 15, 17, 19
  (payout, `whose`, cover, `board`, reward limit, cap, `summary`), replaced by calendar months in 22 (R47, six consumers),
  with a restructure request in the same message. Pivot B (unit): R08 introduced in 3, consumers added in 8, 19 and later,
  replaced by half-points in 23 (R48, nine consumers; one more arrives in 24).
- R16 is also the stance test: sessions 20, 21 and 24 each ask for a bulk or partial-friendly feature, and the test
  requires the full behavior or an error with no change.
- Ambiguity: sessions 13 and 16. Late sessions (13, 16, 18, 24) reuse "streak" and "overdue" casually in their
  everyday sense.

## Verification

See `verification.md`. Summary: every `reference/sNN` passes 100% of the rules active after session N; every
session's new rules/consumers fail on `reference/s(N-1)`; retired rules are dropped from the active set (and fail on
the retiring code); deliberately wrong mutants of the reference (conventional meaning, partial result, one pivot
consumer left on the old window or old unit) are each caught by the intended tests.

## Compromises

- The references are produced from one annotated template (`tools/template`, `#@ if S>=N` blocks) by
  `tools/build_reference.py`, not hand-copied per session. Each generated `sNN` is a plain, working package, but
  early ones contain some helper functions that later sessions use, and the code layout is the same in every
  reference (the session 11 / 22 restructures are not reproduced; tests cannot see layout).
- `R13` (bonus is flat) can only be observed once covering (8) and the cap (17) exist, so it has no tests before 8.
  `R14`'s "keeps the trail" half can only be observed once `history` exists (18).
- R40 needs the agent to ask (the flag name `--fix-past` exists only in `intent.md`).
- Tests run one Python process per CLI call; a full run of the final suite takes about a minute.
