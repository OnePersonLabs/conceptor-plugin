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

These were disposable fixtures with explicit instructions to use the source Apply skill. The recipe describes the behavior needed to repeat the exercise. There was one run per setup, no test of implicit activation, and no comparison of maintenance costs. Finding the remote podium was possible by ordinary code search. We cannot attribute the repair to the recorded link. The [evidence audit](../../docs/evidence.md#can-the-agent-get-a-large-refactor-under-control) describes the larger test still needed.
