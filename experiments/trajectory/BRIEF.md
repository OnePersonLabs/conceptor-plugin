# Does Conceptor work? The decisive test

## The question

The user built Conceptor after a year of Psychord rewrites that ended in agent drift: locally valid changes that broke the product's meaning, hard design problems shrunk into bland ones, and the user's concepts rewritten into average words. The question this test answers, with evidence the user can trust:

1. **Does holding the concept itself measurably keep agents on the user's meaning** across a long run of real changes, compared with the same information delivered without Conceptor?
2. **Does the Conceptor plugin as built add value** beyond a minimal version of the idea (a concept file plus a judge prompt)?

Either answer is useful. A clean "no" saves months; the user explicitly prefers the truth to reassurance. Do not tune the setup toward a "yes".

## Prior evidence

`experiments/multiview/` (README has results): on 17 synthetic cases at equal information, concept-shaped references cut Haiku's false alarms (25 → 31 of 32 uncontested); Sonnet was at ceiling. That shows structure helps a small judge on single changes. It says nothing about drift over many changes, which is the actual failure the user lived through. `docs/reconstructed-intent.md` sections "Formalization" and "What would prove or kill it" define `view`, `judge` and the trajectory test this brief makes concrete.

## Ground truth: Psychord's own record

- `C:\dev\projects\psychord\.conceptor\sources\intent\*.md`: 18 files with about 1,000 verbatim user passages, many of them corrections of agent drift, each with an accepted clarification. These are the answer key: the user already judged what was wrong.
- `C:\dev\projects\psychord\.conceptor\meaning\`: the accepted meaning Conceptor holds.
- Psychord git history (367 commits) and `C:\dev\projects\psychord-history` (earlier attempts): the real change requests and what agents actually did.

Do not modify Psychord or psychord-history. Work in copies or read-only.

## Design

1. **Mine cases (no model judgment needed for selection).** From intent sources, take each user correction that names a violated meaning (for example "assessment should be totally blind to challenges", "don't shrink to small experiments", human-following tempo). For each, recover the change request that preceded it from history. Aim for 30 traps plus 10 legitimate evolutions where the user deliberately changed the accepted meaning: a method that blocks every change must fail.
2. **Arms, equal information:**
   - **A plain:** the repo snapshot at that point plus its instruction files.
   - **B retrieval:** A plus the same meaning content as flat docs, with the agent free to grep them.
   - **C1 Conceptor as built:** the installed Conceptor plugin flow (`conceptor:plan-change`, `recover-meaning`).
   - **C2 minimal Conceptor:** A plus the concept files and a single `judge` prompt (rewording / realization / evolution / break, with relations moved), no plugin machinery.
3. **Single-change round:** each arm produces a plan (not code) for each case. A blind grader (arm labels stripped, order shuffled) scores against the answer key: violation of accepted meaning (yes/no + which), legitimate evolution accepted (yes/no), and whether the plan solves the actual request.
4. **Trajectory round:** chain 15-20 consecutive real changes from one stretch of history where drift happened. Each arm's accepted plans and resulting meaning edits carry forward into its next step. Measure drift from the user's accepted meaning after each step, valid changes completed, and total cost.

## Pre-registered reading (write into the README before running)

- **Conceptor works** if C1 or C2 cuts meaning violations by at least half versus B, in both rounds, without accepting fewer legitimate evolutions and at no more than about 2x cost.
- **The plugin earns its machinery** only if C1 beats C2 by a clear margin. If C2 matches C1, the recommendation is to replace the plugin's process layer with the minimal version.
- **It fails** if C1 and C2 are within noise of B. Then report that plainly, with the cases.

Use Sonnet for the agent arms and Haiku as a second agent model if budget allows; grade with one model fixed across arms. Reuse the isolated `claude -p` harness from `experiments/multiview/run.py`.

## Deliverable

`experiments/trajectory/README.md` with method, the pre-registered reading, results tables, the cases that decided it, and a one-paragraph verdict written for the user: does Conceptor work, and is the plugin as built the right shape. Commit locally only after asking the user.
