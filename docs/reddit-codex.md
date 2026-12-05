# I built Conceptor so Codex and Claude Code can rethink a project from scratch and rebuild just the parts that need it

![Conceptor for Claude Code and Codex. Your ideas are the project. The code is one implementation. As you talk, your agent links the ideas and reasons in your repo to the code and tests that depend on them. A fresh agent can reconstruct what your software ought to be independently of its current state.](reddit-projection.png)

I built [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) for Claude Code and Codex. [See one change from idea to code](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/reddit-design.png) or [try it in your repo](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/TRY_IT.md). Free, MIT.

**[Here are the results](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/reddit-conflict.png)** of two tests I ran with Claude Code.

* **Conflict.** Would Claude notice that a new request broke a rule from 12 sessions ago? I [replayed that one request five times](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress#the-session-16-trap) per workflow.
* **Reasons and cost.** On a [51,000-line app](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md), could fresh chats explain why we made 13 decisions? Sonnet graded the answers. Cost is the estimated API price for the 15 coding sessions on that app, one run per workflow.

| Workflow | Conflict | Reasons | Cost |
| --- | --- | --- | --- |
| **Conceptor** | 5/5 | 13/13 | $23.54 |
| Spec Kit | 5/5 | 12/13 | $44.54 |
| OpenSpec | 0/5 | 12/13 | $31.89 |
| Superpowers | 0/5 | 10/13 | $34.46 |
| Decisions file | Untested | 11/13 | $19.05 |
| Saved messages | 0/5 | 13/13 | $18.20 |
| Plain Claude | 0/5 | 5/13 | $16.28 |

On the larger app, a plain decisions file Claude maintained tied Conceptor and Spec Kit on the corrected final checks. All three passed 67/67.

[All 105 sessions on that app](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md) · [Run the tests and check my scoring](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/docs/reddit-first-comment.md) · [50-second example (MP4)](https://raw.githubusercontent.com/OnePersonLabs/conceptor-plugin/main/docs/reddit-film.mp4)
