---
id: surgical-change
kind: concept
title: The orbital ion cannon finds the full reach of a change and rebuilds just what needs it
status: accepted
conditions:
  - id: reach
    text: The agent can trace a changed idea to indirect effects the owner never named and explain where each effect stops.
  - id: rebuild
    text: The agent can replace an obsolete design across its consumers, supply newly required behavior and preserve the promises and data people still rely on.
  - id: counterfactual-and-merge-diff
    text: Pre-edit counterfactual strikes preview obsolete files, orphaned witness tests, obligation transplants, and reopened constraints, while Git/worktree Meaning Diffs catch zero-conflict semantic collisions across parallel branches.
relations:
  - { type: requires, target: reconstruction, status: accepted }
---

Michael's [orbital surgical laser, or Command & Conquer ion cannon](../sources/2026-12-04-orbital-ion-cannon.md#the-two-sounds), makes **two sounds**. “BRRRRRRTTs” cuts out or reshapes what no longer fits. “BRROROOOWWWOOOOOP” paints in what belongs there now. The orbital view is what lets the agent aim both.

[[reconstruction|Reconstruction]] answers “What should we have built if we'd understood this on day one?” Surgical change answers “Given the project people actually have, what would it take to get there?” The owner should be able to change one idea without also remembering to say “by the way, that means the thing way over there can go.”

## Find the shape of the change before chasing failures

Think of the implementation as a rendering of interrelated concepts. Work out how the new meaning should look through each affected Lens. What can someone now do, what do we need to remember, what can someone else still rely on? Follow the reasons across concepts. Use the Lens records to find where those promises show up in code, data, tests and docs. Look for new obligations that have no implementation to point to yet.

Compare that picture with what exists. A shared fix might satisfy several perspectives. A single word in the request might retire an entire subsystem. An unaffected consumer might still need part of it. A precise change can be large. Explain the boundary in terms of what still depends on what, and check it against the real consumers. Update the records so the next change starts from the new picture.

If the agent keeps fixing the same test, stop and ask which promise the test protects. The test might be the last witness to an obligation the replacement missed. Or the agent might be spending days keeping an obsolete design alive. Settle what must survive before adapting the tests. The two sounds describe design decisions. The safe order of edits depends on the project, including what happens to existing data.

## The same export can lose its job two different ways

In the [radio station example](../../experiments/sdd-stress2/two-futures.md), the public request page uses the librarian's export. Tracks on hold must stay out of public view until their holds expire.

* **Replace the export with live search.** The command and its format tests can go when nobody uses them. A test that a held track disappears and comes back on expiry still expresses a public promise. Exercise it through search. The new endpoint inherits that duty even though it never called the export.
* **Close the website and keep the export.** Ask whether the librarian should see held tracks again. In this case the owner said yes. Remove the public restriction from that command. Keep the hold rule for playback. Even the website's JSON format survived because the owner now liked it for internal use. Record the new reason.

A list of files mentioning the export gives much the same starting point in both cases. The deciding question is whether listeners still get the data. A future public feed would reopen the question even if it reused none of this code.

The [Lens for changes to Conceptor itself](lenses/change-skills.md) shows where the agent learns to do this. The [original ambition](../sources/2026-12-04-orbital-ion-cannon.md#what-gets-rendered-again) is to find distant effects without rereading or regenerating the entire project for each change. The agent still has to reason and verify. A map can be incomplete.

In v2.0 ([hyperspace decision](../sources/2026-12-23-hyperspace-v2.md#building-all-five-v2-capabilities)), `conceptor strike --preview` executes this two-pass counterfactual raycast before edits start, `conceptor diff` computes Git and parallel-worktree relational Meaning Diffs, and `conceptor studio` renders the live interactive constellation.
