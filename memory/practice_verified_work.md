# Practice — verified-work discipline

Fence-sign: docs/decisions/0003-verified-work-discipline.md — that ADR holds the why; this file is the how.

## Before writing "done" / "verified" / "passing"

1. Run the check (the test, the build, the actual tool).
2. Observe the real machine-checkable signal: process exit code, real
   test output, the actual tool result. Paste or state the observed
   signal.
3. Only then write the result-bearing word. If no check produced it,
   do not write it.
4. If no check ran (or it could not run): write `unverified`, not
   `done`. State plainly what was not checked.

## Never gate a claim on

- A grep or string search.
- Eyeballing a diff or "I looked and it seemed right."
- An asserted label ("marked passing").
- The instruction that requested the work ("the instruction said to"
  is not evidence the act happened).

## Relaying a delegated check

- Copy its caveats and scope limits **verbatim**. Do not smooth or
  drop "but only under X" — that caveat *is* the verification's
  actual coverage.
- An unknown is written as `unknown`, in that word. Never infer
  success because the rest looked fine.

## Rule of thumb

Instrument the act and its outcome, not the instruction that asked for
it nor the label that asserts it. A fabricated result emits no error
and reads exactly like a true one — only the real signal distinguishes
them, so only the real signal counts.
