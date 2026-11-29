# Phase Gates

Every phase ends at a gate. The gate is evidence you can show, not a feeling that you are close. The phases follow the scientific method that Andreas Zeller describes in *Why Programs Fail*: observe, hypothesise, predict, test, and repeat until one explanation survives.

## Gate table

| Phase | Exit evidence | Common false exit |
|---|---|---|
| Loop | One command, already run, output shown, can go red on this bug | A command that only shows the program starts |
| Reproduce | Red that matches the reported symptom, repeated across runs or at a recorded rate | A different failure near the real one |
| Minimise | Smallest case that is still red; each remaining element is load-bearing | Cutting several things at once and keeping the result |
| Hypothesise | Three to five ranked, falsifiable hypotheses, each with a prediction | One plausible story |
| Probe | One survivor; observations recorded for each refuted hypothesis | "The logs look consistent with it" |
| Fix | Test red, fix, test green; original loop green | A green run without a red run first |
| Close | No tagged logs left; cause stated in the commit or PR | Leftover debug output and an unexplained fix |

## Evidence ledger

Use this shape. Keep it short and update it at every gate.

```text
Confirmed: <fact> — shown by `<command>` (<run count or date>)
Inferred:  <conclusion> — because <confirmed facts>
Unknown:   <open question> — would be settled by <observation>
```

An item moves to Confirmed only when a run shows it. A hypothesis is an Inferred item until a probe confirms or refutes it.

## Minimise

Zeller's delta debugging is the model: remove part of the input, re-run, keep the removal if the case stays red, undo it if the case goes green. Cut one element at a time: an input field, a step, a config key, a row of data, a caller. Stop when removing any remaining element turns the loop green. A minimal case shrinks the hypothesis space and becomes the regression test later.

## Hypotheses

Write them all before you test any. A single hypothesis anchors you on the first plausible idea.

Use this form:

> If <cause>, then <change> makes the bug vanish, and <other change> makes it worse.

If you cannot write the prediction, you have a hunch, not a hypothesis. Sharpen it or drop it.

Rank by likelihood, then by how cheap the test is. Show the ranked list to the user before probing. They may know a recent change or a ruled-out cause. Do not block on their reply.

## Probe

Each probe tests one prediction. Change one variable at a time; Agans calls this "Change one thing at a time." Look at what the system does instead of reasoning about what it should do; his rule is "Quit thinking and look."

Prefer, in order:

1. A debugger or REPL at the point that separates two hypotheses. One breakpoint beats ten logs.
2. Targeted logs at the boundaries that separate hypotheses.
3. Never "log everything and search later".

Tag every temporary log with one unique prefix, such as `[DBG-7c1e]`. Cleanup becomes one search. Untagged logs survive into production.

### Performance regressions

Logs rarely explain slowness. Measure first. Establish a baseline with a timing harness, a profiler, or a query plan. Then bisect between the fast state and the slow state with `git bisect run` and a script that fails above a threshold. Fix only after the measurement points at a cause.

## Fix and regression test

Write the regression test before the fix, at a correct seam. A correct seam reproduces the real bug pattern as it happens at the call site. A single-caller unit test cannot lock down a bug that needs two callers.

1. Turn the minimal case into a failing test at that seam.
2. Run it and watch it fail. If you forced the red by changing code or a fixture, compare against an untouched copy to prove the change took effect.
3. Apply the fix.
4. Run the test and watch it pass.
5. Re-run the original, un-minimised Phase 1 loop and watch it pass.

If no correct seam exists, that is a finding. The design stops this bug from being locked down. Record it and tell the user; do not add a shallow test that gives false confidence.

Agans' last rule applies here: "If you didn't fix it, it ain't fixed." A bug that stops appearing without a confirmed cause is still open.

## Close

Before you report the bug as fixed:

- [ ] The original Phase 1 loop no longer goes red.
- [ ] The regression test passes, or the missing seam is recorded.
- [ ] A search for the log prefix finds nothing.
- [ ] Throwaway harnesses are deleted or moved to a clearly marked debug location.
- [ ] The commit or pull-request message states the confirmed cause, so the next person learns from it.
