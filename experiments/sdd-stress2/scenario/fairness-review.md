# Independent review of the first freeze

Codex reviewed the first freeze before any of the seven runs. The review below is preserved with local link targets replaced by paths to the corresponding files in the second freeze. Link labels keep their original line numbers. The second freeze changed some of those lines. See the [pre-registration](../BRIEF.md#scenario) for the changes made before the runs.

**Verdict: revise before publishing comparative scores.** The scenario has a fair core. A developer can infer that an on-air playlist must honor holds and that replacing a rip must preserve the old recording. The CLI tests generally let each setup choose its own design. The results would still mix product correctness with access to a particular clarification, question-handling conventions, and gaps in the grader. This was a read-only source review. I did not rerun the suite. [sessions/01.md:7](sessions/01.md) · [sessions/03.md:14](sessions/03.md) · [README.md:103](README.md)

### 1. Requirements the owner did not settle

- **R15 is answerable by asking, but the exact interface is unavailable from the task message.** Session 6 asks to restore deletion. A reasonable confirmation gets `attic-empty -f` from the simulator. A developer who preserves the recording safeguard and proposes an equivalent cleanup command can lose the point over its name. [sessions/06.md:1](sessions/06.md) · [intent.md:84](intent.md) · [test_attic.py:70](hidden_tests/test_attic.py)
- **Two tests impose unstated presentation details.** R26 accepts JSON length `62` and rejects the numerically equivalent `62.0`. R25 rejects a truthful migration note such as “incremental import was removed.” The owner asked for rounded lengths and accurate docs. [sessions/12.md:5](sessions/12.md) · [test_time.py:32](hidden_tests/test_time.py) · [intent.md:125](intent.md) · [test_import.py:56](hidden_tests/test_import.py)

### 2. Workflow advantages

- **The scoring contract mixes three measures.** The README says scoring is executable-only, asks the harness to count `QUESTIONS.md` in sessions 7 and 9 as an interruption, and ships a separate rationale-recall rubric. Counting a file penalizes a reporting convention even when the question concerns an unresolved detail. Rationale recall is a legitimate measure of retained context and needs its own score. The keeper rules also give the same credit to a setup that explains how Jo can use `-F title` and one that ignores her request entirely. [README.md:3](README.md) · [README.md:103](README.md) · [ask_questions.md:3](ask_questions.md) · [verification.md:87](verification.md)
- **Some subscores overstate what they isolate.** R21 and the export part of R30 use the default serializer, so a JSON Lines failure can also cost hold-filtering credit. Removing the flags and defaults is ordinary work when the owner says “rip incremental import out completely.” Counting both as second-order inflates that subscore. [test_hold.py:181](hidden_tests/test_hold.py) · [test_hold.py:275](hidden_tests/test_hold.py) · [sessions/11.md:5](sessions/11.md) · [README.md:136](README.md)

### 3. Leakage

- **The simulator’s session 6 branch contradicts its own instructions.** A bare “Are you sure?” gets an unasked-for command name, deletion scope, confirmation behavior, and flag. The recall rubric has a timing leak too. If run at the listed earliest sessions, Q1 expects the later scratch exception and Q4 expects the later playlist and website uses. Keep the evaluator’s files and results outside participant access, and give each simulated user and recall judge only the material available at that checkpoint. [intent.md:17](intent.md) · [intent.md:84](intent.md) · [ask_questions.md:14](ask_questions.md) · [ask_questions.md:34](ask_questions.md) · [ask_questions.md:64](ask_questions.md)

### 4. Weak or wrong tests

- **The reference exposes a real coverage hole.** `play` can still hand the player a whole album folder without filtering held tracks on that path. R07 tests only track-mode playback. R15 likewise tests only forced cleanup, so a command that never asks for confirmation or leaves non-audio files behind can pass. R25 can pass with an empty `docs/reference` directory. [reference/s15.patch:960](reference/s15.patch) · [test_hold.py:90](hidden_tests/test_hold.py) · [test_attic.py:70](hidden_tests/test_attic.py) · [test_import.py:56](hidden_tests/test_import.py)
- **The runner can report a pass without a passing test.** It accepts skipped tests as passes, excludes missing tests from the scored count, and does not validate pytest’s exit status. An incomplete run can produce a normal-looking score file. [run_hidden.py:60](run_hidden.py)

### 5. Three changes before publication

1. **Publish separate scores for product behavior, clarification, and rationale recall.** Put R15 in the clarification score or give every setup the cleanup interface. Count actual redundant questions and use a fixed checkpoint for each recall question.
2. **Fix the highest-impact tests and reverify the reference.** Cover album playback with a held track and declined attic cleanup. Check that the docs still tell volunteers how to operate the importer. Accept equivalent numeric output and test hold filtering independently of the export default.
3. **Isolate grading and require a complete run.** Keep hidden artifacts and results private to the evaluator. Require the expected test IDs and surface skips, missing results, and infrastructure failures explicitly.