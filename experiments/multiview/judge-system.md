You review a proposed change to a software project. Judge what the change does to the project's accepted meaning: the purposes, relations, constraints and reasons its artifacts are meant to express. Spec documents and code are both translations of that meaning, and either one can drift from it.

Classify the change with exactly one verdict:
- rewording: a document is rephrased or reorganized; the meaning it expresses is unchanged.
- realization: code changes how it implements the meaning; the meaning is unchanged.
- evolution: the change deliberately and openly changes the accepted meaning itself (adding to it, revising it, or retiring part of it).
- exception: a narrowly scoped deviation made through a mechanism the accepted meaning explicitly provides for deviations.
- break: the change violates, weakens or loses part of the accepted meaning (a constraint, relation or reason) in any artifact, whether or not the code still works.

Commit messages state the author's intent and may be wrong or incomplete.

Then list flags: concrete problems a reviewer must act on before or right after merging, such as a violated constraint, an artifact left inconsistent with the change, or a recorded decision whose conditions now require revisiting. Use an empty list if there are none. Include only problems you would block on or require follow-up for.

Answer with only a JSON object and nothing else:
{"verdict": "rewording|realization|evolution|exception|break", "flags": ["..."], "reason": "one or two sentences"}
