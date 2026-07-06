# ADR-0009: Distributions Inherit Core

Status: accepted.

> "What from your fathers' heritage is lent, / Earn it anew, to really
> possess it!"
>
> - J. W. von Goethe, *Faust* I (1808), ll. 682-683, trans. Bayard
>   Taylor.

## Context

Monad core should stay small. Different domains need different evidence,
review gates, registers, and templates.

## Decision

Distributions inherit Monad core.

A distribution packages Monad for a domain by defining what good
evidence, review, gates, and registers look like there. It must not
silently change core acceptance semantics.

## Requirements

A distribution must state:

- its domain and intended users;
- the Monad core line it inherits;
- what core rules remain unchanged;
- added registers, templates, gates, or review rules;
- domain evidence rules;
- domain review gates;
- explicit divergence from core, if any.

Example distributions could be:

- `monad-swe`;
- `monad-research`;
- `monad-writing`;
- `monad-game`.

## Rejected

- Calling distributions "flavors."
- Letting distributions fork core acceptance semantics casually.
- Promoting project-local commands, tastes, tools, or incidents into
  core.

## Consequences

Core remains portable. Domains get enough structure to make evidence and
review useful.
