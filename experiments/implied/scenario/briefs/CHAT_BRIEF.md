# Chat author brief

You are writing the raw conversation behind a list of project decisions. Read only `C:/dev/cimplied/scenario/decisions.jsonl` and this file. Do not read anything else in `C:/dev/cimplied/` or anywhere else. You do not need to know what the result is used for.

## The material

`decisions.jsonl` holds 400 decisions made over about 14 months by the owner of a volunteer-run makerspace's booking and membership app, while working with an AI coding agent. Each has an `id`, a `date`, an `area`, a `text` (the owner's own message, in their casual words) and `depends_on` (earlier decisions it relies on).

## What to write

For every decision in your assigned id range, write the short stretch of chat that the decision came out of: 2 to 5 messages between `owner` and `agent`, 50 to 110 words in total besides the decision message itself.

Hard rules:

1. Exactly one `owner` message in each stretch is the decision's `text`, copied character for character. Mark it with `"final": true`.
2. Nothing in the stretch may contradict that message after it is said, and nothing may change what it means. A careful reader of the stretch must come away with exactly that decision.
3. Stay consistent with every other decision in the file, including ones outside your range. Never have the owner settle, in passing, something that another decision settles differently.
4. No ids, no area names used as labels, no references such as "as we decided in March" or "per the earlier rule". Real chat does not cite itself. If a decision relies on an earlier one, the people talking simply know it and do not say so.
5. Do not add new decisions. Side remarks are fine (how the day is going, what the agent just built, a question about wording) as long as they settle nothing about how the product should behave.

Variety, roughly in thirds across your range:

- **Changed course.** The owner first leans another way, or the agent proposes something else, and the owner lands on the decision. The dropped idea stays in the chat, the way it does in a real history.
- **Said in passing.** The talk is about something nearby (a bug, a screen, a volunteer's complaint) and the decision comes out along the way.
- **Direct.** The agent asks or the owner just says it.

Voice: the owner types like a busy volunteer, lower-case-ish, short. The agent is brief and practical. No summaries of "what we decided", no bullet lists, no headings.

## Output

Write `C:/dev/cimplied/scenario/chat_<first id>_<last id>.jsonl` (for example `chat_D001_D100.jsonl`), one JSON object per line, in id order:

`{"id": "D017", "turns": [{"who": "agent", "text": "..."}, {"who": "owner", "text": "...", "final": true}, {"who": "agent", "text": "..."}]}`

Write the file in chunks if that is easier, but the finished file must hold every id in your range exactly once.

Then check your own file with a short script you run from `C:/dev/cimplied/chat_tools/` (create it; do not put scripts in `scenario/`): every id in range present once, exactly one `final` turn per stretch, that turn's text identical to the decision's `text`, 2 to 5 turns, `who` is `owner` or `agent`. Fix until it passes.

Report: the file path, the check result, and any decision whose text made a faithful stretch hard to write.
