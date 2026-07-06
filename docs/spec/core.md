# Monad Core

Status: accepted current-state spec.

## Definition

Monad is a governance model for human-led, agent-assisted work.

Core value:

> Autonomy may scale only when auditability scales with it.

## Terms

- Principal: the human or human body authorized to accept work.
- Agent: a model, tool-using model, delegated worker, or automated
  process acting under assignment.
- Draft: material that has not been accepted.
- Accepted: material the principal has explicitly accepted under the
  project's rules.
- Evidence: an observation used to support a claim.
- Check: an act used to collect evidence.
- Distribution: a domain package that inherits Monad core and adds
  domain evidence, review, and register rules.
- Major line: a separately adoptable version of Monad.

## Core Rules

- Agents may draft. Humans accept.
- Delegated, relayed, generated, or tool-produced work is draft until
  accepted.
- Machine checks produce evidence. They do not accept work.
- Claims must name observed evidence, scope, and unknowns.
- Known-open work remains visible. Known-open is not clean.
- Human judgement items are surfaced, not auto-passed.
- The principal may pause the loop when the apparatus misses an
  unresolved concern.
- Current state, decisions, practice, and change evidence have separate
  homes.
- Accepted decisions change by supersession.
- A distribution inherits core and must not silently change acceptance
  semantics.
- Public Monad rules must be self-contained.

## Evidence Status Words

Use the narrowest true word:

- built: the artifact was created or assembled;
- mechanically checked: a machine-readable check ran and produced a
  result;
- exercised: behavior was tried through a representative path;
- observed: a person or tool saw a specific result;
- accepted: the principal accepted the work;
- unknown: the evidence does not establish the answer;
- known-open: the unresolved item is identified and remains visible.

Avoid broad claims such as "verified," "done," "clean," or "works"
unless the report names the exact evidence and scope.
