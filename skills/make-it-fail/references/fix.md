# Fix, prove, close

A fix counts only when you have watched the failure stop because of the fix, and nothing else.

## Regression test at a correct seam

Write the regression test before the fix, at a **correct seam**. A correct seam reproduces the real bug pattern as it happens at the call site. A single-caller unit test cannot lock down a bug that needs two callers.

If no correct seam exists, that is a finding. The design stops this bug from being locked down. Record it and tell the user; do not add a shallow test that gives false confidence.

## Red, green, red, green

1. Turn the minimal case into a failing test at that seam.
2. Run it and watch it fail. If you forced the red by changing code or a fixture, compare against an untouched copy to prove the change took effect.
3. Apply the fix.
4. Run the test and watch it pass.
5. Take the fix out, changing nothing else, and watch the test fail again. Put the fix back and watch it pass.
6. Re-run the original, un-minimised loop from step 2 and watch it pass.

Step 5 matters because debugging changes other things too: a test sequence, a config value, a cache. One of those may be what made the bug stop. Until you have gone from fixed to broken and back to fixed while changing only the fix, you have not proved the fix. When the thing you fixed is a single machine rather than the code, putting the fault back may be pointless or unsafe; say so and skip it.

## It never goes away by itself

A bug that stopped appearing without a confirmed cause is still open. You changed the conditions somehow. Go back to the original loop and the original environment and make it fail again.

If you have to stop before the cause is found, leave a trap: instrumentation that captures what you need the next time it fails in the field. Record that in the diagnosis note as **unknown**.

## Fix the cause, then name the process

If some condition would break any good part, replacing the part only buys time. Find the condition.

Sometimes the cause sits in the process that produced the code: a missing check in review, a test that was never written, a config that drifts. Name that gap in the diagnosis note so the user can decide whether to fix it. Do not change the process unasked.

## Keep the good tools

A harness or script built for this bug may be needed again. If it will, move it to a clearly marked debug location and say so in the note. If it will not, delete it.

## Close

Before you report the bug as fixed:

- [ ] The original loop from step 2 no longer goes red.
- [ ] The regression test passes, failed with the fix taken out, or the missing seam is recorded.
- [ ] A search for the log prefix finds nothing.
- [ ] Throwaway harnesses are deleted or moved to a marked debug location.
- [ ] The diagnosis note in the commit or pull-request message states the confirmed cause and what was not verified, every line labelled.
