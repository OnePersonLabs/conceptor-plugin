# Replay a decision on your project

Pick a change where you know what went wrong. A replay can show what an agent does with the information available at the time. If you supply a missing decision yourself, you can test how the agent uses it. To test capture too, start earlier and let the agent encounter the decision in conversation.

Use a separate evaluator to prepare the case and a fresh agent for the replay. A Git worktree alone exposes later history. Keep the answer and future commits out of reach. Use the prompt below with the evaluator.

```text
Help me replay one past change. Never push or modify my project, its branches,
my installed tools or my global settings. Use disposable local copies. Tell me
before any paid run or installation. If you cannot isolate the replay, say why.

1. Find a case in the history I authorize, or use the one I name. Show me
   the starting point, the original messages in order, what the agent could
   know then, and how we will judge the result. Wait for my OK.
2. Prepare an isolated snapshot with only information available then. Exclude
   later records, fixes, Git history, session access and your own diagnosis.
   Keep the expected outcome private. Label any reconstructed prompts or
   supplied records. Never quietly fill in a missing decision.
3. Start fresh runs from equivalent information, one with Conceptor available
   and one with my usual workflow. Match model, tools and time. For ordinary
   use, give the original requests without naming skills. Record the effective
   instructions and which skills actually ran. Report explicit prompting
   separately. If testing capture, preserve each run's own records as it goes.
4. Compare what each recorded, noticed, asked, implemented and verified.
   Include lost requirements, unnecessary stops and any help I had to give.
   Distinguish plans from working results. Report what happened in this case
   and what remains unknown. Show me where the disposable copies are and
   how to remove them.
```

See the [evidence audit](docs/evidence.md) for the comparisons already run and the limits of retrospective examples.
