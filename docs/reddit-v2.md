# I got tired of Claude Code and Codex burning $40 fixing tests that yesterday's agent wrote for its own bad guess. So I built an open-source plugin that traces code and tests back to decisions in your chats, and maps which files and tests a design change makes obsolete before editing

![What Conceptor shows before your agent edits a single file](reddit-strike.png)

On Monday, your coding agent makes a bad architectural guess. Before the turn ends, it writes the code, writes six unit tests locking that guess in place, and documents it. On Tuesday, a fresh Claude Code or Codex session wakes up and sees three witnesses agreeing that trees belong in the middle of the highway. Ask for a fundamental design change six weeks later and watch it burn $40 rewriting the same doomed adapter fifty times to keep Monday's mistake passing.

I built [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin) (my own plugin for Claude Code, Codex, and Antigravity -- free, MIT) after hitting that wall with Spec Kit, OpenSpec, GSD, and plan-file workflows.

Spec tools assume the missing piece is more Markdown. That just squeezes the tedium balloon: you become the unpaid night watchman of 40,000 words of specs, and you are still the one typing "by the way, changing this means that whole exporter over there can die, and didn't we decide the opposite back in October?"

You never write YAML or maintain concept links by hand. You talk in chat like normal. As you make calls or change your mind, Conceptor saves your verbatim dated words, keeps brainstorms (`candidate`) separate from settled choices (`accepted`), and links each promise to the code paths and tests that enforce it.

Code, tests, docs, and prose specs are all flat translations of what you meant. Once an agent edits all four, they drift together. Conceptor keeps the relational model above them and puts it to work in four ways:

1. **Repo provenance scan (`conceptor xray`):** Point it at an existing repo plus git history and opt-in local Claude Code or Codex session logs. Normal helpers stay clean because they are reachable in the callgraph from live features. What gets flagged as **Barnacles** are dead subsystems kept alive only because their own unit tests still import them, plus retired residue and unanchored orphan modules.

2. **Pre-edit blast-radius plan (`conceptor strike --preview`):** Before the agent edits a byte, it traces which files, flags, and orphaned tests lost their sole reason to exist (so the agent deletes them on turn 1), which surviving promises must move to a new endpoint, and which earlier DB, cost, or latency assumptions (`reopen_when`) your new idea breaks before integration code exists.

3. **Zero-token negative boundaries and parallel worktree diffing (`conceptor check` / `conceptor diff`):** Unit tests check inputs against outputs; they will not stop an agent from wiring `challenge-scores` into `ability-estimator` six months later. Conceptor checks negative boundaries (`forbids` / `blind_to`) and poisoned synonyms (like banning `drill` in an ungraded practice app before it steers the agent into pass/fail grading) across direct and transitive imports in milliseconds at zero tokens. When two parallel git worktrees both pass CI with zero merge conflicts, `conceptor diff` intersects the promises each branch moved to catch silent collisions, and reduces an 80-file refactor review to a 3-line Meaning Diff (`0 relations moved` = pure code cleanup).

4. **Compact active slice (`conceptor slice`):** Instead of dumping 40,000 words of spec prose into every prompt, hooks inject only the 1--2 hop neighborhood and global premise tripwires relevant to the touched files. `conceptor studio` opens a local graph view to inspect witnesses and preview blast waves visually.

## Receipts you can [run without an API key](https://github.com/OnePersonLabs/conceptor-plugin/tree/main/experiments/sdd-stress2/replay)

On a 51,000-line Python app (`beets`) adapted across 15 sessions for a radio station, held tracks were visible to staff while hidden from a public website export. Two fresh Codex sessions inherited Claude's `.conceptor/` store and got pivots that never mentioned holds:

- *"Replace the export with live search."* Codex deleted the export and its format tests, then carried hold-privacy and expiry onto live search.
- *"Scrap the website."* Codex noticed the export's only public audience was gone and asked unprompted whether staff should get held tracks back in the export.

In a separate 24-session build with 5 replays of an unmarked reversal 12 sessions after a rule was set, Conceptor caught the conflict 5/5 times where OpenSpec (which held the rule inside its merged spec), Superpowers, and plain Claude built straight over it 0/5 times. Conceptor stored 12,073 words on disk (including verbatim quotes, projecting under 3,000 tokens per turn) vs. Spec Kit's 40,722 words at roughly half the build token cost ($23.54 vs. $44.54).

## Addressing the obvious pushback

*"Why not a single `DECISIONS.md` file?"* We tested an agent-maintained decisions file on the 15-session `beets` build; at 3,651 words it tied on final checks ($19.05) because the agent reread the whole file every turn. Flat logs hit a wall once history outgrows full-file attention, when two green worktrees collide across a negative boundary, or when retiring one feature orphans 3,000 lines of code and 10 tests that share zero search terms with your prompt.

*"You wrote the benchmark."* Scenario files and grading were fingerprinted before the run (Spec Kit also passed 5/5 on the reversal trap), and [all 105 session transcripts, failed predictions, and scoring corrections](https://github.com/OnePersonLabs/conceptor-plugin/blob/main/experiments/sdd-stress2/comparison.md) are in the repo. Multi-month churn benchmarks on the v2.0 `xray` / `strike` / `diff` engine are next.

What is the biggest subsystem sitting in your codebase right now that an agent invented on its own and refuses to let you delete?
