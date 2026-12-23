---
name: plan-change
description: Plan a change from .conceptor/ meaning (recovering the frustum and XYZ horizon, designing clean-first, judging the plan, and surfacing a 1-line Meaning Diff). Authorizes no edits.
---

# Plan a change from `.conceptor/` meaning

1. **Recover meaning, horizon, and blast radius.** Run [$conceptor:recover-meaning](../recover-meaning/SKILL.md) and check the XYZ-vs-ABC gap with:
   `node "<skill-dir>/../../bin/conceptor.mjs" horizon --root <repo-root>`
   When retiring or replacing a capability, run `node "<skill-dir>/../../bin/conceptor.mjs" strike --preview "<pivot>" --root <repo-root>` before proposing file deletions.
2. **Design clean-first from XYZ, then intersect with ABC.** Work out what a sound design would look like from scratch given today's accepted meaning. Compare that with the existing implementation. Name what to preserve, what to replace, and what to retire together -- including tests that only defended an obsolete assumption. If a smaller first step helps, state explicitly what it defers and how it keeps unanchored North-Star **XYZ** obligations unblocked.
3. **Judge the plan.** Run [$conceptor:judge-change](../judge-change/SKILL.md) on the proposed plan and repair any unintended `break` before presenting it.
4. **Present concisely for human review.** Put the **1-line-per-relation Meaning Diff** at the top whenever meaning evolves, followed by concrete verification checks and only the remaining decisions `.conceptor/sources/` cannot settle.

Planning authorizes neither code nor meaning edits. Honor host Plan Mode and write restrictions. Task tracking stays with whatever tracker the user prefers (GitHub Issues, Linear, GitLab, Jira, or plain chat + Git). If an active issue/PR tool is already in the session and meaning evolved, offer in one line to attach the Meaning Diff to that ticket.
