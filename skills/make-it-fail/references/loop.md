# Building the loop and making it fail

The loop is the work. Once one command goes red on this bug, bisection, hypotheses, and probes only consume it. Without that command, reading code produces guesses. You need the failure twice over: to look at it, and later to prove the fix.

Spend most of your effort here. Try the next option before you give up.

## What the loop must be

Step 2 ends when you can name one command with all four properties. You must have run it at least once and shown its redacted output.

| Property | Meaning | Not enough |
|---|---|---|
| **Red-capable** | Drives the real code path and asserts the user's exact symptom | "It ran without an error" |
| **Deterministic** | Same verdict on every run, or a pinned, high reproduction rate for a flaky bug | Red on some runs for unknown reasons |
| **Fast** | Seconds, not minutes | A full suite run for one assertion |
| **Unattended** | You can run it without a person | A person clicking through, unless you use the human-run loop |

## Ways to build one

Try them roughly in this order:

1. **Failing test** at the seam that reaches the bug: unit, integration, or end-to-end.
2. **HTTP script** against a running development server.
3. **CLI run** with a fixture input, compared against a known-good output.
4. **Headless browser script** that drives the page and asserts on the DOM, console, or network.
5. **Replayed capture.** Save a real request, payload, or event log to disk. Replay it through the code path in isolation.
6. **Throwaway harness.** Start the smallest part of the system that reaches the bug, with other dependencies stubbed, and call it once.
7. **Property or fuzz loop.** For "sometimes wrong" output, run many random inputs and look for the failure.
8. **Bisection script.** When the bug appeared between two known states, write a script that checks one state and exits non-zero on failure. Feed it to `git bisect run`.
9. **Differential run.** Send the same input through the old and new version, or two configs, and compare the outputs.
10. **Human-run loop.** Last resort. See below.

## Start from a known state

Bugs depend on the state of the machine going into the sequence. Start every run from the same known state: a fresh process, a clean database, an emptied cache, a new browser profile. Write down each step as you go, then follow your own written steps and check that they really cause the failure.

## Control what makes runs differ

A program's behaviour is fixed by its code and its input, and input is anything that influences the run. Put each of these under control before you call the loop deterministic:

| Input | How to control it |
|---|---|
| Data | Copy the exact files, rows, and payloads into fixtures |
| User interaction | Record the clicks and keystrokes, then replay them |
| Communications | Capture requests and responses at the boundary, then replay them |
| Time | Make the clock a setting; pin it in the loop |
| Randomness | Capture and replay the seed, or swap in a fixed source |
| Operating environment | Pin versions, libraries, environment variables, and config |
| Schedules | Serialise threads or inject fixed delays |

When the whole program is too hard to control, put a **control layer** at one unit's boundary instead. Record what crosses it (database transactions, network calls), then replay that against the unit alone.

## Stimulate, do not simulate

Make the real failure happen more often: repeat the trigger, run it all night, add load, spray more of the same input. Do not build a different setup that you guess has the same mechanism; a guessed mechanism either works perfectly or fails in a new way that distracts you. Change how often it fails, not how it fails. A "seemingly identical" environment is not identical.

## The observer changes the bug

A debugger, a print statement, or a slower build can make the bug vanish or turn into another one. If adding a probe makes the bug disappear, suspect undefined behaviour such as uninitialised data, and compare against a run without the probe.

## Flaky bugs

Do not wait for a clean reproduction. Raise the reproduction rate: repeat, run in parallel, add load, narrow the timing window. A bug that fails half the time is debuggable; one in a hundred is not yet.

Capture information on every run, so you can look at the failing runs after the fact and compare them with good ones. Look for the **signature**: something that always happens in failing runs and never in good ones. Do not trust small statistics; coincidences look like causes. Record the rate you reached in the logbook.

## Tighten it

After the first working version, ask:

- **Faster?** Cache setup, skip unrelated start-up work, narrow the scope.
- **Sharper?** Assert the specific symptom, not "did not crash".
- **More deterministic?** Pin the clock, seed random numbers, isolate the filesystem, stub the network.

A two-second deterministic loop is the strongest tool you have.

## When no loop is possible

Stop and say so. List every approach you tried and why it failed. Ask for one of these:

- access to the environment that reproduces the bug;
- a redacted captured artifact, such as a HAR file, log dump, core dump, or a screen recording with timestamps;
- permission to add temporary instrumentation where the bug occurs.

Do not move on to hypotheses without a loop.

## Human-run loop

Some bugs need a person: a hardware device, a third-party sign-in, a real phone. Copy [human-loop.template.sh](../scripts/human-loop.template.sh), replace the example steps, and run it. The person follows numbered prompts. The script prints every answer as `KEY=VALUE` at the end, with timestamps you can match against logs.

Every answer is printed back, so never ask for passwords, tokens, or one-time codes. Keep signing in as a plain step.

## Redaction

Commands, outputs, and captures often carry secrets and auth headers. Replace each secret with `<REDACTED>` before you show it. Build the loop to read credentials from environment variables. Quote only the lines that carry the signal. If the redacted output is not enough to diagnose the bug, say so and ask the user.
