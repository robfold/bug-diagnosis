# Bug Diagnosis

Make the bug fail on command before you explain it, then fix it with a red-then-green test.

Bug Diagnosis is an agent skill for hard bugs, flaky failures, and performance regressions. It stops the most common debugging failure of coding agents: reading code, picking the first plausible cause, and declaring the bug fixed without ever seeing it fail. The skill makes the agent build **one command that goes red on this exact bug** first, and gates every later phase on evidence.

English | [한국어](README.ko.md)

## What it prevents

- Guessing a cause from code before anything has reproduced the bug.
- Fixing a nearby failure instead of the one the user reported.
- Testing one hunch at a time and anchoring on the first idea.
- Experiments that change several things at once, so nothing is learned.
- "Fixed" claims with no red run before the green one.
- Regression tests at a seam too shallow to catch the real pattern.
- Debug logs left in the code after the fix.

## What you get

| Feature | Advantage | Benefit |
|---|---|---|
| Loop-first gate | No hypothesis until one command has run and can go red on this bug | Debugging starts from an observation, not a story |
| Ten ways to build a loop | Tests, HTTP scripts, replayed captures, fuzz loops, `git bisect run`, differential runs | The agent keeps trying before it gives up |
| Minimisation | Cuts one element at a time until every remaining part is load-bearing | Fewer suspects, and a clean regression test |
| Falsifiable hypotheses | Three to five ranked hypotheses, each with a prediction | Each probe confirms or refutes something |
| Evidence ledger | Separates confirmed facts, inferences, and unknowns | You can see what is proven and what is guessed |
| Red-then-green fix | Failing test at a correct seam, then the fix, then the original loop | "Fixed" means you watched it fail and then pass |
| Human-run loop script | Numbered prompts and timestamped `KEY=VALUE` output | Bugs only a person can trigger still get a structured loop |

## Workflow

The skill follows **Loop → Reproduce → Minimise → Hypothesise → Probe → Fix → Close**:

1. Build one command that drives the real code path and asserts the user's exact symptom.
2. Run it until it goes red, and confirm the red matches the reported symptom.
3. Shrink the case until every remaining element is load-bearing.
4. Write three to five ranked, falsifiable hypotheses and show them to the user.
5. Test one prediction per experiment, with tagged temporary logs or a baseline measurement.
6. Write a failing regression test at a correct seam, fix, and watch both the test and the original loop go green.
7. Remove the tagged logs and state the confirmed cause in the commit or pull request.

If no loop can be built, the skill stops, lists what it tried, and asks for access, a redacted artifact, or permission to instrument.

## Install

```sh
npx skills add robfold/bug-diagnosis
```

Or clone the repository and copy `skills/diagnose-bug` into your user skills directory:

```sh
git clone https://github.com/robfold/bug-diagnosis.git
cd bug-diagnosis
mkdir -p ~/.agents/skills
cp -R skills/diagnose-bug ~/.agents/skills/
```

For Codex-specific discovery, copy the same directory to `~/.codex/skills/` instead.

## Use

Invoke `$diagnose-bug` with the symptom and what you already know:

```text
$diagnose-bug The CSV export returns an empty file for accounts with more than 500 rows. It worked last week. Build a loop that goes red on this before you suggest a cause.
```

The agent also picks the skill up on its own when you report something broken, throwing, flaky, or slow.

## Boundaries

- No debugger, test framework, or runtime dependency. The skill uses what the project already has.
- No automatic commit, deploy, or external-system write.
- No production instrumentation without the user's permission.
- No claim that a bug is fixed without a red run followed by a green run.

## Sources

Redesigned from Matt Pocock's MIT-licensed [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) skill in [`mattpocock/skills`](https://github.com/mattpocock/skills). The loop-first idea, the phase order, ranked falsifiable hypotheses, tagged debug logs, the correct-seam rule, and the human-in-the-loop script come from it. The text, the evidence ledger, the gate table, and the script are new.

- David J. Agans, *Debugging: The 9 Indispensable Rules for Finding Even the Most Elusive Software and Hardware Problems* (2002): "Make it fail", "Quit thinking and look", "Change one thing at a time", "If you didn't fix it, it ain't fixed".
- Andreas Zeller, *Why Programs Fail: A Guide to Systematic Debugging*, 2nd ed. (2009): the scientific method for debugging and delta debugging for minimisation.
- [`git bisect`](https://git-scm.com/docs/git-bisect) documentation: automated bisection with `git bisect run`.

## License

MIT. Copyright (c) 2026 Matt Pocock and Rob.
