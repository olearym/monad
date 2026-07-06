# ADR-0001: Monad Governance Model

Status: accepted.

> "A map is not the territory it represents..."
>
> - Alfred Korzybski, *Science and Sanity* (1933), p. 58.

## Context

Monad is for human-led, agent-assisted work. Its center is:

> Autonomy may scale only when auditability scales with it.

Monad v1 remains preserved as a prior major line. New adopters should
not inherit v1 plus a pile of superseding material.

Monad v2 needs a clean root decision that states what Monad is now.

## Decision

Monad v2 is a governance model for human-led, agent-assisted work.

It lets humans delegate more ambitiously by requiring decisions,
evidence, unknowns, and acceptance to remain visible enough to audit.

Monad core defines how delegated work becomes accepted. Distributions
define what good evidence looks like in a domain.

## Requirements

- A human principal remains responsible for acceptance.
- Agent, tool, delegated, or relayed work remains draft until accepted.
- Claims must not outrun evidence.
- Current state, decisions, practice, and change evidence have separate
  homes.
- Distribution-specific rules must not silently change core acceptance
  semantics.

## Rejected

- Treating Monad as a broad philosophy rather than an operating model.
- Making v2 adopters inherit v1 constitutional debris.
- Moving domain-specific evidence rules into core.

## Consequences

All later v2 ADRs refine this model. If a rule does not protect
acceptance, auditability, provenance, inheritance, or supersession, it
probably belongs in a distribution or project-local practice instead of
Monad core.
