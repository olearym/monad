# ADR-0011: License And Public Boundaries

Status: accepted.

> "...we are all servants of the law in order that we may be free."
>
> - Cicero, *Pro Cluentio* (66 BC), section 146, trans. H. Grose Hodge.

## Context

Monad should remain easy to adopt. Public Monad material must also stand
without private evidence.

## Decision

Monad v2 remains MIT-licensed.

Public Monad governance artifacts must be self-contained. They must not
rely on private project evidence except through public-safe material
accepted into the public record.

## Requirements

- The `LICENSE` file carries the MIT License text.
- Public rules must be understandable without private project access.
- Private material may inform public drafting only after the public
  artifact states the lesson in self-contained terms.
- Public examples must not expose private project names, incidents,
  traces, prompts, run IDs, provider choices, costs, local paths,
  branch names, or unpublished claims.

## Rejected

- Making public governance depend on private formation evidence.
- Importing private incidents as proof.
- Adding v1 epigraph or inherited-correspondence carve-outs to the v2
  active tree.

## Consequences

Monad can be publicly adopted under a permissive license without asking
new adopters to trust inaccessible evidence.
