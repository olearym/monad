# ADR-0010: Major Lines And Lineage

Status: accepted.

> "Those who cannot remember the past are condemned to repeat it."
>
> - George Santayana, *The Life of Reason* (1905), p. 284.

## Context

Monad v2 is a clean major line descended from v1. It needs to preserve
v1 without forcing new v2 adopters to inherit inactive v1 text.

## Decision

Monad uses major lines.

A major line is a separately adoptable version of the Monad governance
model. New adopters inherit the current major line unless they
deliberately choose another pinned line.

Monad v1 is preserved by tag, SHA, release, and lineage record. Monad v2
becomes current only after release records are complete.

## Requirements

- Major-line statuses are `draft`, `current`, `retired`, and
  `withdrawn`.
- A new major line records the prior major line it descends from.
- Descent is historical fact, not an instruction to inherit inactive
  text.
- Existing adopters of a retired line remain valid when they are pinned
  to that line.
- Later changes move between projects or lines only by explicit local
  decision.

## Rejected

- Treating v1 as wrong or invalid.
- Making v1 ADR bodies part of the active v2 inheritance tree.
- Letting release tags, SHAs, and lineage claims drift apart.

## Consequences

The v2 tree can be clean for new adopters while v1 remains preserved and
auditable.
