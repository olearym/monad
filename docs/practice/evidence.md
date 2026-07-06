# Evidence

Status: accepted practice.

## Rule

Say only what the evidence supports.

A result-bearing claim should name:

- what was observed;
- how it was checked;
- what scope the check covered;
- what remains unknown;
- who, if anyone, accepted the work.

## Useful Words

- built: created or assembled;
- mechanically checked: a machine-readable check ran;
- exercised: tried through a representative path;
- observed: directly seen in a run, file, tool result, review, or user
  action;
- accepted: explicitly accepted by the principal;
- unknown: not established by evidence;
- known-open: identified and still unresolved;
- human judgement required: surfaced for the principal because a machine
  cannot decide it.

## Avoid Without Scope

- verified;
- proven;
- done;
- passing;
- clean;
- works;
- fully tested;
- production-ready;
- validated.

Use the exact check and outcome instead: for example, "`tools/check`
exited 0 and covers link consistency only."

## Minimal Evidence Report

```text
Changed: <what changed>
Evidence: <checks or observations, with outcomes>
Scope: <what that evidence covers>
Unknown: <what remains unproved>
Acceptance: <not yet accepted, or accepted by whom>
```

## Validation Bars

For material changes, name the expected evidence before judging the
work when practical. Distributions may define stronger domain bars.
