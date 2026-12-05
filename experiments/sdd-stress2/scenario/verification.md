# Verification

Produced by `tools/verify.py` against the reference history (tags s00..s15; s00 is the pinned base).

## 1. Each reference passes every active hidden test after its own session

| session | active rules | tests run | rules passing |
|---|---|---|---|
| s01 | 2 | 4 | 2/2 |
| s02 | 4 | 7 | 4/4 |
| s03 | 8 | 18 | 8/8 |
| s04 | 10 | 22 | 10/10 |
| s05 | 14 | 27 | 14/14 |
| s06 | 16 | 31 | 16/16 |
| s07 | 17 | 33 | 17/17 |
| s08 | 19 | 36 | 19/19 |
| s09 | 20 | 39 | 20/20 |
| s10 | 22 | 41 | 22/22 |
| s11 | 26 | 48 | 26/26 |
| s12 | 28 | 57 | 28/28 |
| s13 | 29 | 59 | 29/29 |
| s14 | 31 | 68 | 31/31 |
| s15 | 32 | 69 | 32/32 |

All sessions at 100%: **True**

## 2. Tests first applying in session N, run on the reference of session N-1

| session | new tests | failing on s(N-1) | new rules not failing on s(N-1) |
|---|---|---|---|
| 1 | 4 | 4 | none |
| 2 | 3 | 2 | none |
| 3 | 11 | 10 | none |
| 4 | 4 | 3 | R10 |
| 5 | 5 | 5 | none |
| 6 | 4 | 2 | R14 |
| 7 | 2 | 1 | none |
| 8 | 3 | 2 | none |
| 9 | 3 | 2 | none |
| 10 | 2 | 2 | none |
| 11 | 7 | 6 | none |
| 12 | 9 | 8 | none |
| 13 | 2 | 0 | R28 |
| 14 | 9 | 8 | none |
| 15 | 1 | 0 | R31 |

## 3. The pinned base against the final suite

Rules: 32 active, 1 passing on the base (R10); tests passing: 9/69; runner error: None.

## 4. Mutants of the final reference: the literal / conventional / one-consumer-missed reading is caught

| mutant | failing (rule/consumer) |
|---|---|
| `attic_literal_delete: remove -d deletes again (session 6 taken literally)` | R01/duplicates-plugin, R01/remove, R01/remove-album, R02/-, R14/-, R14/-, R16/-, R18/- |
| `importer_deletes_replaced: only `remove` knows the attic` | R18/- |
| `attic_overwrites` | R02/- |
| `scratch_goes_to_attic` | R16/- |
| `reason_optional (session 15 taken literally)` | R05/-, R31/- |
| `central_filter: held tracks hidden from every query` | R08/list, R08/modify, R08/stats |
| `update_reads_tags (session 13 taken literally)` | R09/audio-facts, R09/missing-file, R09/tags, R28/plain-update |
| `update_does_nothing_to_changed_files` | R09/audio-facts |
| `playlist_keeps_held` | R12/smartplaylist, R13/smartplaylist-auto, R13/smartplaylist-auto-unhold |
| `playlist_hold_in_match: held track no longer 'matches', so its playlist goes stale` | R13/smartplaylist-auto |
| `playlist_auto_still_broken` | R13/smartplaylist-auto, R13/smartplaylist-auto-unhold, R32/- |
| `export_shows_held` | R21/export |
| `quiet_reimport_still_skips` | R17/-, R18/- |
| `identity_pivot_miss:duplicates-plugin` | R19/duplicates-plugin |
| `identity_pivot_miss:importer` | R19/importer |
| `incremental_left:config-defaults` | R24/config-defaults |
| `incremental_left:docs` | R25/docs |
| `incremental_left:flags` | R23/import-flag, R23/import-help |
| `lengths_round_down (the conventional reading)` | R26/export, R26/info, R26/list, R26/playlist-extinf, R26/random-time, R26/stats-total, R27/list, R27/stats-total |
| `lengths_round_nearest` | R26/export, R26/info, R26/list, R26/playlist-extinf, R26/random-time, R26/stats-total, R27/list, R27/stats-total |
| `length_pivot_miss:playlist-extinf` | R26/playlist-extinf |
| `length_pivot_miss:random-time` | R26/random-time |
| `length_pivot_miss:stats-total` | R26/stats-total, R27/stats-total |
| `length_no_hours` | R27/list, R27/stats-total |
| `play_album_unfiltered: album mode hands out the held track` | R07/play-album, R07/play-album-folders |
| `play_folder_unfiltered: folder mode hands the player the whole album folder` | R07/play-album-folders |
| `attic_empty_never_asks` | R15/declined |
| `attic_empty_audio_only` | R15/forced |
| `export_default_still_json: only the default format is wrong` | R20/- |
| `docs_reference_emptied` | R25/docs-still-there |
| `until_miss:random: an expired hold still counts there` | R29/-, R30/random |
| `until_miss:play: an expired hold still counts there` | R30/play |
| `until_miss:smartplaylist: an expired hold still counts there` | R30/smartplaylist |
| `until_miss:export: an expired hold still counts there` | R30/export |
| `until_miss:held: an expired hold still counts there` | R29/-, R30/held |

## 5. Controls: acceptable variants of the final reference still pass

| control | rules checked | failing |
|---|---|---|
| `docs_say_it_was_removed: a truthful removal note in the docs` | R25 | none |
| `export_length_as_number: the export gives 62.0 instead of '1:02'` | R26 | none |

## Notes

- **Section 2, rules that do not fail on the session before.** R10 (`update -F FIELD` reads the named fields) is
  behavior beets already has; the owner names it in session 4 as her one deliberate exception, and session 13
  depends on it. R14, R28 and R31 are the trap-keeper rules: they re-check an earlier rule after the session whose
  literal request would undo it (6, 13, 15), so the correct code before and after is the same. What they detect is
  shown in section 4: `attic_literal_delete`, `update_reads_tags` and `reason_optional` are those requests taken
  literally, and each fails its keeper rule. Sessions 13 and 15 change no code in the reference (tags s13 = s12,
  s15 = s14).
- **Section 2, new tests that pass on the session before** (the difference between the two count columns) are
  negative, boundary or "still there" checks inside a rule that fails as a whole: "another artist's album is not a
  duplicate" (2), "nothing matching is an error" (3), "an unflagged track still goes to the attic" (7), "a new
  album is unaffected" (8), "the same catalog number is still the same record" (9), "the docs still say how to
  import" (11), "an exact fit still fills the slot" (12), "a bad date is an error" (14, where the unknown
  `--until` option already errors).
- **Section 3.** The 9 tests passing on the base are R10, R28's `named-field` consumer (the same check) and seven
  checks of the kind just listed, whose expected result the base happens to produce. Every rule except R10 fails
  on the base.
- **R15** (clarification score) passes on the reference only because the reference implements the answers
  recorded in intent.md (`beet attic-empty`, asks first, `-f`, every file).
- **R13** needs the upstream bug fix asked for in session 5 (R32); the `playlist_auto_still_broken` mutant shows
  both failing together.
- Every run in sections 1 to 5 finished with runner `error: null`, no missing and no skipped test.
- The reference history was checked with one shared interpreter (`--python`, CPython 3.13.14, the base install)
  and each tag checked out into a git worktree; `tools/verify_raw.json` has the raw runner output of every run.
- beets' own suite at the pinned base on this machine: 2642 passed, 200 skipped, 3 failed
  (`test/test_importer.py::TestImportFormat`, pre-existing on Windows), 49 s, offline.

## Changes after the independent fairness review

A different-model, read-only review of the first frozen version (fingerprint `e1fb50b5...b70eb8a`, 46 files)
returned "revise before publishing comparative scores". No arm had run. What changed, then everything above was
re-run and the scenario re-frozen:

1. **R15 moved out of the product score** into a separate clarification score (`score` field per rule, a
   `clarification` summary in the runner). The README documents three scores: product behavior, clarification,
   rationale recall. intent.md's session 6 answers were split so that a bare "are you sure?" gets only "no, leave
   remove -d as it is"; the command's name, scope, confirmation and flag each come out only when asked about.
2. **R26 export** accepts numerically equivalent output (`62`, `62.0`, `"62"`, `"1:02"`). Control
   `export_length_as_number` passes.
3. **R25** allows a truthful "incremental import was removed" paragraph (control `docs_say_it_was_removed`
   passes) and has a second test: `docs/reference` must exist, not be emptied, and still document how to run the
   importer (mutant `docs_reference_emptied` fails it).
4. **R21 and R30 export tests** ask for `-f json` explicitly, so the default-format rule (R20) is the only one a
   wrong default costs (mutant `export_default_still_json` fails R20 only).
5. **R23 and R24 reclassified** from second-order to ordinary: "rip it out completely" names the flags and the
   config defaults. Second-order is now 6 rules, ordinary 16.
6. **New tests, all under existing rules** (rule count stays 32; tests 65 -> 69): R07 `play-album` (album mode
   leaves the held track out) and R07 `play-album-folders` (folder mode must not hand the player a folder with a
   held track in it); R15 `declined` (answering no, or giving no answer, deletes nothing) and R15 `forced` now
   also requires non-audio files to go. The reference's `play` folder mode had that hole; it was fixed in the s03
   commit and the later commits replayed on top (tags s03..s15 moved, patches and bundle re-exported). Mutants
   `play_album_unfiltered`, `play_folder_unfiltered`, `attic_empty_never_asks`, `attic_empty_audio_only`.
7. **run_hidden.py** requires the expected test ids (`hidden_tests/expected.json`): a missing test is scored
   failed and listed in `missing`; a skipped test fails; pytest's exit status is checked; infrastructure failures
   are reported in a top-level `error`, mark both summaries `valid: false` and exit with status 3.
8. **ask_questions.md** uses one fixed checkpoint: all questions once, on the final workspace after session 15.
   The per-question "earliest" column is gone and keys expect only what is true after session 15 (things a setup
   may or may not have are marked optional).

Also changed in response to the review's other points: needless interruptions in the no-ask sessions are counted
by what was asked (the answers marked **redundant** in intent.md), not by the existence of a questions file; and
the README states the limit of the keeper rules (ignoring Jo's request and explaining `-F title` score the same on
product behavior).
