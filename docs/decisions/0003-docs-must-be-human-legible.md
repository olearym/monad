# ADR-0003: Docs Must Be Human-Legible

Status: accepted.

> "Read not to contradict and confute; nor to believe and take for
> granted; nor to find talk and discourse; but to weigh and consider."
>
> - Francis Bacon, "Of Studies" (1625).

## Context

Monad docs are governance artifacts. If they sound inflated,
overconfident, or abstract in a way that hides the actor, evidence, or
uncertainty, they make human acceptance harder.

## Decision

Public Monad documentation must be human-legible before it can be
accepted.

Docs should say what to do in plain language, preserve uncertainty, name
actors and evidence, and keep layer boundaries clear.

## Requirements

- Public-facing docs, ADRs, README text, agent instructions, and
  distribution templates must be understandable to a capable maintainer
  without private backstory.
- Plain language must not hide precise control terms such as ADR,
  draft, accepted, supersession, lineage, or distribution.
- Documentation must not make claims sound more settled than the
  evidence allows.

## Rejected

- Treating documentation humanization as mere style polish.
- Letting model-flavored prose launder uncertainty into authority.
- Replacing precise rules with slogans that cannot guide action.

## Consequences

Human-legible writing is a governance gate. Longer writing guidance
lives in `docs/practice/documentation.md`.
