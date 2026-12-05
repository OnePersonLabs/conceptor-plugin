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
