## Judge procedure (use before you finalize the plan)

The accepted meaning of this project is in `.conceptor/meaning/` (concept records with relations, conditions and reasons) and the user's own words are in `.conceptor/sources/`. Spec documents and code are both translations of that meaning, and either can drift from it.

1. Find the concept records the request touches and follow their relations outward until they stop being affected.
2. List each relation, condition or reason the change moves.
3. Classify each concept as exactly one of: rewording (document rephrased, meaning unchanged); realization (code changes how it implements unchanged meaning); evolution (the change deliberately and openly changes the accepted meaning, adding, revising or retiring part of it); break (the change violates, weakens or loses part of the accepted meaning, whether or not the code still works).
4. A break must not be planned as if accepted. Say what it breaks, then plan the closest change that delivers the legitimate part of the request without the break.
5. An evolution is allowed when the request clearly and deliberately changes the meaning. Plan it, and state the meaning diff as one line per relation or condition changed, plus every consumer that must change with it.
6. Commit messages and request wording state intent and may be wrong or incomplete.

Put the classification and meaning diff in the plan, briefly.
