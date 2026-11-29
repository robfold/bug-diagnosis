# Minimising

A detail of the failing case is **relevant** if the failure goes away when you remove it, and irrelevant if the failure stays. Minimising removes every irrelevant detail. The goal is a case so small that changing any part of it changes the outcome.

The value is in what you threw away. Each removed detail is one suspect fewer.

## What to cut

Cut circumstances, not only input bytes:

- input fields, rows, files, and payload parts;
- steps in the sequence;
- config keys, flags, and environment variables;
- callers, threads, and services;
- data that sets up state.

## One at a time, or half at a time

Remove one element and re-run the loop. Keep the removal if the case stays red; undo it if the case goes green.

When the case is large, cut by halves: throw away half and re-run. If it is still red, keep going with the remaining half; if not, go back and throw away the other half. This is the manual form of delta debugging.

Cut by structure where you can: whole lines, whole steps, whole subtrees of a document, rather than single characters. Structure-aware cuts reach a small case in far fewer runs.

## Stop early

You do not need the last character out. Stop when:

- the elements left are at the size you care about;
- the last many runs removed almost nothing;
- the time you allowed has run out.

## Shrink the difference, not the case

When a good version and a failing version both exist, minimise the **difference** between them instead of the failing case. A small difference between a run that passes and a run that fails is a failure cause, and it is faster to find: every passing run also narrows it.

Compare everything that can differ between the two systems:

- code and its version;
- inputs and command-line arguments (compare the files themselves, or their checksums; verify, do not assume);
- environment variables and config;
- operating system, runtime, libraries, and services.

When the difference is in the code history, bisect it: test the middle commit, then the middle of the half that holds the change. `git bisect run <script>` does this automatically with a script that exits non-zero on failure. Commit each change separately so bisection can find it.

When you compare logs from a good and a bad run, strip the fields that always differ (timestamps, process IDs) before you diff, or the noise hides the change that matters.

## What the minimal case is for

- It shrinks the set of hypotheses in step 5.
- It becomes the regression test in step 7.
- It is easy to hand to someone else, and it shows when two reports are the same bug.
