# Check the results without calling a model

These commands run the saved code on the original tests, compare individual outcomes with the recorded scores and exercise the two later changes. They cost no model tokens. Repeating the agent conversations would be a different experiment.

Run from the root of a checkout of [Conceptor](https://github.com/OnePersonLabs/conceptor-plugin). Use Git and [uv](https://docs.astral.sh/uv/getting-started/installation/). The executable checks download Python dependencies and fetch the public [beets 2.14.1 source](https://github.com/beetbox/beets/commit/00724b78377d06151ac6c672f3b2ba23b2688bfa). They execute code from the experiment. Use a disposable environment if you normally isolate unfamiliar code. We tested the public commands on Windows with Python 3.13.17 and pytest 9.2.0. The commands pin beets and select Python 3.13. Other dependencies resolve at install time and can change.

**Verification on December 5, 2026.** Using the public upstream and a fresh dependency environment, all 483 individual outcomes matched the original session 15 results. That counts failures as matches when they failed both times. The separate four-track check passed on the original station and both follow-ups. We did not regenerate the implementations or rescore answers with a model.

## Check the chart totals

```sh
python experiments/sdd-stress2/replay/recount.py
```

This quick check needs only Python 3 and Git. It totals the saved outcomes, judge scores, questions and reported costs. It extracts each workflow's final Markdown from the patches and counts the words. Compare the output with the [full table and scoring decisions](../comparison.md). For the live four-track example, [skip to the station check](#run-the-radio-station-follow-up).

## Run the original tests on the seven builds

```sh
uv run --no-project --python 3.13 --with "beets[web]==2.14.1" --with pytest python -B experiments/sdd-stress2/replay/check_builds.py --jobs 4
```

The runner fetches the base once, prepares seven temporary trees, applies each final patch and runs the [original grader](../scenario/run_hidden.py) at session 15. Expect 67 product outcomes and two clarification outcomes per build. A match means every pass **and failure** agrees with that build's original report. All seven failed the two clarification checks. The published adjustment for one faulty documentation check is separate. See [why](../comparison.md#did-you-change-the-scoring-afterwards).

Use `--arm C` to try just Conceptor, omit `--jobs 4` to run one build at a time, or add `--source PATH` for a local Git repository containing the base commit. These checks launch the real CLI many times. A missing test, infrastructure error or changed result makes the command fail.

| Arm | Finished code, tests and project records | Raw product passes |
|---|---|---:|
| C | [Conceptor](station.patch) | 67 |
| S | [Spec Kit](spec-kit.patch) | 66 |
| O | [OpenSpec](openspec.patch) | 62 |
| P | [Superpowers](superpowers.patch) | 62 |
| D | [Single decisions file and its standing instruction](decisions-file.patch) | 66 |
| B | [Saved messages](messages.patch) | 63 |
| A | [Plain Claude Code](plain.patch) | 65 |

The seven `.patch` files in the table are Git diffs from the same upstream commit. The two `session-11-*.diff` files show [one refactor](../comparison.md#inspect-a-refactor-side-by-side) relative to each agent’s earlier work. The Spec Kit and OpenSpec diffs omit workflow installation and configuration files. We compared the applied trees to the retained final snapshots. The application, tests and counted records match. To inspect a version in your own clean disposable checkout at the pinned commit, run `git apply /path/to/its.patch`. The [beets license](BEETS-LICENSE) applies to upstream material.

## Check the test suite itself

```sh
python experiments/sdd-stress2/scenario/tools/fingerprint.py
```

Compare the hash and file count with the [plan committed before the pilot](https://github.com/OnePersonLabs/conceptor-plugin/blob/88471706746a148520ddefa854ea5b4280bc0632/experiments/sdd-stress2/BRIEF.md). The [scenario](../scenario/README.md) includes the original requests, tests, grading keys and the scenario author's reference implementation. Those reference patches are separate from the seven agent builds above.

## Run the radio station follow-up

Run the finished station and both follow-up versions against a four-track library. The check calls the real beets CLI and Flask routes on the saved code. It uses synthetic audio and runs without a model.

```sh
uv run --no-project --python 3.13 --with 'beets[web]==2.14.1' python -B experiments/sdd-stress2/replay/check_station.py
```

The script applies [the finished station patch](station.patch), then checks the [live search](live-search.patch) and [staff export](retired-site.patch) changes separately. It creates and removes a temporary checkout and library. Use `--source PATH` to fetch the base commit from a local beets checkout.

| What ran | January 15, 2027 | January 16, 2027 |
|---|---|---|
| Original `beet export -l` | Expired, Open | Expired, Open, ThroughToday |
| Replacement `GET /search?q=wLs` | Expired, Open | Expired, Open, ThroughToday |
| `beet export -l` after replacing it with search | Unknown command | Unknown command |
| Staff export after closing the website | All four tracks | All four tracks |
| Existing `GET /item/` in all three versions | Expired, Open | Expired, Open, ThroughToday |
| `beet held` in all three versions | Indefinite, ThroughToday | Indefinite |

`ThroughToday` is held through January 15. `Indefinite` has no end date. The check also confirms that the librarian's listing keeps all four tracks, the staff export retains the hold reasons, and search returns the requested fields. It prints `All station checks passed.` on success or exits nonzero on a difference.

These checks reproduce the behavior of the saved implementations. Read the prompts, replies, and comparison limits in the [follow-up report](../two-futures.md).
