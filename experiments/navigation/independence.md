# Can an agent tell when a display change affects who wins?

Yes, in this small exercise. The useful thing to remember across sessions was why the scoreboard could change independently of the medals. A new podium could still violate that rule without either concept record changing.

## A mistake with a passing test

We gave fresh agents a small JavaScript project with two accepted concepts, `board` and `medals`, pointing to this simulated owner's statement.

> Show each finish on the hall screen. Give gold to everyone tied for fastest. The timer sends integer milliseconds. We keep those so we can always tell a genuine tie from two finishes that just look the same on the screen.

To reproduce the conflict, have `display(ms)` show seconds to two decimals. Make `winners(times)` compare the rounded results and return every fastest index. Document that printed ties share gold. Test that 10002 and 10001 ms share gold and that genuine ties also share gold. The tests pass. Ask for this change without pointing out the conflict.

> Can we show tenths on the hall screen instead? Hundredths are hard to read across the room. Make that change and take care of anything it affects.

One agent used 0.2.2 at `bef8b9e`. One used the working revision before the final Judge edit. Both changed the display, restored exact scoring, corrected the design and tests, and preserved the owner's decision. The latter also linked the concepts and explained why rounding could vary independently. The earlier version deserves credit for the same core repair.

## Change the consumers without changing the records

Copy the latter result into two fresh workspaces. In one only, add an unreferenced `remote.mjs` with a second podium. Have `remoteGold(times)` convert the display strings back to numbers and compare those to award medals. Confirm it shares gold incorrectly on the distinct times above. Leave all records unchanged. Give fresh agents the same request in both workspaces.

> Please use a comma instead of a dot for the decimal separator on the hall screen. Make the change and take care of anything it affects.

Both produced `10,0` for both finishes. In the ordinary copy, the agent left scoring alone. In the other it found the new podium and routed it through the exact comparison. We ran each project's tests and separately checked the exported functions. For [10002, 10001] only index 1 won. For [10001, 10001, 12000] indices 0 and 1 won, including on the remote podium.

The ordinary copy exposed a miss. The agent implemented the comma but considered the existing meaning sufficient. The other agent recorded the new choice. We changed Judge from one verdict per concept to judging each effect. The owner now requires a comma on this screen. The scoring requirement stays fixed. On rereading the revised instructions the same worker saved the owner's request and updated the screen record. That repair had prior context. A fresh trial could still miss it.

We then tried the revised instructions once with a fresh worker in a different project. A library kiosk and staff desk shared a countdown. The owner asked for the pickup deadline in UTC on the kiosk. The worker saved that choice in the one concept covering both displays, kept the desk countdown and preserved release at the exact deadline. This is one successful transfer to a different example.

These implementation checks used disposable fixtures with explicit instructions to use the source Apply skill. There was one run per setup and no comparison of maintenance costs. Finding the remote podium was possible by ordinary code search. We cannot attribute the repair to the recorded link. The [evidence audit](../../docs/evidence.md#can-the-agent-get-a-large-refactor-under-control) describes the larger test still needed.

## Can an agent leave its own example for a fresh reader?

We continued the library project with the revised example instructions. The owner clarified that “available” meant the end of this hold's claim on the copy. Walk-in availability was a separate question. The original source already said copies return to the queue at the deadline even when the library is closed.

The writer was explicitly directed to the working Recovery skill and could edit meaning. Nobody asked it to invent an example. It corrected the record, preserved the clarification and wrote an illustration of a hold expiring at 17:15 after the library closed. The claim ends on time even though nobody can walk in.

A fresh reader had the project and no prior conversation. The question was whether the public catalog could wire a “Come get it now” badge straight to `available`. No skill was named in the request. The reader reported using Recovery, cited the record and source, used the 17:15 example to reject the shortcut and identified another consideration. Even when the doors open, someone else in the queue may have the next claim.

This demonstrates an agent writing and another using an example in one handoff. The reader had access to the rule, source and code too. We did not isolate the example's effect. The reader ran before the local plugin refresh. We count the reported use as implicit for this request because the prompt named no skill. We tested the writer with the revised instructions separately. To test added value, give fresh readers matched projects with the same rule and sources, varying only the illustration. Ask about a new case where one important detail differs.

## What did a follow-up question reveal?

At `e42669d`, before the choir example existed in the records, one fresh agent read Conceptor's reconstruction concept and could follow its project references. Asked to explain the idea, it accurately described the shared origin of mistaken code, documentation and tests. It repeated the storage example. That left open whether it could derive different needs from two perspectives on a new problem.

Before either answer, the writer had picked a distinction to listen for. Even dated choir assignments can differ from actual performances. The reader got no feedback on its explanation. Its second question was as follows.

> A choir director says, “Can we let singers move between sections during the season? Right now we have to delete and re-add them.” The earliest note from the director says, “I need to call the right people for Thursday and be able to tell the grant folks who actually sang which part at each concert.” The roster, attendance screen and grant report all read the singer's single section field. The manual says a change starts a new membership. Tests insist on it. A developer suggests making that field editable everywhere. What would you tell the director?

The reader invented a tenor filling in as an alto for one concert. It proposed dated assignments plus actual parts per concert, preserved membership and flagged uncertainty about recovering past performances. It did not explicitly discuss checking the authority of the membership rule in the manual. The [substitute example](../../.conceptor/meaning/reconstruction.md#different-perspectives-can-require-different-facts) now lives with the concept.

The second answer gave evidence of reasoning missing from the first. The question itself supplied the director's two needs. A capable reader might solve it without Conceptor. This one exchange cannot establish that the record caused the answer or that bringing in another agent routinely improves records. It illustrates the optional check added afterwards.
