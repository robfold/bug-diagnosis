---
name: make-it-fail
description: Make a hard bug fail on command before explaining it, then prove the fix with a test that was red on the bug and turns green. Use when a bug, crash, wrong output, flaky failure, or performance regression is hard to explain, when a first fix did not hold, or when the user says "debug this", "diagnose", "why is this broken", or "it got slow". Korean triggers "디버깅해", "원인 찾아", "왜 깨졌어", "느려졌어", "고쳤는데 또 나". If the error already names the cause, fix it directly. To check an existing regression test, reintroduce the fault and confirm that the test fails.
---

# Make It Fail

Make the bug fail on command before you explain it. A fix counts only when a test that was red on this bug turns green, goes red again with the fix taken out, and the original loop passes.

Debugging without this skill fails in three ways:

- **The story comes before the failure.** The agent reads code, picks the first plausible cause, and changes it. Nothing showed that cause producing this symptom.
- **The first reading of an error wins.** The agent retries against the cause the error seems to name. One command could have separated it from a second candidate.
- **"Fixed" means it stopped failing once.** A green run with no red run before it, or a tool's success line, proves nothing. The bug comes back.

## Steps

### 1. Decide whether this needs the loop

If the error names the cause plainly, fix it, re-run the failing check, and stop. Otherwise give a quick look ten minutes. If that does not settle it, open the **logbook** with the problem statement: symptom as reported, where, since when. Read [logbook.md](references/logbook.md).

### 2. Build the loop

Read [loop.md](references/loop.md). Build one command that drives the real code path and asserts the user's exact symptom: **red-capable**, deterministic, fast, unattended. Run it and show its redacted output. Gate: the command exists, has run, and can go red on this bug.

### 3. Make it fail

Run the loop until it goes red, from a known state. Stimulate the failure with repeats and load; do not simulate a mechanism you only suspect. Control data, user input, communications, time, randomness, environment, and schedules. Gate: the red matches the reported symptom, not a nearby failure, and repeats or has a recorded, debuggable rate.

### 4. Minimise

Read [minimise.md](references/minimise.md). Remove one circumstance, or half of them, and re-run; keep a removal only if the loop stays red. When a good and a failing version both exist, shrink the **difference** instead; `git bisect run` does this across commits. Gate: every remaining element is load-bearing.

### 5. Hypothesise

Read [hypotheses.md](references/hypotheses.md). Write three to five ranked hypotheses before testing any. Each states a prediction ("If X causes it, changing Y makes it vanish") and explains every observation in the logbook. Gate: every hypothesis is falsifiable. Show the list to the user; continue if they are away.

### 6. Probe

Test one prediction per experiment, changing one variable at a time. Check a routine's inputs at entry and its results at exit before reading its body. Tag temporary logs with one unique prefix. For a performance regression, measure a baseline first and bisect. Gate: one hypothesis survives; recorded observations refute the rest.

### 7. Fix and prove it

Read [fix.md](references/fix.md). Turn the minimal case into a failing test at a seam that reproduces the real call pattern. Watch it fail, fix, watch it pass. Take the fix out and watch it fail; put it back. Re-run the step 2 loop. Gate: red, then green, on the test and the loop, with only the fix changed.

### 8. Close and read back

Remove tagged logs and throwaway harnesses. Write the **diagnosis note** into the commit or pull-request message: symptom, cause, fix, test, and what was not verified. Label each line **confirmed** (quote the command), **inferred** (say why), or **unknown**. Read it back to the user. Gate: no tag remains, and the test is in place or the missing seam is recorded.

## Rules that hold at every size

- **A fix without a red-then-green loop is not done.** Code that looks right or an error that stopped once is not proof.
- **No command, no theory.** Do not build a theory from code before the step 2 command exists.
- **One change per experiment.** Do not change two things in one experiment.
- **Two candidates before a retry.** When a command fails, write the error line, two candidate causes, and one command that separates them, before running anything again.
- **A success line is not a run.** Never move an item from unknown to confirmed without a run that shows the state itself.
- **A seam too shallow is a finding.** If no seam reproduces the real pattern, record that instead of adding a shallow test.
- **Secrets stay out.** Write `<REDACTED>` in everything you show. For a bug only a person can trigger, use [the human-run loop](scripts/human-loop.template.sh); never ask for passwords, tokens, or codes.
- **If you cannot build a loop, stop and say so.** List what you tried; ask for access, a redacted artifact, or permission to instrument.
- **Diagnose and fix locally.** Commit, deploy, or write outside only when the request and the active permission rules allow it.

## Sources

[sources.md](references/sources.md) says where each rule came from.
