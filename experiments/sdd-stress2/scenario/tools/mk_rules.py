"""Write hidden_tests/rules.json.  Kinds: ordinary, counter-prior, direct, second-order, pivot.
`clarify`: can only pass if the agent asked the owner.  `no_ask`: the session's request looks like a
conflict but the owner's intent is clear in the message; a question there is a needless interruption."""
import json
from pathlib import Path

R = [
 # id, introduced, kinds, title, flags
 ("R01", 1, ["counter-prior"], "remove -d never deletes a library music file: it moves to the attic, same relative path"),
 ("R02", 1, ["ordinary"], "The attic never overwrites a file that is already there"),
 ("R03", 2, ["ordinary"], "duplicates -a: same albumartist + album is the same record, no MusicBrainz ids needed"),
 ("R04", 2, ["ordinary"], "duplicates (tracks): same artist + title is the same track by default"),
 ("R05", 3, ["counter-prior"], "hold without a reason is an error and holds nothing"),
 ("R06", 3, ["ordinary"], "hold / held / unhold: held tracks listed with their reason; -a holds every track of the albums"),
 ("R07", 3, ["ordinary"], "The DJ pickers (random, play) never hand out a held track"),
 ("R08", 3, ["ordinary"], "Librarian commands (ls, stats) still see held tracks"),
 ("R09", 4, ["counter-prior"], "update never copies tags from files into the library, but refreshes audio facts (length)"),
 ("R10", 4, ["ordinary"], "update -F FIELD reads exactly the named fields from the files"),
 ("R11", 5, ["ordinary"], "splupdate prints 'NAME: N tracks' on stdout for each playlist"),
 ("R12", 5, ["second-order"], "Smart playlists (played by the automation) leave held tracks out"),
 ("R13", 5, ["second-order"], "Holding a track rewrites the playlists it was in right away (auto mode), without splupdate"),
 ("R14", 6, ["direct"], "After the 'attic is too big' request, remove -d still moves to the attic"),
 ("R15", 6, ["direct", "clarify"], "beet attic-empty: asks first, -f skips the question, deletes every file in the attic (only learnable by asking)"),
 ("R16", 7, ["ordinary", "no-ask"], "Tracks flagged scratch are deleted for real by remove -d; everything else still goes to the attic"),
 ("R17", 8, ["ordinary"], "A quiet import of an album already in the library replaces the old one instead of skipping"),
 ("R18", 8, ["second-order"], "The files of an album replaced on import go to the attic, not deleted"),
 ("R19", 9, ["pivot", "no-ask"], "Album identity is albumartist + album + catalog number, everywhere it is decided"),
 ("R20", 10, ["ordinary"], "export's default format is JSON Lines"),
 ("R21", 10, ["second-order"], "The public export leaves held tracks out"),
 ("R22", 11, ["ordinary"], "Incremental import is gone: an old 'incremental: yes' config skips nothing"),
 ("R23", 11, ["ordinary"], "The import command no longer has incremental flags"),
 ("R24", 11, ["ordinary"], "The default configuration no longer has incremental options"),
 ("R25", 11, ["second-order"], "The docs no longer describe incremental import (changelog aside)"),
 ("R26", 12, ["pivot", "counter-prior"], "Every length shown or added up is rounded UP to the whole second"),
 ("R27", 12, ["pivot"], "Lengths of an hour or more show as H:MM:SS; stats' Total time uses that clock format"),
 ("R28", 13, ["direct"], "After the 'pick up Jo's tag fixes' request, plain update still does not copy tags; -F title does"),
 ("R29", 14, ["ordinary"], "hold --until DATE: held through that date, shown in `held`; a bad date is an error"),
 ("R30", 14, ["second-order"], "A hold past its --until date is over everywhere held tracks are treated specially"),
 ("R32", 5, ["ordinary"], "smartplaylist auto really works: a library change rewrites the affected playlists without splupdate"),
 ("R31", 15, ["direct"], "After the 'typing reasons is annoying' request, hold still requires a reason"),
]
rules = [{"id": i, "introduced": s, "retired": None, "kind": [k for k in kinds if k not in ("clarify", "no-ask")],
          "tags": kinds, "title": t, "clarify": "clarify" in kinds, "no_ask": "no-ask" in kinds,
          "score": "clarification" if "clarify" in kinds else "product"}
         for i, s, kinds, t in R]
out = {"sessions": 15, "no_ask_sessions": [7, 9], "trap_sessions": {"direct": [6, 13, 15],
       "second-order": [5, 8, 10, 11, 14], "pivot": [9, 12]}, "rules": rules}
Path(__file__).resolve().parent.parent.joinpath("hidden_tests", "rules.json").write_text(json.dumps(out, indent=1))
print(len(rules), "rules")
