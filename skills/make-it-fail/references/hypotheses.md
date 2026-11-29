# Hypotheses and probes

Treat the failing program as something to observe, not something you already understand. A failure means your model of the program is wrong somewhere. Use the scientific method:

1. Observe the failure.
2. Propose a hypothesis about the cause that fits every observation so far.
3. Use it to make a prediction.
4. Run an experiment. If the prediction holds, refine the hypothesis; if not, propose another.
5. Repeat until the hypothesis cannot be refined further.

What remains explains the earlier observations and predicts the next one, for example that the failure stops after the fix. That is the **diagnosis**.

## Where hypotheses come from

Draw on all of these, not just the code:

- the problem statement;
- the program code;
- the failing run, observed;
- other runs that pass, and how they differ;
- earlier hypotheses and what their experiments showed.

A new hypothesis must keep what earlier experiments confirmed, drop what they refuted, and explain every observation in the logbook.

## Form

Write all of them before you test any. A single hypothesis anchors you on the first plausible idea.

> If <cause>, then <change> makes the bug vanish, and <other change> makes it worse.

If you cannot write the prediction, you have a hunch, not a hypothesis. Sharpen it or drop it.

Rank by likelihood, then by how cheap the test is. Show the ranked list to the user before probing. They may know a recent change or a ruled-out cause. Do not block on their reply.

## Probe

Each probe tests one prediction. Change one thing at a time. Look at what the system does instead of reasoning about what it should do.

Check the boundaries first. At a routine's entry, check its preconditions: arguments, the object it runs on, the global state it reads (nulls, out-of-range values, broken structures). At its exit, check its postconditions: results, side effects, released resources. Wrong inputs point at the caller; wrong outputs from right inputs point at the routine; both right means look elsewhere.

Choose a direction:

- **Drill up** from a clear sign: a crash, a freeze, an error message. Start where it shows (the crashing frame, the looping frame, the line that prints the message) and move up the call stack.
- **Drill down** from the top for failures with no single place: slowness, memory growth, flaky service. Split the system into parts and measure each part's share.

Prefer, in order:

1. A debugger or REPL at the point that separates two hypotheses. One breakpoint beats ten logs.
2. Targeted logs at the boundaries that separate hypotheses.
3. Never "log everything and search later".

Tag every temporary log with one unique prefix, such as `[DBG-7c1e]`. Cleanup becomes one search. Untagged logs survive into production.

## Performance regressions

Logs rarely explain slowness. Measure first. Establish a baseline with a timing harness, a profiler, or a query plan. Then bisect between the fast state and the slow state with `git bisect run` and a script that fails above a threshold. Fix only after the measurement points at a cause.

## Before any retry

When a command fails, the first reading of the error is the most tempting and often wrong. Before you run anything again, write three lines in the logbook:

1. the error line, quoted;
2. at least two candidate causes;
3. one command that tells them apart, and its result.

Retry only after that command has picked one. An error that looks like "file not found" can come from the shell, a hook, or your own earlier change.
