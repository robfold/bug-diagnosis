---
name: diagnose-bug
description: Use when a bug, crash, wrong output, flaky failure, or performance regression is hard to explain, when a first fix did not hold, or when the user says "debug this", "diagnose", "why is this broken", or "it got slow". Builds a loop that goes red on this exact bug before any theory, and keeps it as the regression test. Korean triggers "디버깅해", "원인 찾아", "왜 깨졌어", "느려졌어", "고쳤는데 또 나". Not for a fix whose cause is already visible in the error.
---

# Diagnose Bug

## Core principle

Make it fail before you explain it. **A fix without a red-then-green loop is not done.**

Read [references/feedback-loops.md](references/feedback-loops.md) before Phase 1 and [references/phase-gates.md](references/phase-gates.md) before Phase 4.

## Workflow

Follow **Loop → Reproduce → Minimise → Hypothesise → Probe → Fix → Close**. Each phase ends at a gate. Do not start the next phase without the gate's evidence. Skip a phase only when you write down why.

1. **Loop:** Build one command that drives the real code path and asserts the user's exact symptom. Run it and show its output. Gate: the command exists, has run at least once, and can go red on this bug.
2. **Reproduce:** Run the loop until it goes red. Gate: the red matches the symptom the user reported, not a nearby failure, and repeats across runs. For a flaky bug, record the reproduction rate and raise it until it is debuggable.
3. **Minimise:** Cut inputs, steps, config, data, and callers one at a time. Re-run the loop after each cut. Gate: every remaining element is load-bearing; removing any one of them turns the loop green.
4. **Hypothesise:** Write three to five ranked hypotheses before you test any of them. Each one states a prediction: "If X causes it, changing Y makes it vanish." Gate: every hypothesis is falsifiable. Show the list to the user; continue with your ranking if they are away.
5. **Probe:** Test one prediction per experiment. Change one variable at a time. Tag every temporary log with one unique prefix. For a performance regression, measure a baseline first and bisect. Gate: one hypothesis survives, and recorded observations refute the others.
6. **Fix:** Turn the minimal case into a failing test at a seam that reproduces the real call pattern. Watch it fail. Apply the fix. Watch it pass. Re-run the original Phase 1 loop. Gate: red, then green, on both the test and the original loop.
7. **Close:** Remove tagged logs and throwaway harnesses. State the confirmed cause in the commit or pull-request message. Gate: a search finds no tag, and the regression test is in place or the missing seam is recorded.

## Evidence ledger

Keep a short ledger and update it at every gate:

- **Confirmed:** what a run, a measurement, or a log showed. Quote the command.
- **Inferred:** what you conclude from confirmed facts, and why.
- **Unknown:** what nobody has observed yet.

Never move an item from Unknown to Confirmed without a run that shows it.

## Guardrails

- **No command, no theory.** Do not read code to build a theory before the Phase 1 command exists.
- Do not test a hypothesis you cannot state as a prediction. Sharpen it or drop it.
- Do not change two things in one experiment.
- Do not call a bug fixed because the code looks right, the error stopped once, or a different test passes.
- Do not put a regression test at a seam too shallow to hit the real pattern. If no correct seam exists, record that as a finding about the design.
- Redact secrets in every command, output, and artifact you show: write `<REDACTED>`. Keep credentials in environment variables, not in the loop.
- If you cannot build a loop, stop and say so. List what you tried. Ask for access to an environment that reproduces it, a redacted captured artifact, or permission for temporary instrumentation.
- If only a person can trigger the bug, drive them with [scripts/human-loop.template.sh](scripts/human-loop.template.sh).
- Diagnose and fix locally by default. Commit, deploy, or write to external systems only when the user's request and the active permission rules authorize it.
