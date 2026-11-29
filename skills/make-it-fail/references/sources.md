# Sources

## Practice

The rules were set while publishing and installing a batch of agent skills in one working session, where several commands failed for reasons other than the first one they suggested.

Some rules came from something that happened:

| Rule | What happened |
|---|---|
| Two candidates before a retry ([hypotheses.md](hypotheses.md)) | `git add $files` failed with "pathspec … did not match". The first reading pointed at the files. The cause was the shell, which did not split the variable into words. One command separated the two candidates. |
| Two candidates before a retry | A push was rejected with "Author profile mismatch" although every commit carried the right author. The cause was a missing repository-level identity that a pre-push hook reads, not the commits. |
| Two candidates before a retry | An install stopped with "EXTERNAL SKILL CHANGED". The cause was the session's own earlier merge to that skill, not tampering. |
| A success line is not a run ([logbook.md](logbook.md)) | An installer printed "Installed 9 skills" but had copied them into one profile folder only; the other agents could not see them. Only checking each runtime folder showed the gap. |

The others were set in advance, for a stated reason:

| Rule | Reason |
|---|---|
| No command, no theory | Without a loop that goes red there is nothing to test a theory against; reading code produces guesses. |
| A fix without a red-then-green loop is not done | A green run proves nothing unless the same check was red on the bug first. |
| One change per experiment | Two changes in one run leave no way to say which one mattered. |
| A seam too shallow is a finding | A test that cannot reproduce the real call pattern passes while the bug is still there. |
| Secrets stay out | Commands, outputs, and captures often carry tokens and auth headers, and the agent shows them to the user. |
| Diagnose and fix locally | A diagnosis needs no outside write; outside writes have their own approvals. |

## Reading

These sections were read on O'Reilly Learning for this skill. The books are about people debugging software and hardware. Applying them to coding agents is this skill's own reading; the authors do not make that claim.

| Source | Sections read | Where it shows up here |
|---|---|---|
| Andreas Zeller, *Why Programs Fail*, 2nd ed. (Morgan Kaufmann, 2009) | Ch. 4 Reproducing Problems: 4.1 The First Task in Debugging, 4.3 Reproducing Program Execution (4.3.4 Reproducing Time, 4.3.5 Reproducing Randomness, 4.3.9 Effects of Debugging Tools), 4.5.1 Setting Up a Control Layer, 4.7 Concepts. Ch. 5 Simplifying Problems: 5.1 Simplifying the Problem, 5.3 Manual Simplification, 5.8.2 Stop Early, 5.8.3 Syntactic Simplification, 5.8.4 Isolate Differences, Not Circumstances, 5.9 Concepts. Ch. 6 Scientific Debugging: 6.2 The Scientific Method, 6.4 Explicit Debugging, 6.5 Keeping a Logbook, 6.6 Debugging Quick-and-Dirty, 6.8 Deriving a Hypothesis. | The failure is needed twice, to observe it and to check the fix ([loop.md](loop.md)). The table of inputs to control and the control layer at a unit boundary (step 3, [loop.md](loop.md)). The observer changing the bug ([loop.md](loop.md)). Relevant circumstances, halving, structure-aware cuts, stopping early, and shrinking the difference (step 4, [minimise.md](minimise.md)). The hypothesis loop and the rule that a new hypothesis explains every earlier observation (step 5, [hypotheses.md](hypotheses.md)). The six logbook items and the ten-minute limit on a quick look (step 1, [logbook.md](logbook.md)). |
| David J. Agans, *Debugging* (AMACOM, 2002) | Ch. 2 The Rules—Suitable for Framing. Ch. 4 Make It Fail: Do It Again, Start at the Beginning, Stimulate the Failure, Don't Simulate the Failure, What If It's Intermittent?, A Hard Look at Bad Luck, Lies, Damn Lies, and Statistics, Did You Fix It, or Did You Get Lucky?, Never Throw Away a Debugging Tool. Ch. 11 If You Didn't Fix It, It Ain't Fixed: Check That It's Really Fixed, Check That It's Really Your Fix That Fixed It, It Never Just Goes Away by Itself, Fix the Cause, Fix the Process. | Start from a known state, stimulate rather than simulate, and record every run of a flaky bug to find its signature (step 3, [loop.md](loop.md)). Change One Thing at a Time and Quit Thinking and Look, from the Ch. 2 list (step 6, [hypotheses.md](hypotheses.md)). Take the fix out and put it back (step 7, [fix.md](fix.md)). A bug that stopped without a cause is still open; leave a trap if you must stop; fix the cause and name the process gap ([fix.md](fix.md)). Keep a harness that will be needed again ([fix.md](fix.md)). |
| Diomidis Spinellis, *Effective Debugging* (Addison-Wesley, 2016) | Ch. 1 High-Level Strategies: Item 1 Handle All Problems through an Issue-Tracking System, Item 3 Confirm That Preconditions and Postconditions Are Satisfied, Item 4 Drill Up from the Problem to the Bug or Down from the Program's Start to the Bug, Item 5 Find the Difference between a Known Good System and a Failing One. | A problem statement with a short, self-contained example (step 1, [logbook.md](logbook.md)). Check inputs at entry and results at exit; drill up from a crash, freeze, or error message, and down for slowness and flaky services (step 6, [hypotheses.md](hypotheses.md)). Compare everything that differs between a good and a failing system, strip noise before diffing logs, and bisect the changes (step 4, [minimise.md](minimise.md)). |

## Upstream

Redesigned from Matt Pocock's [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) in [`mattpocock/skills`](https://github.com/mattpocock/skills) (MIT, `bbadaa6`).

- Kept: loop first, the phase order, ranked falsifiable hypotheses, tagged debug logs, the correct-seam rule, and a script that walks a person through a reproduction.
- Changed: a gate on every step, the logbook with confirmed, inferred, and unknown labels, the ten-minute quick look, the input-control table, the red-green-red-green proof, two candidates before a retry, and the diagnosis note. The text and the script are new.

## Related skills

- [solo-agent-guards](https://github.com/robfold/solo-agent-guards): prove that a test really catches what it claims, and keep "done" honest.
- [seam-sense](https://github.com/robfold/seam-sense): when no correct seam exists and the module needs a better interface.
- [show-the-proof](https://github.com/robfold/show-the-proof): write the pull-request body that carries the diagnosis note.
