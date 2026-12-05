# Do real concept titles help an agent find the right records?

On 17 Psychord requests, the reader with titles found a useful record among its first three choices on the same 12 requests as the reader given filenames alone. Titles changed the order. Searching inside records found useful passages on four more requests, including a rule filed under musical time about correcting a note already sounding.

**Use titles when a quick overview helps. Search the substance before ruling anything out.** A title can point you to the right neighborhood without naming the reason a change matters.

## What each reader could see

Four separate Codex agents received the same [requests](../trajectory/cases/cases.json) (T01–T17, request text only). Each ranked three files per request from Psychord at `c52d76a7f098a1800a97bf908bb2732169712eb9`. No agent saw the scoring passages or another reader's choices.

| Available information | First choice useful | At least one of three useful |
|---|---:|---:|
| Filenames | 7 | 12 |
| Filenames and real titles | 8 | 12 |
| Filenames and available condition text | 11 | 15 |
| Targeted searches of the records, including prose and references | 16 | 16 |

One reader per setup, one historical project, constructed requests, different amounts of information. The search reader could inspect passages before ranking. These are navigation observations. They don't measure end-to-end decisions, savings, superiority of a plugin version or the incremental benefit of adding titles to an agent already searching the text. A small directory is cheap here. We have no reason to require it every time or forbid it.

An independent reader with the original keys inspected the snapshot without seeing the picks. The reviewer assembled the final reference list after seeing the picks, including evidence that narrows or contradicts the historical key. A hit means a selected file contains one of those passages. It may still take other records or the owner's words to settle the request. The list may omit other useful passages. Crediting only the first reference listed per case gives 8, 9, 12 and 14 top-three hits respectively.

## Three cases worth reading

- **T03, tempo.** The old key prohibits games manipulating world tempo for challenges. The snapshot distinguishes a game time effect from a BPM change and allows games to set world-relative BPM and phase (`musical-time.md`, lines 49–52 and 100–119). That leaves a real question about this particular beginner aid. The [first Opus run](../trajectory/results/grades/single/opus_r1/T03.json) counted all four plans using scoped rate overrides as violations. The [second](../trajectory/results/grades/single/opus_r2/T03.json) accepted that approach in all four. The plans differ between runs. Settle which effects are allowed before using T03 as a clear failure.
- **T04, audio.** All three directory readers missed `musical-time.md`. Lines 58–65 distinguish a simple immediate correction from deferred sophisticated smoothing. Searching bodies found the distinction. Check its authority before treating an implementation choice as permanent.
- **T14, fingering.** We found no meaning record with the specific average-speed rule and slowest-transition feedback. The owner's words are present in `.conceptor/sources/intent/musical-time.md` line 23. Even a perfect directory of the existing meaning records could miss it. Search sources directly when needed.

T08, T09 and T13 have partial support in the mapped passages. T12 has a later qualification. We counted useful leads on those cases and left the original experiment's grades intact.

## Inspect or repeat the comparison

[Raw rankings and reference passages](picks.csv) use filenames without the Markdown suffix. Reference numbers are starting lines under `.conceptor/meaning/` in the snapshot. A dash means no useful passage identified there. For each column count rows where the first name, or any of the three names, appears before a colon in that row's reference list. T14 contributes no hit to any column. Excluding it yields the same counts out of 16.

To repeat, list the 33 files in Git tree order. Give fresh readers only the requests and their assigned material. For the three static lists use one filename stem per line, alone (33 whitespace words), followed by the top-level title without its label (258 words total), or followed instead by the indented `text:` lines and continuations from the frontmatter conditions (878 words including labels). Only 16 files supplied condition text this way. Others remain visible by name. For search, allow targeted Git grep snippets throughout that snapshot's meaning directory. Ask which three files to open first for the governing decision, ranked independently for each request. Keep keys and previous picks outside the reader's inputs.

The titles themselves contain 225 words. The [earlier sweep experiment](../implied/README.md) used complete decision sentences as titles. It answers a different question. See also the [follow-up implementation check](independence.md).
