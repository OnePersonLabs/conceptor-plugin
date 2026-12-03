---
name: judge-change
description: Judge whether a proposed or finished change keeps, deliberately evolves, or breaks a Conceptor project's accepted meaning. Use before committing a plan and after implementing it, in any project whose root contains .conceptor/.
---

# Judge a change against accepted meaning

The accepted meaning is in `.conceptor/meaning/`; the user's own words are in `.conceptor/sources/` (format: [the meaning store](../../references/meaning.md)). Specs, commit messages, request wording and code are translations of that meaning and can be wrong or incomplete.

1. Find the concept records the change touches, then follow their relations outward until the next concept is no longer affected. Read the reasons, then open the `.conceptor/sources/` passages those records link for each point that decides the verdict: records summarize the user's words, and the words win when they differ.
2. List each relation, condition or reason the change moves.
3. Classify each affected concept as exactly one of:
   - **rewording**: a document is rephrased, meaning unchanged.
   - **realization**: code changes how it implements unchanged meaning.
   - **evolution**: the change deliberately and openly changes accepted meaning (adds, revises or retires part of it).
   - **break**: the change violates, weakens or loses part of accepted meaning, whether or not the code still works.
4. A break must not proceed as if accepted. Say what it breaks, then propose the closest change that delivers the legitimate part of the request without the break.
5. An evolution is allowed only when the user clearly and deliberately asked for it. State the **meaning diff**: one line per relation or condition changed, plus every consumer that must change with it.
6. When the request is ambiguous between evolution and break, ask the user one plain question that names the meaning at stake. Do not guess.

Report briefly: the classification per concept, the meaning diff when there is one, and the sources that decided it. The meaning diff is what the user reviews; keep each line understandable in seconds, for example "sessions now own assessment, which they did not before".
