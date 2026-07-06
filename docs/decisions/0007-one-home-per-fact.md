# ADR-0007: One Home Per Fact

Status: accepted.

> "Every piece of knowledge must have a single, unambiguous,
> authoritative representation..."
>
> - Andrew Hunt and David Thomas, *The Pragmatic Programmer* (1999),
>   p. 328.

## Context

Governance rots when the same fact is explained in several places. A
reader then has to guess which copy is current and which copy carries
the reason.

## Decision

Each governance fact has one authoritative home.

Current state lives in spec. Decisions and rationale live in ADRs.
Working practice lives in practice docs. Change-specific evidence lives
in the change record.

## Requirements

- Specs say what is true now.
- ADRs say what was decided, why, what was rejected, and what changed.
- Practice docs say how to work under accepted rules.
- Change records say what changed in one diff and what evidence covered
  it.
- When accepted work changes current state, the relevant spec changes in
  the same accepted unit.
- Non-authoritative material may inform judgement, but it cannot ground
  a governance claim unless the substance is restated in an accepted
  record.

## Rejected

- Keeping rationale in specs.
- Keeping live rules only in agent memory.
- Treating teaching, draft, or planning material as governance by
  proximity.

## Consequences

New readers can find the current rule and the reason without comparing a
trail of partial restatements. `memory/` is not part of the v2 public
inheritance surface; stable practice lives in `docs/practice/`.
