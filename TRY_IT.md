# Try Conceptor on your own project

Want to know whether Conceptor would have saved you from a mess you actually had? Open your project in Claude Code (Opus, high effort) or Codex (gpt-6.2-sol, high reasoning) and paste the prompt below. It replays one real change in a throwaway git worktree next to your repo, so your working copy, branches and remotes stay untouched.

```text
I want to test whether the Conceptor plugin (https://github.com/OnePersonLabs/conceptor-plugin) would have
helped on this project. Never push, and never touch my current checkout or branches.

1. Read Conceptor's README.
2. Pick one real case to replay. If I name a change here, use it: <optional: describe the change>.
   Otherwise, find the most recent change where an agent broke, undid, or ignored something I had already
   decided. Look in this repo's git history, and in our recent session history for this project if you can
   read it. Show me the case, the commit just before it, and the exact prompts you'll give the agent, in
   the words I'd have used. Wait for my OK.
3. Create a worktree at that commit next to this repo (git worktree add ../<repo>-conceptor-trial <sha>).
   Install Conceptor there, have it record the decisions that existed before that point, then give the
   same request.
4. Report what it did or asked, side by side with what actually happened. Tell me whether it would have
   saved me the trouble, honestly, including if it wouldn't. If setup fails, stop and tell me why; don't
   give up just because it's slow.
5. Tell me how to remove the worktree when I'm done.
```

The prompts it shows you in step 2 are the check on fairness: if you'd have said the same thing, the replay is a fair parallel timeline.
