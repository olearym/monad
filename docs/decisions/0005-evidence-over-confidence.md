# ADR-0005: Evidence Over Confidence

Status: accepted.

> "The first principle is that you must not fool yourself..."
>
> - Richard Feynman, "Cargo Cult Science," Caltech (1974).

## Context

Agent-assisted work can sound complete before it is checked. Monad needs
evidence reports that tell the truth without making verification so
heavy that people route around it.

## Decision

Monad prefers evidence over confidence.

Result-bearing claims must name what was observed, how it was checked,
what scope the evidence covers, and what remains unknown.

## Requirements

- Do not claim a check was run unless it was run.
- Do not present unknowns as known.
- Keep caveats attached to relayed or delegated evidence.
- Distinguish built, mechanically checked, exercised, observed, and
  accepted.
- Known-open work remains visible. Known-open is not clean.
- Material changes should name the validation bar before judgement when
  practical.
- Epigraphs, if used, orient the reader. They do not prove governance
  claims, and attribution must be honest.

## Rejected

- Saying "verified" without naming the check and scope.
- Treating attributed material as source-checked material.
- Treating automation as authoritative before evidence has earned that
  authority.

## Consequences

Completion reports must be reviewable. A human should be able to see
what evidence exists, what it proves, what it does not prove, and what
still needs judgement.
