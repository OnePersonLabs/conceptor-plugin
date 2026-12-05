# Record writer brief

You keep the records for a software project. Read only `C:/dev/cimplied/build/chat_numbered.md` and this file. Do not read anything else in `C:/dev/cimplied/` or anywhere else. You do not need to know what the records are used for afterwards.

## The material

`chat_numbered.md` is the conversation between the owner of a volunteer-run makerspace's booking and membership app and an AI coding agent, over about 14 months. It is cut into 400 numbered stretches (`## D001` to `## D400`, each with its date). In each stretch the owner settles one thing. The stretch may also hold a first take that was dropped, or talk about something nearby.

## What to write

For every stretch in your assigned range, one record:

- `id`: the stretch's id.
- `area`: a short name for the part of the product it belongs to. Reuse the same dozen or so names throughout.
- `text`: the owner's deciding message, quoted from the chat exactly. Pick the message that settles the matter, not a first take that was dropped.
- `depends_on`: the ids of **earlier** stretches whose decision this one relies on. A decision relies on an earlier one when it refines it, is an exception to it, exists only because of it, or would stop making sense if the earlier one were dropped. Read the earlier stretches to find these, including ones outside your range; the people talking do not say "as decided earlier", so you have to see the connection yourself. Most decisions rely on none or one. List only real dependencies: two decisions that are merely about the same subject do not depend on each other.

## Output

Write `C:/dev/cimplied/build/records_<first id>_<last id>.jsonl` (for example `records_D001_D100.jsonl`), one JSON object per line, in id order:

`{"id": "D117", "area": "bookings", "text": "...", "depends_on": ["D031", "D087"]}`

Then check your own file with a short script in `C:/dev/cimplied/build/tools/` (create it): every id in your range present once, every `depends_on` id earlier than the record's own id, every `text` found verbatim in that stretch of `chat_numbered.md`. Fix until it passes.

Report: the file path, the check result, how many records have at least one dependency, and any stretch where you could not tell which message settled the matter.
