# I built Conceptor so Claude Code and Codex can reconstruct what your software ought to be, even when the code, tests and docs all agree on the same mistake

[Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) is a free, MIT-licensed plugin I built for Claude Code and Codex.

**Your ideas are the project. The code is one implementation.**

Keep working in your existing repo. As you talk, your agent keeps your words and your reasons in plain Markdown. It links related ideas to each other and to the code and tests that depend on them.

Months later, a fresh agent can reconstruct **what your software ought to be**, independently of what it's become. It can rethink the whole design with the benefit of hindsight and [rebuild just the parts that need it](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/reddit-design.png).

**[I ran two comparisons with Claude Code.](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/reddit-conflict.png)**

* Would it catch a conflict with a rule from 12 sessions ago? I [replayed the same request five times](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress#the-session-16-trap) per workflow.
* Could a fresh chat explain why we made 13 decisions? I [tested that on a 51,000-line app](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md). Sonnet graded the reasons. Cost is the estimated API price for the 15 coding sessions on that app, one run per workflow.

| Workflow | Caught conflict | Reasons | Cost |
| --- | --- | --- | --- |
| **Conceptor** | **5/5** | **13/13** | **$23.54** |
| Spec Kit | 5/5 | 12/13 | $44.54 |
| OpenSpec | 0/5 | 12/13 | $31.89 |
| Superpowers | 0/5 | 10/13 | $34.46 |
| Decisions file | Untested | 11/13 | $19.05 |
| Saved messages | 0/5 | 13/13 | $18.20 |
| Plain Claude | 0/5 | 5/13 | $16.28 |

The agent-maintained decisions file also tied Conceptor and Spec Kit on the larger app's corrected final checks. All three passed 67/67.

[105 sessions, code and scoring](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md) · [Run the tests without a model](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay) · [Watch a 50-second example](https://raw.githubusercontent.com/OnePersonLabs/conceptor-plugin/main/docs/reddit-film.mp4) · [Try it](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md)
