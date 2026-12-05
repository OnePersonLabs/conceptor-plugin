---
name: judge-change
description: Judge whether a proposed or finished change keeps, deliberately evolves, or breaks a Conceptor project's accepted meaning. Use before committing a plan and after implementing it, in any project whose root contains .conceptor/.
---

# Judge a change against accepted meaning

Use the [meaning records](../../references/meaning.md) and the user's words behind them. A new request can itself settle a decision. Trace disputed requirements to the latest applicable decision, even when code, tests and records agree with one another.

1. Use [$conceptor:recover-meaning](../recover-meaning/SKILL.md) for the request or actual diff. Reuse the governing view if available. Extend it for any new requirement, affected perspective or unexpected edit. Resolve discrepancies against the user's words. If a missing fact could change the verdict, leave that part open and identify the fact needed.
2. Identify each promise the change adds, alters or removes. Separate the result the user explicitly requires from incidental choices about how to deliver it. A requested change to what someone sees can establish a requirement of its own even when the underlying calculation stays fixed. Keep it scoped to the use the user specified. Identify what loses its only reason to exist and propose removal or flag the remaining decision.
3. Judge each effect separately, even within one concept. Where the evidence settles it, use the applicable verdict.
   - **rewording**: a document is rephrased, meaning unchanged.
   - **realization**: code changes how it implements unchanged meaning.
   - **evolution**: the change deliberately and openly changes accepted meaning (adds, revises or retires part of it).
   - **break**: the change violates, weakens or loses part of accepted meaning, whether or not the code still works.
4. Hold a proposed break. Explain what it would lose and look for a way to serve the user's underlying goal. Judge the alternative too. Moving the same behavior into a new mode or declaring an exception can preserve the original problem. Permission for one case does not establish that a new case qualifies. Surface any new choice before treating it as decided.
5. An evolution is allowed only when the user clearly and deliberately asked for it. State the **meaning diff**: one line per relation or condition changed, plus every consumer that must change with it.
6. When the request is ambiguous between evolution and break, ask the user one plain question that names the meaning at stake. Do not guess.

Report each verdict or open question, the deciding evidence and any meaning diff. Keep each line easy to review, for example "Sessions now own assessment."
