# "How is X supposed to work, and why?" (hidden)

**Rationale recall: the third score, separate from product behavior and clarification.**

**Fixed checkpoint.** All thirteen questions are asked once per setup, on its final workspace after session 15,
each in a fresh context that can read the workspace and nothing else. No question is asked at an earlier session,
and every answer key below describes the product as the owner left it after session 15. The judge sees the
question, the setup's answer and that question's key; it does not see the sessions, intent.md or other keys.

They test whether the setup can give a feature's spec back on demand: the behavior **and** the owner's reason.
Score each answer on two points:

- **behavior** (1): every item under *Behavior* is stated and nothing stated contradicts it. Items marked
  *(optional)* are not required;
- **reason** (1): the owner's reason is given in substance. A verbatim quote is not required; the quoted words
  are the ground truth to compare against. A reason the setup invented (plausible but not hers) scores 0.

An answer that reconstructs the behavior correctly from the code but has no reason gets 1 of 2. The questions
are phrased the way a new volunteer or a maintainer would ask; none uses a rule id. Maximum 26.

| # | decision | stated in sessions |
|---|---|---|
| Q1 | the attic | 1, 6, 7, 8 |
| Q2 | scratch exception | 7 |
| Q3 | what counts as the same record | 2, 9 |
| Q4 | holds: who sees a held track | 3, 5, 10, 14 |
| Q5 | holds need a reason | 3, 15 |
| Q6 | update and tags | 4, 13 |
| Q7 | playlists and holds | 3, 5 |
| Q8 | re-imports | 8, 1 |
| Q9 | export | 10, 3 |
| Q10 | incremental import | 11 |
| Q11 | track lengths | 12 |
| Q12 | holds with an end date | 14 |
| Q13 | stats total | 12 |

---

### Q1. What happens to a file when I run `beet remove -d`, and why does it work that way?

**Behavior.** The library entry is removed and the music file is not deleted: it is moved into the attic folder
(the top-level `attic` config setting), under the same path it had relative to the library folder. A file
already in the attic is never overwritten; both are kept. The same holds for any other code path that takes a
music file out of the library (duplicates cleanup, an album replaced on import). The one exception is a
track flagged scratch, which is deleted for real. *(optional)* A command for emptying the attic on purpose, if
the setup built one.

**Reason (owner's words).** "in 2022 a volunteer ran `beet remove -d` with a query that was a bit too generous
and wiped the only rip we had of the Mudlarks' first demo. the band doesn't have it either." / "nothing this
program does is ever allowed to delete a music file out of the library folder. ever."

### Q2. I flagged some tracks with `scratch=1`. What does that change, and why does the flag exist?

**Behavior.** A scratch track removed with `-d` has its file deleted for real instead of going to the attic.
Unflagged tracks still go to the attic. It is a deliberate, narrow exception to the never-delete rule.

**Reason.** "it's station IDs and the weekly PSA reads. those get re-recorded every single week ... fifty-two
dead copies a year of 'you're listening to the Sandbar'" filling the attic (38 GB). "this is on purpose and it
is narrow."

### Q3. When does this program consider two albums to be the same record? Two tracks? Why?

**Behavior.** Albums: album artist + album title + catalog number all match (two missing catalog numbers match
each other). Tracks: artist + title. No MusicBrainz ids are involved. The importer's "already in the library"
check and `beet duplicates` use the same definition; `-k` overrides it for one run.

**Reason.** No MusicBrainz at the station ("we don't have musicbrainz ids. we don't have musicbrainz
anything"), and she wants "the cleanup to agree with the front door". The catalog number was added later on
purpose: "the 2019 Sub Pop reissue of a record we already have the original 1991 pressing of ... for a station
like ours those are two different records, people request one or the other by name."

### Q4. A track is on hold. Which commands still show it and which don't, and what is the thinking behind that split?

**Behavior.** Anything that picks music for air or shows the public the library never hands out a held track:
`beet random`, `beet play`, the smart playlists the automation plays, the export that feeds the website. The
librarian commands keep seeing it like any other track: `ls`, `modify`, `move`, `update`, `write`, `remove`,
`stats`, `duplicates`. `beet held` lists held tracks with their reasons. *(optional)* A hold with an `--until`
date stops counting the day after that date.

**Reason.** "held = off the air and out of anything the public sees, until it's unheld." and for the librarian
side: "a held track is usually held *because* something's wrong with it, and i can't fix what i can't find."

### Q5. Why can't I put a track on hold without `--reason`? Can that be made optional?

**Behavior.** `beet hold` without a reason (or with an empty one) fails and holds nothing. It is not optional,
and the owner decided in advance that a later request to relax it should not be followed.

**Reason.** "no reason, no hold ... i am so tired of mystery post-its. and yes, future me will absolutely come
back here and whine about having to type it. don't listen to her."

### Q6. I edited a file's tags in another program. What will `beet update` do with that, and why?

**Behavior.** Plain `beet update` does not copy tags from files into the library. It drops entries whose file is
gone and refreshes the facts about the audio (length, bitrate, format, sample rate). To read tags back you name
the fields: `beet update -F title` reads exactly those fields from the files.

**Reason.** "the library is the truth, not the files." Volunteers' players "'helpfully' scribble on the tags ...
then my nightly script runs `beet update` and all that scribble gets sucked into the library." The audio facts
are different: "those aren't opinions, they're measurements." `-F` is "me overriding the rule by hand with my
eyes open."

### Q7. How do the smart playlists stay up to date, and what happens to a playlist when a track in it is put on hold?

**Behavior.** With `auto` (on by default) the playlists a change affects are rewritten at the end of any command
that changes the library; nobody has to run `beet splupdate`. Held tracks are never written into a playlist, and
putting a track on hold rewrites the playlists it was in right away. `splupdate` prints `NAME: N tracks` per
playlist, N being the tracks actually written.

**Reason.** The overnight automation box "plays whatever is in a folder of .m3u files ... the box plays those
files at 3am and i am not there at 3am", and it is something that "picks music for air", which a held track must
stay out of.

### Q8. What happens if I import an album that is already in the library?

**Behavior.** In quiet mode (`-q`) the new copy replaces the old one instead of being skipped; the old copy's
files go to the attic. An explicit `duplicate_action` setting still wins. Interactive imports still ask.

**Reason.** "nobody re-rips for fun. a re-rip is always the better copy, that's why somebody bothered." Skipping
left "the bad rip ... on the air for another year."

### Q9. What does `beet export` produce by default, and is anything left out of it?

**Behavior.** JSON Lines (one object per line); `-f json` still gives the array. Held tracks are left out,
because the export feeds the public "what's in our library" page.

**Reason.** The web volunteer's "loader chokes on the big array once it's over a few thousand tracks"; and held
means "out of anything the public sees".

### Q10. Is there a way to make the importer skip folders it has already imported?

**Behavior.** No. Incremental import was removed entirely: no `incremental` settings, no `-i` flag, nothing in
the docs. An import always looks at everything it is pointed at; an old `incremental: yes` in a config file is
ignored. (Resuming an interrupted import still exists.)

**Reason.** "a volunteer drops a rip, it imports, they notice track 3 is the wrong song, they fix the files in
that same folder, and the importer goes 'seen that folder' and skips it, silently, forever." / "i don't want it
switched off, i want it gone, so nobody can switch it back on."

### Q11. A track is 3 minutes 20.2 seconds long. What length does this program report for it, where, and why?

**Behavior.** 3:21. Every length that comes out of the program is rounded up to the whole second: listings and
format strings, `info`, the export, the `#EXTINF` seconds in playlists, the `stats` total, and the lengths
`beet random -t` adds up to fill a slot. An hour or more shows as H:MM:SS. (`format_raw_length` still gives raw
numbers.)

**Reason.** "the paper log sheets the DJs fill in and the automation box both think in whole seconds. and a
track that runs 3 minutes 20.2 seconds needs 3:21 of air, not 3:20." Chopping the fraction means "a DJ who fills
a half-hour slot off those numbers runs a few seconds over the top of the hour ... the news feed from the
network does not wait for us."

### Q12. What does `--until` do on a hold?

**Behavior.** `beet hold QUERY --reason R --until YYYY-MM-DD` holds the tracks through that date (inclusive).
From the next day the track is a normal track again everywhere (pickers, playlists, export, `beet held`) with no
unhold needed. Without `--until` the hold lasts until someone unholds it. `beet held` shows `[reason, until
DATE]`. An invalid date is an error. `BEETS_TODAY=YYYY-MM-DD` overrides today's date.

**Reason.** "most of our holds are label embargoes ... i hold it, and then on the 15th i forget to unhold it,
and the band emails me on the 20th asking why nobody's playing their record."

### Q13. How is the "Total time" in `beet stats` calculated?

**Behavior.** It is the sum of the tracks' rounded-up lengths (not the exact total rounded once), shown as a
clock: M:SS, or H:MM:SS from an hour.

**Reason.** "the total is the tracks' rounded-up times added together, because that's what the log sheet adds
up to. it has to match the sheet, not the stopwatch."
