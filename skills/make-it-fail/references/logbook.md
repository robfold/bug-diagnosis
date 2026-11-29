# Logbook and evidence

Debugging in your head is like playing Mastermind from memory: you lose track of which guesses were confirmed and which were ruled out. Write everything down. A written logbook lets you stop, hand over, or resume tomorrow without losing what you know.

## Quick look first

Not every bug needs the full method. If the error names the cause plainly, fix it, run the check that failed, and stop. If it does not, give yourself a time box: after ten minutes of looking without a confirmed cause, open the logbook and follow the steps. It is hard to tell in advance which bugs are simple; the time box decides for you.

## The problem statement

Write it before anything else, in the user's words where possible:

- the symptom exactly as reported (error text, wrong value, timing);
- where it happens (environment, version, input, account type);
- since when, and what changed around then;
- a short, self-contained example that shows it, once you have one.

Writing the problem down, or saying it aloud to someone, often exposes the assumption that hides the cause.

## What the logbook holds

Keep these items, in this order, and add to them at every step:

1. The problem statement.
2. Hypotheses about the cause.
3. The prediction each hypothesis makes.
4. The experiment that tests each prediction.
5. What the experiment showed.
6. The conclusion you drew from it.

## Labels

Every line in the logbook carries one label:

```text
Confirmed: <fact> — shown by `<command>` (<run count or date>)
Inferred:  <conclusion> — because <confirmed lines>
Unknown:   <open question> — would be settled by <observation>
```

A line moves to **confirmed** only when a run shows it. A tool's success message is not that run: check the state the message claims. A hypothesis stays **inferred** until a probe confirms or refutes it.

## Gate table

| Step | Exit evidence | Common false exit |
|---|---|---|
| 2. Build the loop | One command, already run, output shown, can go red on this bug | A command that only shows the program starts |
| 3. Make it fail | Red that matches the reported symptom, repeated, or at a recorded rate | A different failure near the real one |
| 4. Minimise | Smallest case still red; each remaining element is load-bearing | Cutting several things at once and keeping the result |
| 5. Hypothesise | Three to five ranked, falsifiable hypotheses, each explaining every observation | One plausible story |
| 6. Probe | One survivor; recorded observations refute the others | "The logs look consistent with it" |
| 7. Fix and prove it | Test red, fix, green; fix out, red; fix back, green; original loop green | A green run without a red run first |
| 8. Close and read back | No tagged logs left; diagnosis note written and read back | Leftover debug output and an unexplained fix |

## The diagnosis note

Put it in the commit or pull-request message, and read it back to the user:

```text
Symptom:   <as reported>
Cause:     <confirmed cause> — confirmed by `<command>`
Fix:       <what changed and why it removes the cause>
Test:      <regression test name and seam> — red before, green after, red with the fix taken out
Not verified: <what no run has shown yet, or "none">
```
